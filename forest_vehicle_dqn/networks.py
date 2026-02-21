from __future__ import annotations

from dataclasses import dataclass
import math

import torch
from torch import nn


class MLPQNetwork(nn.Module):
    def __init__(
        self,
        input_dim: int,
        output_dim: int,
        *,
        hidden_dim: int = 128,
        hidden_layers: int = 2,
        dueling: bool = False,
    ):
        super().__init__()

        if hidden_layers < 1:
            raise ValueError("hidden_layers must be >= 1")

        self.dueling = bool(dueling)
        layers: list[nn.Module] = []
        layers.append(nn.Linear(input_dim, hidden_dim))
        layers.append(nn.ReLU())
        for _ in range(hidden_layers - 1):
            layers.append(nn.Linear(hidden_dim, hidden_dim))
            layers.append(nn.ReLU())
        self.backbone = nn.Sequential(*layers)
        self.q_head: nn.Linear | None = None
        self.value_head: nn.Linear | None = None
        self.adv_head: nn.Linear | None = None
        if bool(self.dueling):
            self.value_head = nn.Linear(hidden_dim, 1)
            self.adv_head = nn.Linear(hidden_dim, output_dim)
        else:
            self.q_head = nn.Linear(hidden_dim, output_dim)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = self.backbone(x)
        if bool(self.dueling):
            if self.value_head is None or self.adv_head is None:
                raise RuntimeError("Dueling MLP is not initialized correctly")
            adv = self.adv_head(h)
            val = self.value_head(h)
            return val + (adv - adv.mean(dim=1, keepdim=True))
        if self.q_head is None:
            raise RuntimeError("MLP Q-head is not initialized correctly")
        return self.q_head(h)


# Backwards-compatible name (historically this repo only had an MLP Q-network).
QNetwork = MLPQNetwork


@dataclass(frozen=True)
class FlatObsCnnLayout:
    scalar_dim: int
    map_channels: int
    map_size: int


def infer_flat_obs_cnn_layout(obs_dim: int) -> FlatObsCnnLayout:
    """Infer (scalar_dim, map_channels, map_size) for this repo's flat observations.

    Supported layouts:
    - AMRGridEnv: obs = [5 scalars] + [1 * (N*N) map]
    - AMRBicycleEnv: obs = [10 + 2*k scalars] + [1 * (N*N) map], k>=0
      where k is the control-history length in observation.
    """

    d = int(obs_dim)
    if d <= 0:
        raise ValueError("obs_dim must be > 0")

    candidates: list[FlatObsCnnLayout] = []
    # Keep bicycle scalar candidates within the supported control-history range k<=16.
    scalar_dims: list[int] = [5] + [10 + 2 * k for k in range(0, 17)]
    for scalar_dim in scalar_dims:
        channels = 1
        rem = d - int(scalar_dim)
        if rem <= 0:
            continue
        if rem % int(channels) != 0:
            continue
        per = rem // int(channels)
        n = int(round(math.sqrt(per)))
        if n > 0 and n * n == per:
            candidates.append(FlatObsCnnLayout(scalar_dim=int(scalar_dim), map_channels=int(channels), map_size=int(n)))

    if not candidates:
        raise ValueError(
            f"Cannot infer CNN layout from obs_dim={d}. Expected 5+N^2 (grid) or (10+2*k)+N^2 (bicycle)."
        )
    if len(candidates) > 1:
        raise ValueError(f"Ambiguous CNN layout for obs_dim={d}: {candidates}")
    return candidates[0]


class CNNQNetwork(nn.Module):
    def __init__(
        self,
        input_dim: int,
        output_dim: int,
        *,
        scalar_dim: int,
        map_channels: int,
        map_size: int,
        hidden_dim: int = 256,
        hidden_layers: int = 2,
        dueling: bool = False,
        control_history_len: int = 0,
        control_base_scalar_dim: int = 10,
        control_lstm_hidden_dim: int = 64,
        control_lstm_layers: int = 1,
    ) -> None:
        super().__init__()

        self.scalar_dim = int(scalar_dim)
        self.map_channels = int(map_channels)
        self.map_size = int(map_size)
        self.input_dim = int(input_dim)
        self.output_dim = int(output_dim)
        self.dueling = bool(dueling)
        self.control_history_len = int(control_history_len)
        self.control_base_scalar_dim = int(control_base_scalar_dim)
        self.control_lstm_hidden_dim = int(control_lstm_hidden_dim)
        self.control_lstm_layers = int(control_lstm_layers)

        if self.scalar_dim < 0:
            raise ValueError("scalar_dim must be >= 0")
        if self.map_channels < 1:
            raise ValueError("map_channels must be >= 1")
        if self.map_size < 1:
            raise ValueError("map_size must be >= 1")
        if hidden_layers < 1:
            raise ValueError("hidden_layers must be >= 1")
        if self.control_history_len < 0:
            raise ValueError("control_history_len must be >= 0")
        if self.control_base_scalar_dim < 0:
            raise ValueError("control_base_scalar_dim must be >= 0")
        if self.control_lstm_hidden_dim < 1:
            raise ValueError("control_lstm_hidden_dim must be >= 1")
        if self.control_lstm_layers < 1:
            raise ValueError("control_lstm_layers must be >= 1")

        expected = int(self.scalar_dim) + int(self.map_channels) * int(self.map_size) * int(self.map_size)
        if int(input_dim) != expected:
            raise ValueError(
                f"CNNQNetwork expected input_dim={expected} (scalar_dim={self.scalar_dim}, "
                f"map_channels={self.map_channels}, map_size={self.map_size}), got {int(input_dim)}"
            )

        if self.control_history_len > 0:
            expected_scalar = int(self.control_base_scalar_dim) + 2 * int(self.control_history_len)
            if int(self.scalar_dim) != int(expected_scalar):
                raise ValueError(
                    "control-history LSTM expects scalar_dim="
                    f"{expected_scalar} (base={self.control_base_scalar_dim} + 2*history_len={self.control_history_len}), "
                    f"got scalar_dim={self.scalar_dim}"
                )

        # A real 2D CNN over the downsampled global maps. Designed for small maps (e.g. 12x12).
        self.conv = nn.Sequential(
            nn.Conv2d(self.map_channels, 32, kernel_size=3, stride=1, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.Conv2d(32, 64, kernel_size=3, stride=2, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.Conv2d(64, 64, kernel_size=3, stride=2, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
        )

        with torch.no_grad():
            dummy = torch.zeros((1, self.map_channels, self.map_size, self.map_size), dtype=torch.float32)
            conv_out = self.conv(dummy)
            conv_out_dim = int(conv_out.flatten(start_dim=1).shape[1])

        self.control_lstm: nn.LSTM | None = None
        scalar_feat_dim = int(self.scalar_dim)
        if int(self.control_history_len) > 0:
            self.control_lstm = nn.LSTM(
                input_size=2,
                hidden_size=int(self.control_lstm_hidden_dim),
                num_layers=int(self.control_lstm_layers),
                batch_first=True,
            )
            scalar_feat_dim = int(self.control_base_scalar_dim) + int(self.control_lstm_hidden_dim)

        fc_in_dim = int(scalar_feat_dim) + int(conv_out_dim)

        layers: list[nn.Module] = [nn.Linear(fc_in_dim, int(hidden_dim)), nn.ReLU()]
        for _ in range(int(hidden_layers) - 1):
            layers.extend([nn.Linear(int(hidden_dim), int(hidden_dim)), nn.ReLU()])
        self.head_backbone = nn.Sequential(*layers)
        self.q_head: nn.Linear | None = None
        self.value_head: nn.Linear | None = None
        self.adv_head: nn.Linear | None = None
        if bool(self.dueling):
            self.value_head = nn.Linear(int(hidden_dim), 1)
            self.adv_head = nn.Linear(int(hidden_dim), int(output_dim))
        else:
            self.q_head = nn.Linear(int(hidden_dim), int(output_dim))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if x.dim() == 1:
            x = x.unsqueeze(0)
        if x.dim() != 2:
            raise ValueError("CNNQNetwork expects (batch, obs_dim) input")
        if int(x.shape[1]) != int(self.input_dim):
            raise ValueError(f"CNNQNetwork expected input_dim={self.input_dim}, got {int(x.shape[1])}")

        scalars = x[:, : self.scalar_dim]
        maps_flat = x[:, self.scalar_dim :]
        maps = maps_flat.reshape(int(x.shape[0]), self.map_channels, self.map_size, self.map_size)
        conv = self.conv(maps)
        conv_flat = conv.flatten(start_dim=1)

        if int(self.control_history_len) > 0:
            if self.control_lstm is None:
                raise RuntimeError("control_lstm is not initialized")
            base_scalars = scalars[:, : self.control_base_scalar_dim]
            hist_flat = scalars[:, self.control_base_scalar_dim : self.control_base_scalar_dim + 2 * self.control_history_len]
            hist = hist_flat.reshape(int(x.shape[0]), int(self.control_history_len), 2)
            # Environment emits latest controls first; reverse to feed the LSTM in temporal order.
            hist = torch.flip(hist, dims=(1,))
            _seq, (h_n, _c_n) = self.control_lstm(hist)
            hist_feat = h_n[-1]
            scalar_feats = torch.cat([base_scalars, hist_feat], dim=1)
        else:
            scalar_feats = scalars

        feats = torch.cat([scalar_feats, conv_flat], dim=1)
        h = self.head_backbone(feats)
        if bool(self.dueling):
            if self.value_head is None or self.adv_head is None:
                raise RuntimeError("Dueling CNN is not initialized correctly")
            adv = self.adv_head(h)
            val = self.value_head(h)
            return val + (adv - adv.mean(dim=1, keepdim=True))
        if self.q_head is None:
            raise RuntimeError("CNN Q-head is not initialized correctly")
        return self.q_head(h)
