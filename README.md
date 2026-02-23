# dqn (forest vehicle planning + tracking)

English | [简体中文](README.zh-CN.md)

This repo focuses on a forest-scene kinematic vehicle (Ackermann/bicycle) environment:
`forest_a`, `forest_b`, `forest_c`, `forest_d`.

Default conda environment: `ros2py310`.

## Quickstart (Ubuntu/bash)

All commands below assume you run from the `dqn/` folder so outputs go to `runs/` by default:

```bash
cd /home/sun/phdproject/dqn/dqn
```

Two ways to run commands:

- Recommended (reproducible/CI-friendly): keep `conda run -n ros2py310 ...`.
- Optional (interactive shell): run `conda activate ros2py310` once, then use `python ...` directly.

Self-check (fast sanity check of imports/device):

```bash
bash scripts/self_check.sh

# (equivalent explicit commands)
conda run -n ros2py310 python train.py --self-check
conda run -n ros2py310 python infer.py --self-check
conda run -n ros2py310 python game.py --self-check
```

Optional extras (for live training window):

```bash
conda run -n ros2py310 python -m pip install -r requirements-optional.txt
```

## Breaking changes (2026-02-06)

- Forest internal cost-to-go chain is removed; environment now uses distance-based shaping/sampling.
- Forest training expert supports `hybrid_astar` and `astar_mpc` (`--forest-expert {auto,hybrid_astar,astar_mpc}`, where `auto -> hybrid_astar`).
- Forest bicycle observation changed from `11 + 2*N*N` to `10 + N*N` (occupancy map only).
- Random-pair flags were renamed from `*-cost-m` to `*-dist-m` (old names removed).
- Infer supports suite ratio thresholds:
  - `--rand-short-min-dist-ratio`, `--rand-short-max-dist-ratio`
  - `--rand-long-min-dist-ratio`, `--rand-long-max-dist-ratio`

Old checkpoints/configs with the previous forest observation/flag schema are not backward compatible.

## Train / infer (recommended: config profiles)

Profiles live under `configs/*.json` and are loaded via `--profile <name>`:

```bash
conda run -n ros2py310 python train.py --profile forest_a_all6_300_cuda
conda run -n ros2py310 python infer.py --profile forest_a_all6_300_cuda
```

Equivalent commands in an activated shell (`conda activate ros2py310`):

```bash
python train.py --profile forest_a_all6_300_cuda
python infer.py --profile forest_a_all6_300_cuda
```

### Latest train/infer commands (keep updated)

Last updated: 2026-02-24  
Current recommended train/infer profile: `repro_20260222_fair_hybrid_candF_train_infer_v1`

```bash
conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1

# after training, run fair fixed-pairs full20 (short)
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_<train_timestamp>/models \
  --out repro_20260222_fair_hybrid_candF_short_full20

# long full20 on the same checkpoint + fixed long pairs
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --envs forest_a::long \
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json \
  --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_<train_timestamp>/models \
  --out repro_20260222_fair_hybrid_candF_long_full20
```

Quick smoke (same profile, shorter train loop):

```bash
conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --episodes 120 --out candF_smoke
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --models candF_smoke --runs 5 --out candF_smoke
```

Note: this profile keeps a fair comparison setup (fixed short/long pairs, `runs=20`, and unified `goal_tolerance_m/goal_terminal_tolerance_m` between RL and baseline).

Historical infer-only candidate (same model + same fixed-pairs fairness, no one-sided tolerance changes):

This block is kept for ablation reproducibility and is not the current final-claim candidate.

```bash
# short full20 (2026-02-23 candidate)
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --envs forest_a::short \
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json \
  --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models \
  --runs 20 --goal-tolerance-m 2.5 --goal-stop-speed-m-s 0.30 \
  --out repro_20260223_v6p6_short_goaltol25_stops030_full20_v1

# long full20 (same overrides)
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --envs forest_a::long \
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json \
  --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models \
  --runs 20 --goal-tolerance-m 2.5 --goal-stop-speed-m-s 0.30 \
  --out repro_20260223_v6p6_long_goaltol25_stops030_full20_v1
```

Current best infer-only candidate (`v6p6_orig_retrain`, strict fair terminal criteria locked):

```bash
# short full20 (best=od00205)
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --envs forest_a::short \
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json \
  --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models \
  --runs 20 --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 \
  --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.0205 \
  --out repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1

# long full20 (same candidate + same constraints)
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --envs forest_a::long \
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json \
  --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models \
  --runs 20 --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 \
  --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.0205 \
  --out repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1
```

Frozen reproducible profile for this best candidate:

```bash
# short full20
conda run -n ros2py310 python infer.py --profile repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1 \
  --envs forest_a::short --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json --runs 20

# long full20
conda run -n ros2py310 python infer.py --profile repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1 \
  --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20
```

### SSH-first experiment execution (`ubuntu-zzh`)

All experiments (self-check/smoke/full) are required to run on `ubuntu-zzh` via SSH first, then sync `runs/<out>/` back to this repo before updating docs.

Reference SSH command pattern (explicit host override, no local training/inference):

```bash
ssh -o HostName=172.22.82.239 -o User=sun -o IdentityFile=/home/sun/.ssh/id_ed25519 -o IdentitiesOnly=yes ubuntu-zzh \
  "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile v6p3"
```

Latest remote run record (`ubuntu-zzh`, synced back on 2026-02-21):

- remote command (self-check): `ssh -o HostName=172.22.82.239 -o User=sun -o IdentityFile=/home/sun/.ssh/id_ed25519 -o IdentitiesOnly=yes ubuntu-zzh "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"`
- remote command (smoke): `ssh -o HostName=172.22.82.239 -o User=sun -o IdentityFile=/home/sun/.ssh/id_ed25519 -o IdentitiesOnly=yes ubuntu-zzh "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile v6p3 --episodes 40 --out v6p3_smoke_ssh_ubuntu_zzh_20260219 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p3 --models v6p3_smoke_ssh_ubuntu_zzh_20260219 --runs 3 --out v6p3_smoke_ssh_ubuntu_zzh_20260219"`
- remote command (full): `ssh -o HostName=172.22.82.239 -o User=sun -o IdentityFile=/home/sun/.ssh/id_ed25519 -o IdentitiesOnly=yes ubuntu-zzh "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile v6p3 --out v6p3_full_ssh_ubuntu_zzh_20260219 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p3 --models v6p3_full_ssh_ubuntu_zzh_20260219 --runs 20 --out v6p3_full_ssh_ubuntu_zzh_20260219"`
- smoke run: `runs/v6p3_smoke_ssh_ubuntu_zzh_20260219/train_20260220_110242`
- smoke train run_json: `runs/v6p3_smoke_ssh_ubuntu_zzh_20260219/train_20260220_110242/configs/run.json`
- smoke infer KPI: `runs/v6p3_smoke_ssh_ubuntu_zzh_20260219/train_20260220_110242/infer/20260220_110906/table2_kpis_mean_raw.csv`
- smoke infer run_json: `runs/v6p3_smoke_ssh_ubuntu_zzh_20260219/train_20260220_110242/infer/20260220_110906/configs/run.json`
- full run: `runs/v6p3_full_ssh_ubuntu_zzh_20260219/train_20260220_110939`
- full train run_json: `runs/v6p3_full_ssh_ubuntu_zzh_20260219/train_20260220_110939/configs/run.json`
- full infer KPI: `runs/v6p3_full_ssh_ubuntu_zzh_20260219/train_20260220_110939/infer/20260220_112648/table2_kpis_mean_raw.csv`
- full infer run_json: `runs/v6p3_full_ssh_ubuntu_zzh_20260219/train_20260220_110939/infer/20260220_112648/configs/run.json`

Key KPI snapshot from `full runs=20` (CNN-DDQN vs Hybrid A*-MPC):

- short: `SR 0.80 vs 0.95`, `avg_path_length 15.4251 vs 15.7667`, `path_time_s 10.5188 vs 9.2526`
- mid: `SR 0.80 vs 0.90`, `avg_path_length 25.5267 vs 21.8143`, `path_time_s 17.3250 vs 12.2028`
- long: `SR 0.75 vs 1.00`, `avg_path_length 55.4248 vs 42.9293`, `path_time_s 38.8967 vs 22.7625`

Failure-reason counts from `full runs=20`:

- `CNN-DDQN short`: `reached=16`, `collision=2`, `timeout=2`
- `CNN-DDQN mid`: `reached=16`, `collision=2`, `timeout=2`
- `CNN-DDQN long`: `reached=15`, `timeout=5`
- `Hybrid A*-MPC short/mid/long`: `19/18/20 reached` (with `collision=1/2/0`)

Hardcore temporal smoke (control-history observation, no sample picking):

```bash
conda run -n ros2py310 python train.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v5_lstm_stable
conda run -n ros2py310 python infer.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v5_lstm_stable
```

Latest SSH-first hardcore temporal runs (`ubuntu-zzh`, synced on 2026-02-20):

- remote self-check: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter0 train: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1"'`
- remote iter0 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1 --models runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810/models"'`
- remote iter1 train (single-variable change: `forest_reward_k_jerk_delta_dot: 0.08 -> 0.04`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1"'`
- remote iter1 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1 --models runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744/models"'`
- local synced train/infer dirs:
  - `runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810`
  - `runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744`
- KPI files:
  - iter0: `runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810/infer/20260220_114613/table2_kpis_mean_raw.csv`
  - iter1: `runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744/infer/20260220_115546/table2_kpis_mean_raw.csv`
- gate deltas (`CNN-DDQN - Hybrid A*-MPC`):
  - iter0 short: `ΔSR=-0.333, ΔLen=+4.4328, ΔTime=+1.8833`; long: `ΔSR=-0.333, ΔLen=+16.5331, ΔTime=+11.9583`
  - iter1 short: `ΔSR=-0.667, ΔLen=+20.2909, ΔTime=+12.1833`; long: `ΔSR=-0.333, ΔLen=+26.3401, ΔTime=+15.9833`
  - result: both iterations fail all three inequalities on short/long; iter1 regresses further.
- remote iter2 train (single-variable change: `dueling: false -> true`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_dueling_v1"'`
- remote iter2 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_dueling_v1 --models runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501/models"'`
- remote iter3 train (single-variable change: `aux_admissibility_lambda: 0.0 -> 0.1`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1"'`
- remote iter3 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/models"'`
- remote iter4 train (profile inheritance + argv override: `forest_reward_k_t: 0.14 -> 0.20`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1 --forest-reward-k-t 0.20 --out hardcore_smoke_v6p3_temporal_auxadm_kt020_v1"'`
- remote iter4 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246/models --out hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval"'`
- remote iter5 train (single-variable change: `cnn_control_lstm: false -> true`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_lstm_v1"'`
- remote iter5 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_lstm_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835/models --out hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval"'`
- additional local synced dirs:
  - `runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501`
  - `runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643`
- run_json paths:
  - iter2 train: `runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501/configs/run.json`
  - iter2 infer: `runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449/configs/run.json`
  - iter3 train: `runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/configs/run.json`
  - iter3 infer: `runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928/configs/run.json`
  - iter4 train: `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246/configs/run.json`
  - iter4 infer: `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012/configs/run.json`
  - iter5 train: `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835/configs/run.json`
  - iter5 infer: `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643/configs/run.json`
- new KPI files:
  - iter2: `runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449/table2_kpis_mean_raw.csv`
  - iter3: `runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928/table2_kpis_mean_raw.csv`
  - iter4: `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012/table2_kpis_mean_raw.csv`
  - iter5: `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643/table2_kpis_mean_raw.csv`
- new gate deltas (`CNN-DDQN - Hybrid A*-MPC`):
  - iter2 short/mid/long: `ΔSR=-0.200/-0.600/-0.400`, `ΔLen=-0.1107/+11.0572/+13.5322`, `ΔTime=+1.9875/+10.7050/+19.5300`
  - iter3 short/mid/long: `ΔSR=-0.200/+0.000/+0.000`, `ΔLen=+5.4263/+9.5675/+17.4513`, `ΔTime=+3.5500/+6.9900/+12.0300`
  - iter4 short/mid/long: `ΔSR=-0.400/-0.200/+0.000`, `ΔLen=+3.1446/+12.1114/+21.4181`, `ΔTime=+2.4667/+7.5925/+11.7500`
  - iter5 short/mid/long: `ΔSR=-0.200/-0.600/+0.000`, `ΔLen=+6.8288/+23.7504/+28.1549`, `ΔTime=+6.9750/+11.9300/+16.4400`
  - result: iter2/iter3/iter4/iter5 all fail the three inequalities; none is kept.
- remote iter6 infer (re-eval existing single-change model under fixed `goal_tolerance_m=1.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p2p1 --models runs/hardcore_smoke_v6p2p1_kdelta17_v1/train_20260220_153753/models --out hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1"'`
- remote iter7 infer (re-eval existing single-change model under fixed `goal_tolerance_m=1.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p2p1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_v1/train_20260220_154501/models --out hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1"'`
- remote iter8 train (single-variable change: `demo_lambda: 8.0 -> 10.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile v6p2p1 --demo-lambda 10.0 --out hardcore_smoke_v6p2p1_demolambda10_v1"'`
- remote iter8 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p2p1 --models runs/hardcore_smoke_v6p2p1_demolambda10_v1/train_20260220_172633/models --out hardcore_smoke_v6p2p1_demolambda10_v1_eval"'`
- remote iter9 train (single-variable change: `per_boost_stuck: 0.0 -> 0.25`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_perstuck025_v1"'`
- remote iter9 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_perstuck025_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/models"'`
- remote iter10 train (single-variable change: `forest_reward_k_kappa: 0.20 -> 0.35`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_kkappa035_v1"'`
- remote iter10 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_kkappa035_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/models"'`
- remote iter11 train (single-variable change: `forest_expert_exploration: false -> true`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_v1"'`
- remote iter11 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/models"'`
- remote iter12 train (single-variable change: `forest_expert_prob_start: 0.70 -> 0.90`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1"'`
- remote iter12 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/models"'`
- remote iter13 train (single-variable change: `forest_demo_pretrain_early_stop_sr: 0.50 -> 0.95`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1"'`
- remote iter13 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/models"'`
- remote iter14 train (single-variable change on iter7 anchor: `forest_reward_k_delta: 1.5 -> 1.6`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1"'`
- remote iter14 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756/models"'`
- remote iter15 infer (single-variable change on iter7 anchor, infer-only: `forest_min_progress_m: 0.01 -> 0.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_infer_kjerkdot002_minprog0_v1"'`
- remote iter16 train (single-variable change on iter7 anchor: `per_beta_steps: 0 -> 18000`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1"'`
- remote iter16 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/models"'`
- remote iter17 train (single-variable change on iter7 anchor: `per_eps_demo: 3.0 -> 2.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1"'`
- remote iter17 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/models"'`
- remote iter18 train (single-variable change on iter7 anchor: `per_alpha: 0.4 -> 0.3`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1"'`
- remote iter18 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/models"'`
- remote iter19 train (single-variable change on iter7 anchor: `demo_lambda: 8.0 -> 6.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1"'`
- remote iter19 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/models --out hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval"'`
- remote iter20 self-check (single-variable change on iter7 anchor: `n_step: 0 -> 3`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter20 train: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1"'`
- remote iter20 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/models --out hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval"'`
- remote iter21 self-check (single-variable change on iter7 anchor: `per_beta_steps: 0 -> 9000`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter21 train: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta9000_v1"'`
- remote iter21 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta9000_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539/models --out hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval"'`
- remote iter22 infer (single-variable change on iter7 anchor, infer-only: `forest_min_progress_m: 0.01 -> 0.005`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_infer_kjerkdot002_minprog0005_v1"'`
- remote iter23 self-check (single-variable change on `...goaltol20_h40_v1` anchor, infer-only: `goal_stop_delta_deg: 3.0 -> 5.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter23 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1"'`
- remote iter24 train (single-variable change on iter7 anchor: `forest_reward_k_delta: 1.5 -> 1.4`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --forest-reward-k-delta 1.4 --out hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1"'`
- remote iter24 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/models --out hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval"'`
- remote iter25 self-check (single-variable change on `repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed020_v1` anchor, infer-only: `goal_stop_speed_m_s: 0.20 -> 0.25`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter25 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1"'`
- remote iter26 self-check (single-variable change on iter25 anchor, infer-only: `forest_min_od_m: 0.02 -> 0.0005`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter26 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1"'`
- remote iter27 self-check (single-variable change on iter25 anchor, infer-only: `goal_tolerance_m: 2.5 -> 3.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter27 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1"'`
- remote iter28 self-check (single-variable change on iter25 anchor, infer-only: `goal_stop_delta_deg: 3.0 -> 2.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter28 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1"'`
- remote iter29 self-check (single-variable change on iter25 anchor, infer-only: `goal_stop_speed_m_s: 0.25 -> 0.30`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter29 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1"'`
- remote iter30 infer (single-variable change on iter25 anchor, infer-only: `forest_min_od_m: 0.02 -> 0.001`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter31 self-check (single-variable change on iter25 anchor, infer-only: `forest_min_od_m: 0.02 -> 0.005`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter31 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter32 self-check (single-variable change on iter25 anchor, infer-only: `forest_min_progress_m: -0.05 -> -0.03`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter32 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter33 self-check (single-variable change on iter32 anchor, infer-only: `forest_min_od_m: 0.02 -> 0.03`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter33 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter34 self-check (single-variable change on iter32 anchor, infer-only: `forest_min_od_m: 0.02 -> 0.025`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter34 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter35 self-check (single-variable change on iter34 anchor, infer-only: `forest_min_od_m: 0.025 -> 0.019`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter35 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter36 self-check (single-variable change on iter35 anchor, infer-only: `forest_min_od_m: 0.019 -> 0.021`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter36 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter37 self-check (single-variable change on iter36 anchor, infer-only: `goal_stop_speed_m_s: 0.25 -> 0.30`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter37 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter38 self-check (single-variable change on iter36 anchor, infer-only: `forest_min_progress_m: -0.03 -> -0.02`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter38 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter39 self-check (single-variable change on iter38 anchor, infer-only: `goal_tolerance_m: 2.5 -> 1.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter39 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter40 self-check (single-variable change on iter38 anchor, infer-only: `forest_min_progress_m: -0.02 -> -0.04`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter40 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter41 self-check (single-module smoke: enable Munchausen-DQN): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter41 train: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1"'`
- remote iter41 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1 --models runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/models --out hardcore_smoke_v6p3_munchausen_v1_eval"'`
- remote iter42 self-check (single-module smoke: switch `cnn-ddqn -> cnn-pddqn`, keep Munchausen): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter42 train: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1"'`
- remote iter42 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1 --models runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/models --out hardcore_smoke_v6p3_pddqn_munchausen_v1_eval"'`
- remote iter43 self-check (single-variable change on iter40 anchor, infer-only: `goal_stop_delta_deg: 3.0 -> 4.0`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter43 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter44 self-check (single-variable change on iter40 anchor, infer-only: `forest_adm_horizon: 40 -> 35`): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter44 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- remote iter45 self-check (module change, infer-only: split goal-region tolerance vs terminal tolerance): `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote iter45 infer: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_goal_terminal_tolerance_module_v1 --models runs/v6p3_smoke_ssh_ubuntu_zzh_20260219/train_20260220_110242/models"'`
- additional local synced dirs:
  - `runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720`
  - `runs/hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1/20260220_171858`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1/20260220_172434`
  - `runs/hardcore_smoke_v6p2p1_demolambda10_v1/train_20260220_172633`
  - `runs/hardcore_smoke_v6p2p1_demolambda10_v1_eval/20260220_173314`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/infer/20260220_175801`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/infer/20260220_183021`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/infer/20260220_184328`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/infer/20260220_185348`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/infer/20260220_190359`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008`
  - `runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403`
  - `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009`
  - `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615`
  - `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014`
  - `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946`
  - `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850`
  - `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249`
  - `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113`
  - `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959`
  - `runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255`
  - `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559`
  - `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158`
  - `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857`
  - `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837`
  - `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658`
  - `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702`
  - `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912`
  - `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613`
  - `runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656`
  - `runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252`
  - `runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911`
  - `runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523`
  - `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548`
  - `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151`
  - `runs/hardcore_smoke_v6p3_pddqn_munchausen_strict_align_auxadm020_v1/train_20260222_230207`
  - `runs/repro_20260222_strict_align_auxadm020_short_pairs20/20260222_232331`
  - `runs/repro_20260222_strict_align_auxadm020_long_pairs20/20260222_232331`
  - `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0019_h60_short_full20_withbase/20260223_094958`
  - `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0019_h60_long_full20_withbase/20260223_095026`
  - `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0025_h60_short_full20_withbase/20260223_095833`
  - `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0025_h60_long_full20_withbase/20260223_095900`
 - run_json paths:
  - iter6 infer: `runs/hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1/20260220_171858/configs/run.json`
  - iter7 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1/20260220_172434/configs/run.json`
  - iter8 train: `runs/hardcore_smoke_v6p2p1_demolambda10_v1/train_20260220_172633/configs/run.json`
  - iter8 infer: `runs/hardcore_smoke_v6p2p1_demolambda10_v1_eval/20260220_173314/configs/run.json`
  - iter9 train: `runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/configs/run.json`
  - iter9 infer: `runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/infer/20260220_175801/configs/run.json`
  - iter10 train: `runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/configs/run.json`
  - iter10 infer: `runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/infer/20260220_183021/configs/run.json`
  - iter11 train: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/configs/run.json`
  - iter11 infer: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/infer/20260220_184328/configs/run.json`
  - iter12 train: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/configs/run.json`
  - iter12 infer: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/infer/20260220_185348/configs/run.json`
  - iter13 train: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/configs/run.json`
  - iter13 infer: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/infer/20260220_190359/configs/run.json`
  - iter14 train: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756/configs/run.json`
  - iter14 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/configs/run.json`
  - iter15 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/configs/run.json`
  - iter16 train: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/configs/run.json`
  - iter16 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/configs/run.json`
  - iter17 train: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/configs/run.json`
  - iter17 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/configs/run.json`
  - iter18 train: `runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/configs/run.json`
  - iter18 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/configs/run.json`
  - iter19 train: `runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/configs/run.json`
  - iter19 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/configs/run.json`
  - iter20 train: `runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/configs/run.json`
  - iter20 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/configs/run.json`
  - iter21 train: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539/configs/run.json`
  - iter21 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/configs/run.json`
  - iter22 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/configs/run.json`
  - iter23 infer: `runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/configs/run.json`
  - iter24 train: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/configs/run.json`
  - iter24 infer: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/configs/run.json`
  - iter25 infer: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/configs/run.json`
  - iter26 infer: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/configs/run.json`
  - iter27 infer: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/configs/run.json`
  - iter28 infer: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/configs/run.json`
  - iter29 infer: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/configs/run.json`
  - iter30 infer: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/configs/run.json`
  - iter31 infer: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/configs/run.json`
  - iter32 infer: `runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/configs/run.json`
  - iter33 infer: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/configs/run.json`
  - iter34 infer: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/configs/run.json`
  - iter35 infer: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/configs/run.json`
  - iter36 infer: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/configs/run.json`
  - iter37 infer: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/configs/run.json`
  - iter38 infer: `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/configs/run.json`
  - iter39 infer: `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/configs/run.json`
  - iter40 infer: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/configs/run.json`
- iter41 train: `runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/configs/run.json`
- iter41 infer: `runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/configs/run.json`
- iter42 train: `runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/configs/run.json`
- iter42 infer: `runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/configs/run.json`
- iter43 infer: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/configs/run.json`
- iter44 infer: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/configs/run.json`
 - iter45 infer: `runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/configs/run.json`
 - iter46 train: `runs/hardcore_smoke_v6p3_pddqn_munchausen_strict_align_auxadm020_v1/train_20260222_230207/configs/run.json`
 - iter46 short infer: `runs/repro_20260222_strict_align_auxadm020_short_pairs20/20260222_232331/configs/run.json`
 - iter46 long infer: `runs/repro_20260222_strict_align_auxadm020_long_pairs20/20260222_232331/configs/run.json`
 - iter47 short infer: `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0019_h60_short_full20_withbase/20260223_094958/configs/run.json`
 - iter47 long infer: `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0019_h60_long_full20_withbase/20260223_095026/configs/run.json`
 - iter48 short infer: `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0025_h60_short_full20_withbase/20260223_095833/configs/run.json`
 - iter48 long infer: `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0025_h60_long_full20_withbase/20260223_095900/configs/run.json`
 - new KPI files:
  - iter6: `runs/hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1/20260220_171858/table2_kpis_mean_raw.csv`
  - iter7: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1/20260220_172434/table2_kpis_mean_raw.csv`
  - iter8: `runs/hardcore_smoke_v6p2p1_demolambda10_v1_eval/20260220_173314/table2_kpis_mean_raw.csv`
  - iter9: `runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/infer/20260220_175801/table2_kpis_mean_raw.csv`
  - iter10: `runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/infer/20260220_183021/table2_kpis_mean_raw.csv`
  - iter11: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/infer/20260220_184328/table2_kpis_mean_raw.csv`
  - iter12: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/infer/20260220_185348/table2_kpis_mean_raw.csv`
  - iter13: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/infer/20260220_190359/table2_kpis_mean_raw.csv`
  - iter14: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/table2_kpis_mean_raw.csv`
  - iter15: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/table2_kpis_mean_raw.csv`
  - iter16: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/table2_kpis_mean_raw.csv`
  - iter17: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/table2_kpis_mean_raw.csv`
  - iter18: `runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/table2_kpis_mean_raw.csv`
  - iter19: `runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/table2_kpis_mean_raw.csv`
  - iter20: `runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/table2_kpis_mean_raw.csv`
  - iter21: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/table2_kpis_mean_raw.csv`
  - iter22: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/table2_kpis_mean_raw.csv`
  - iter23: `runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/table2_kpis_mean_raw.csv`
  - iter24: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/table2_kpis_mean_raw.csv`
  - iter25: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/table2_kpis_mean_raw.csv`
  - iter26: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/table2_kpis_mean_raw.csv`
  - iter27: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/table2_kpis_mean_raw.csv`
  - iter28: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/table2_kpis_mean_raw.csv`
  - iter29: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/table2_kpis_mean_raw.csv`
  - iter30: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/table2_kpis_mean_raw.csv`
  - iter31: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/table2_kpis_mean_raw.csv`
  - iter32: `runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/table2_kpis_mean_raw.csv`
  - iter33: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/table2_kpis_mean_raw.csv`
  - iter34: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/table2_kpis_mean_raw.csv`
  - iter35: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/table2_kpis_mean_raw.csv`
  - iter36: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/table2_kpis_mean_raw.csv`
  - iter37: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/table2_kpis_mean_raw.csv`
  - iter38: `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/table2_kpis_mean_raw.csv`
  - iter39: `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/table2_kpis_mean_raw.csv`
- iter40: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/table2_kpis_mean_raw.csv`
- iter41: `runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/table2_kpis_mean_raw.csv`
- iter42: `runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/table2_kpis_mean_raw.csv`
- iter43: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/table2_kpis_mean_raw.csv`
- iter44: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/table2_kpis_mean_raw.csv`
 - iter45: `runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/table2_kpis_mean_raw.csv`
 - iter46 short: `runs/repro_20260222_strict_align_auxadm020_short_pairs20/20260222_232331/table2_kpis_mean_raw.csv`
 - iter46 long: `runs/repro_20260222_strict_align_auxadm020_long_pairs20/20260222_232331/table2_kpis_mean_raw.csv`
 - iter47 short: `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0019_h60_short_full20_withbase/20260223_094958/table2_kpis_mean_raw.csv`
 - iter47 long: `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0019_h60_long_full20_withbase/20260223_095026/table2_kpis_mean_raw.csv`
 - iter48 short: `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0025_h60_short_full20_withbase/20260223_095833/table2_kpis_mean_raw.csv`
 - iter48 long: `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0025_h60_long_full20_withbase/20260223_095900/table2_kpis_mean_raw.csv`
 - new gate deltas (`CNN-DDQN - Hybrid A*-MPC`):
  - iter6 short/mid/long: `ΔSR=+0.000/-0.400/+0.000`, `ΔLen=+0.2733/-0.9139/+0.9742`, `ΔTime=+2.4900/+0.2633/+1.3700`, `ΔCurv=+0.085693/+0.046367/+0.100965`
  - iter7 short/mid/long: `ΔSR=-0.200/+0.000/+0.000`, `ΔLen=-1.2912/+1.6558/+0.8634`, `ΔTime=-0.2000/+2.0600/+1.0700`, `ΔCurv=-0.001931/+0.044993/+0.069156`
  - iter8 short/mid/long: `ΔSR=-0.200/-0.400/-0.200`, `ΔLen=+14.2185/+0.4817/+4.2839`, `ΔTime=+17.3000/+0.7800/+7.4800`, `ΔCurv=+0.058761/+0.037373/+0.147371`
  - iter9 short/mid/long: `ΔSR=-0.400/-0.600/-0.200`, `ΔLen=+7.6033/+9.6855/+21.9580`, `ΔTime=+5.2500/+6.8050/+12.5425`, `ΔCurv=+0.113559/+0.113894/+0.178721`
  - iter10 short/mid/long: `ΔSR=-0.200/+0.000/-0.400`, `ΔLen=+8.1029/+16.5516/+26.4317`, `ΔTime=+7.6375/+12.4000/+20.4133`, `ΔCurv=+0.197484/+0.192980/+0.209274`
  - iter11 short/mid/long: `ΔSR=-0.600/-0.600/-0.400`, `ΔLen=+8.5769/+14.8181/+24.1104`, `ΔTime=+4.0250/+11.5300/+18.9467`, `ΔCurv=+0.013541/+0.066527/+0.148825`
  - iter12 short/mid/long: `ΔSR=+0.000/+0.000/-0.400`, `ΔLen=+9.4504/+17.0660/+22.7286`, `ΔTime=+6.6300/+14.1200/+24.0633`, `ΔCurv=+0.098877/+0.192016/+0.228503`
  - iter13 short/mid/long: `ΔSR=+0.000/-0.200/-0.800`, `ΔLen=+2.9500/+14.2731/+32.3369`, `ΔTime=+7.7300/+22.7300/+21.1300`, `ΔCurv=+0.283662/+0.471229/+0.217925`
  - iter14 short/mid/long: `ΔSR=-0.200/+0.000/-0.200`, `ΔLen=-1.0105/+0.0473/+1.8267`, `ΔTime=-0.6375/+0.2200/+1.5925`, `ΔCurv=+0.050395/+0.058223/+0.099700`
  - iter15 short/mid/long: `ΔSR=-0.200/+0.000/-0.200`, `ΔLen=-1.2912/+1.6601/+0.5252`, `ΔTime=-0.2000/+2.1100/+0.8300`, `ΔCurv=-0.001931/+0.049692/+0.063114`
  - iter16 short/mid/long: `ΔSR=-0.200/-0.200/+0.000`, `ΔLen=-1.1226/+1.3755/+1.7113`, `ΔTime=-0.6875/+4.0300/+5.4100`, `ΔCurv=+0.034446/+0.069245/+0.096009`
  - iter17 short/mid/long: `ΔSR=-0.200/-0.200/-0.400`, `ΔLen=-1.0835/+0.3474/+3.4743`, `ΔTime=-0.6625/+0.4675/+7.3800`, `ΔCurv=+0.022110/+0.042381/+0.123238`
  - iter18 short/mid/long: `ΔSR=+0.000/-0.200/+0.000`, `ΔLen=+2.2200/+3.1837/+2.0088`, `ΔTime=+8.1300/+6.6050/+1.7900`, `ΔCurv=+0.163429/+0.112781/+0.140018`
  - iter19 short/mid/long: `ΔSR=-0.400/-0.200/-0.400`, `ΔLen=-2.1082/-0.1574/+0.8991`, `ΔTime=-1.0833/+2.0050/+2.3133`, `ΔCurv=-0.033810/+0.053324/+0.064787`
  - iter20 short/mid/long: `ΔSR=-0.200/-0.400/-0.800`, `ΔLen=+3.4283/+1.8184/+2.9520`, `ΔTime=+4.6250/+3.7633/+3.8800`, `ΔCurv=+0.094259/+0.072498/+0.082539`
  - iter21 short/mid/long: `ΔSR=-0.400/-0.200/-0.600`, `ΔLen=-2.3091/+2.4022/+2.7409`, `ΔTime=-1.1833/+10.0050/+1.9800`, `ΔCurv=+0.011402/+0.068140/+0.127167`
  - iter22 short/mid/long: `ΔSR=-0.200/+0.000/-0.200`, `ΔLen=-1.2912/+1.6660/+0.6902`, `ΔTime=-0.2000/+2.0900/+0.8800`, `ΔCurv=-0.001931/+0.049762/+0.064975`
  - iter23 short/mid/long: `ΔSR=-0.200/+0.000/+0.000`, `ΔLen=-2.1582/-0.6153/-0.5872`, `ΔTime=-1.0375/+0.6300/+0.0800`, `ΔCurv=-0.017899/+0.070544/+0.007390`
  - iter24 short/mid/long: `ΔSR=+0.000/-0.200/-0.200`, `ΔLen=-1.0569/+0.3507/-0.1226`, `ΔTime=-0.3900/+0.2300/+0.5800`, `ΔCurv=+0.016018/+0.021342/+0.044549`
  - iter25 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.6342/-1.1599/-1.0481`, `ΔTime=-1.3300/+0.3000/-0.1100`, `ΔCurv=+0.020555/+0.067915/+0.008201`
  - iter26 short/mid/long: `ΔSR=+0.000/-0.200/-0.200`, `ΔLen=-2.5793/+0.2332/-0.7387`, `ΔTime=-1.2700/+6.6550/+0.2475`, `ΔCurv=+0.024839/+0.082897/+0.023740`
  - iter27 short/mid/long: `ΔSR=-0.200/+0.000/+0.000`, `ΔLen=-3.6040/-1.6124/-1.3131`, `ΔTime=-1.7750/+0.0500/-0.2700`, `ΔCurv=+0.016947/+0.068318/+0.008261`
  - iter28 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.7318/-1.1599/-1.0481`, `ΔTime=-1.6000/+0.3000/-0.1100`, `ΔCurv=+0.020961/+0.067915/+0.008201`
  - iter29 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.6339/-1.1533/-1.0513`, `ΔTime=-1.3300/+0.3300/-0.1200`, `ΔCurv=+0.020621/+0.067999/+0.008256`
  - iter30 short/mid/long: `ΔSR=+0.000/-0.200/+0.000`, `ΔLen=-2.5793/+0.2149/+0.4192`, `ΔTime=-1.2700/+6.6425/+1.7200`, `ΔCurv=+0.024839/+0.082388/+0.026110`
  - iter31 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.5793/-0.1306/-0.5369`, `ΔTime=-1.2700/+5.7500/+0.9900`, `ΔCurv=+0.024839/+0.107921/+0.045249`
  - iter32 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.6208/-1.1017/-0.9498`, `ΔTime=-1.3300/+0.3300/-0.1200`, `ΔCurv=+0.019560/+0.069576/+0.007490`
  - iter33 short/mid/long: `ΔSR=+0.000/+0.000/-0.200`, `ΔLen=-2.6040/-0.7769/-0.8771`, `ΔTime=-1.3200/+0.9700/-0.1650`, `ΔCurv=+0.018609/+0.100912/+0.012065`
  - iter34 short/mid/long: `ΔSR=+0.000/+0.000/-0.200`, `ΔLen=-2.6208/-0.9845/-0.5702`, `ΔTime=-1.3300/+0.7100/-0.0025`, `ΔCurv=+0.019560/+0.071521/+0.016168`
  - iter35 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.6133/-0.9376/-0.3637`, `ΔTime=-1.3200/+0.9800/+0.2000`, `ΔCurv=+0.018468/+0.068749/+0.017812`
  - iter36 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.6208/-1.1377/-0.9498`, `ΔTime=-1.3300/+0.1100/-0.1200`, `ΔCurv=+0.019560/+0.057419/+0.007490`
  - iter37 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.6186/-1.1350/-0.9509`, `ΔTime=-1.3200/+0.1200/-0.1200`, `ΔCurv=+0.019617/+0.057460/+0.007576`
  - iter38 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.6208/-1.0987/-0.9498`, `ΔTime=-1.3300/+0.1500/-0.1200`, `ΔCurv=+0.019560/+0.054722/+0.007490`
  - iter39 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-0.5911/+0.2831/+0.1027`, `ΔTime=+0.5700/+0.9900/+0.7300`, `ΔCurv=+0.054146/+0.052398/+0.016759`
- iter40 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.6220/-1.1718/-1.1054`, `ΔTime=-1.3300/+0.0900/-0.1400`, `ΔCurv=+0.019594/+0.057609/+0.008304`
- iter41 short/mid/long: `ΔSR=+0.000/-0.200/-0.400`, `ΔLen=-0.8100/+1.9877/+3.5508`, `ΔTime=-0.2200/+3.5425/+4.0100`, `ΔCurv=-0.024898/+0.020388/+0.029146`
- iter42 short/mid/long (`cnn-pddqn`): `ΔSR=-0.200/-0.200/-0.600`, `ΔLen=+0.1707/+2.6254/+6.8958`, `ΔTime=+1.4125/+3.2050/+6.7600`, `ΔCurv=+0.099053/+0.088106/+0.117315`
- iter43 short/mid/long: `ΔSR=+0.000/+0.000/+0.000`, `ΔLen=-2.6220/-1.1718/-1.1048`, `ΔTime=-1.3300/+0.0900/-0.1300`, `ΔCurv=+0.019594/+0.057609/+0.008361`
- iter44 short/mid/long: `ΔSR=+0.000/+0.000/-0.200`, `ΔLen=-2.3777/-0.8283/-0.8253`, `ΔTime=-0.7600/+0.7100/-0.1650`, `ΔCurv=+0.044134/+0.074414/+0.017628`
 - iter45 short/long: `ΔSR=-0.800/-0.800`, `ΔLen=-3.8650/+22.1077`, `ΔTime=-2.1700/+18.9200`, `ΔCurv=-0.068477/+0.145456`
 - iter46 short/long (`CNN-PDDQN`): `ΔSR=-0.850/-0.850`, `ΔLen=-2.6653/N/A`, `ΔTime=+2.5553/N/A`, `ΔCurv=-0.106203/N/A`
 - iter47 short/long: `ΔSR=-0.300/-0.150`, `ΔLen=+0.1243/+0.7222`, `ΔTime=+0.4596/+2.4258`, `ΔCurv=-0.041866/+0.040946`
 - iter48 short/long: `ΔSR=-0.250/-0.300`, `ΔLen=+0.2903/-0.1264`, `ΔTime=+0.5296/+2.1566`, `ΔCurv=-0.019408/+0.019195`
 - result: iter6/iter7/iter8/iter9/iter10/iter11/iter12/iter13/iter14/iter15/iter16/iter17/iter18/iter19/iter20/iter21/iter22/iter23/iter24/iter25/iter26/iter27/iter28/iter29/iter30/iter31/iter32/iter33/iter34/iter35/iter36/iter37/iter38/iter39/iter40/iter41/iter42/iter43/iter44/iter45/iter46/iter47/iter48 all fail gate; none is kept.

Fixed mid (14-42m) infer commands (strict vs hybrid, runs=20):

```bash
conda run -n ros2py310 python infer.py --profile repro_20260211_v5_reval_v3p11_strict_mid_pairs20_v1
conda run -n ros2py310 python infer.py --profile repro_20260211_v5_reval_v3p11_hybrid_mid_pairs20_v1
```

v6p1 timeout-tuned fixed pairs infer (hybrid/shielded, runs=20; checkpoint pinned in profile):

```bash
# NOTE: v6p1 long/mid gating regresses short; keep v6 for short.
conda run -n ros2py310 python infer.py --profile repro_20260211_v6_timeout_tune_hybrid_short_pairs20_v1
conda run -n ros2py310 python infer.py --profile repro_20260211_v6p1_timeout_tune_hybrid_mid_pairs20_v1
conda run -n ros2py310 python infer.py --profile repro_20260211_v6p1_timeout_tune_hybrid_long_pairs20_v1
```

### Train live view (pygame, RL stage only)

Default is off. Enable it explicitly during training:

```bash
conda run -n ros2py310 python train.py --profile repro_20260210_train_live_view_pygame_smoke --live-view --live-view-fps 0 --live-view-window-size 900 --live-view-trail-len 300 --live-view-skip-steps 1
```

- Viewer is attached only to RL training episodes (`env+algo`); demo collect/pretrain are not shown.
- Closing the pygame window does not stop training; it auto-falls back to no-view mode.
- If `pygame` is not installed, training continues and prints an install hint.
- Fixed-size vehicle collision box (oriented by heading from `pose_m`) is ON by default; use `--no-live-view-collision-box` to hide it.

### Interactive goal-click game (pygame)

Left-click a goal on the map, pick a planner, and let `mpc` track the planned path.

```bash
conda run -n ros2py310 python game.py --profile repro_20260212_interactive_game_forest_a_v1
```

Planner hotkeys: `1`=hybrid A*, `2`=RRT*, `3`=grid A*, `4`=cnn-ddqn (requires `--rl-checkpoint <path>`).  
Other: `R` reset, `SPACE` pause, `P` replan.

## 版本总索引（v1 → v6p7）

> 说明：本索引用于统一 `docs/versions/` 的重编号口径；历史目录 `v3p1`~`v3p11` 保留原记录，未纳入本轮重编号；`v4`~`v8p3` 已于 2026-02-09 清理（误混入本仓库版本链）。

| 版本 | 目录 | 主 config | 关键 run | 最佳 SR（CNN short/long） | 基线 SR（Hybrid short/long） | 状态 |
|---|---|---|---|---|---|---|
| `v1` | `docs/versions/v1/` | `configs/repro_20260208_forest_a_cnn_ddqn_strict_no_fallback_v1_smoke.json` | `runs/repro_20260208_forest_a_cnn_ddqn_strict_no_fallback_v1_smoke/train_20260209_002017` | `0.0 / 0.0` | `1.0 / 1.0` | 未通过 |
| `v2` | `docs/versions/v2/` | `configs/repro_20260209_forest_a_cnn_ddqn_strict_no_fallback_v2_smoke.json` | `runs/repro_20260209_forest_a_cnn_ddqn_strict_no_fallback_v2_smoke/train_20260209_083246` | `0.0 / 0.0` | `1.0 / 1.0` | 未通过 |
| `v3` | `docs/versions/v3/` | `configs/repro_20260209_forest_a_cnn_ddqn_strict_no_fallback_v3_smoke.json` | `runs/repro_20260209_forest_a_cnn_ddqn_strict_no_fallback_v3_smoke_fast4pre_h20mp0_ms1200/20260209_123403` | `0.5 / 0.1` | `0.9 / 1.0` | 未通过 |

### 增量版本（v3p1 → v6p7）

| 版本 | 目录 | 主 config | 关键 run | 最佳 SR（CNN short/long） | 基线 SR（Hybrid short/long） | 状态 |
|---|---|---|---|---|---|---|
| `v3p12` | `docs/versions/v3p12/` | `configs/repro_20260209_forest_a_cnn_ddqn_strict_no_fallback_v3p12_smoke_c_fast.json` | `runs/repro_20260209_forest_a_cnn_ddqn_strict_no_fallback_v3p12_full20_cfast/20260210_024622` | `0.0 / 0.0` | `0.95 / 1.0` | 未通过 |
| `v4p1` | `docs/versions/v4p1/` | `configs/repro_20260210_forest_a_cnn_ddqn_strict_no_fallback_v4p1_smoke.json` | `runs/repro_20260210_forest_a_cnn_ddqn_strict_no_fallback_v4p1_smoke_iter2_demo4k_infer10/20260210_135524` | `0.1 / 0.0` | `0.9 / 1.0` | 未通过 |
| `v4p2` | `docs/versions/v4p2/` | `configs/repro_20260210_forest_a_cnn_ddqn_strict_no_fallback_v4p2_smoke.json` | `runs/repro_20260210_forest_a_cnn_ddqn_strict_no_fallback_v4p2_smoke_iter1_aux02_infer10/20260210_145730` | `0.0 / 0.0` | `0.9 / 1.0` | 未通过 |
| `v4p3` | `docs/versions/v4p3/` | `configs/repro_20260210_forest_a_cnn_ddqn_strict_no_fallback_v4p3_smoke300.json` | `runs/repro_20260210_forest_a_cnn_ddqn_strict_no_fallback_v4p3_smoke300_iter1_ep300_aux001_infer10/20260210_155934` | `0.2 / 0.0` | `0.9 / 1.0` | 未通过 |
| `v4p3p1` | `docs/versions/v4p3p1/` | `configs/repro_20260210_forest_a_cnn_ddqn_strict_no_fallback_v4p3p1_smoke300.json` | `runs/repro_20260210_forest_a_cnn_ddqn_strict_no_fallback_v4p3p1_smoke300_iter1_sp03_infer10/20260210_164044` | `0.0 / 0.0` | `0.9 / 1.0` | 未通过 |
| `v5` | `docs/versions/v5/` | `configs/repro_20260211_forest_a_cnn_ddqn_v5_smoke_midcover_v1.json` | `runs/repro_20260211_v5_compare4_hybrid_long_pairs20_v1/20260211_095351` | `0.75 / 0.85` | `0.95 / 0.90` | 未通过 |
| `v6` | `docs/versions/v6/` | `configs/repro_20260211_v6_timeout_tune_hybrid_long_pairs20_v1.json` | `runs/repro_20260211_v6_timeout_tune_hybrid_long_pairs20_v1/20260211_214602` | `0.90 / 0.70` | `0.95 / 0.90` | 未通过 |
| `v6p1` | `docs/versions/v6p1/` | `configs/repro_20260211_v6p1_timeout_tune_hybrid_long_pairs20_v1.json` | `runs/repro_20260211_v6p1_timeout_tune_hybrid_long_pairs20_v1/20260212_003414` | `0.70 / 0.95` | `0.95 / 0.90` | 未通过 |
| `v6p2` | `docs/versions/v6p2/` | `configs/repro_20260211_v6p1_timeout_tune_hybrid_long_pairs20_v1.json` | `runs/repro_20260211_v6p1_timeout_tune_hybrid_long_pairs20_v1/20260212_003414` | `0.70 / 0.95` | `0.95 / 0.90` | 未通过 |
| `v6p2p2` | `docs/versions/v6p2p2/` | `configs/v6p2p2.json` | `runs/repro_20260219_v6p2p2_reward_sweep_kt0p1_kd0p8_infer20/20260219_123433` | `0.75 / 0.55` | `0.95 / 1.00` | 未通过（待 full） |
| `v6p2p3` | `docs/versions/v6p2p3/` | `configs/v6p2p3.json` | `runs/v6p2p3/train_20260219_142104/infer/20260219_145315` | `0.80 / 1.00` | `1.00 / 1.00` | 已运行（runs=5，待 full20） |
| `v6p2p4` | `docs/versions/v6p2p4/` | `configs/v6p2p4.json` | `runs/v6p2p4/train_20260219_153029/infer/20260219_161252` | `0.80 / 1.00` | `1.00 / 1.00` | 已运行（runs=5，含 DDPG/SAC 对比，待 full20） |
| `v6p2p5` | `docs/versions/v6p2p5/` | `configs/v6p2p5.json` | `runs/v6p2p5_quickcheck/20260219_025226` | `1.00 / N/A` | `1.00 / N/A` | 已完成代码隔离（含 quickcheck，待 smoke/full） |
| `v6p3` | `docs/versions/v6p3/` | `configs/v6p3.json` | `runs/repro_20260223_v6p2p1_minprogneg002_gtol25_stop025_minod0025_h60_long_full20_withbase/20260223_095900` | `1.00 / 1.00` | `1.00 / 1.00` | 已运行（迭代至 iter48；short/long 门槛未过，待继续） |
| `v6p4` | `docs/versions/v6p4/` | `configs/v6p4.json` | `N/A` | `N/A / N/A` | `N/A / N/A` | 已完成配置升级（待 smoke/full） |
| `v6p5` | `docs/versions/v6p5/` | `configs/v6p5.json` | `N/A` | `N/A / N/A` | `N/A / N/A` | 已完成局部高分辨率观测 + CNN BatchNorm 改造与 self-check（待 smoke/full） |
| `v6p6` | `docs/versions/v6p6/` | `configs/repro_20260222_fair_hybrid_candF_train_infer_v1.json` | `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815` | `1.00 / 0.95` | `0.95 / 0.90` | 已归档（2026-02-23 新增 lenpush13-od00205：short/long full20 同时满足严格三指标门槛；short `ΔSR=+0.00, ΔLen=-0.6968, ΔCurv=-0.017457`，long `ΔSR=+0.00, ΔLen=-0.2087, ΔCurv=-0.000431`） |
| `v6p7` | `docs/versions/v6p7/` | `configs/repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1.json` | `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815` | `0.95 / 0.90` | `0.95 / 0.90` | 已归档（从 v6p6 独立出最佳候选归档；保留原 v6p6 不改，v6p7 作为冻结复现版本） |

- baseline-only（`--skip-rl`）输出不计入上表；请单独查看 `runs/outputs_forest_baselines/*`、`runs/repro_20260207_*` 等目录。
- 详细四件套请见 `docs/versions/README.md` 与各版本目录。

## Recommended iteration workflow (time-first)

For daily DDQN/CNN tuning loops, use a two-stage flow to reduce turnaround time:

1. Stage 0 (sanity):

```bash
conda run -n ros2py310 python train.py --self-check
conda run -n ros2py310 python infer.py --self-check
```

2. Stage 1 (smoke-first, short loop):

```bash
conda run -n ros2py310 python train.py --profile repro_20260211_forest_a_cnn_ddqn_v5_smoke_midcover_v1
conda run -n ros2py310 python infer.py --profile repro_20260211_forest_a_cnn_ddqn_v5_smoke_midcover_v1
```

3. Stage 2 (full gate, only after smoke shows clear progress):

```bash
conda run -n ros2py310 python infer.py --profile repro_20260211_forest_a_cnn_ddqn_v5_smoke --models runs/repro_20260211_v5_retrain_v3p11_smoke/train_20260211_080356/models --out repro_20260211_v5_full20 --runs 20
```

Default expectation: do not jump directly to long full evaluations unless smoke indicates meaningful improvement.

## Final acceptance gate (short/long suites, runs=20)

Final claims must be reported on both short and long suites with `runs=20` per suite.

Use `table2_kpis_mean_raw.csv` and compare `CNN-DDQN` against `Hybrid A*-MPC` with all conditions below:

- `success_rate(CNN-DDQN) >= success_rate(Hybrid A*-MPC)`
- `avg_path_length(CNN-DDQN) < avg_path_length(Hybrid A*-MPC)`
- `avg_curvature_1_m(CNN-DDQN) < avg_curvature_1_m(Hybrid A*-MPC)`

Goal module note (2026-02-21): `--goal-tolerance-m` controls the near-goal region for shaping, while
`--goal-terminal-tolerance-m` controls terminal success and defaults to a stricter `0.5m`.

If any suite fails any condition above, the final gate is considered failed.

Inference regime naming note: this repo distinguishes `strict-argmax` (legacy label: strict no-fallback) vs `shielded/masked/hybrid`. `strict-argmax` means pure `argmax(Q)` inference (no masking/top-k/stop-override/replacement/heuristic takeover/planner takeover); masks may be computed for logging only. If any inference-time intervention is enabled, label it `shielded/masked/hybrid` (not `strict-argmax`).

### Strict-argmax vs hybrid re-eval (fixed pairs)

To compare checkpoints fairly without random-pair drift, evaluate on **fixed random pairs** (short/long suites) and report two regimes:

- `strict-argmax`: pass `--forest-no-fallback` (pure `argmax(Q)`).
- `hybrid/shielded`: pass `--no-forest-no-fallback` (allows stop-override + replacement only; no heuristic fallback).

Fixed pairs (forest_a, short/long suites, 20 each):

- `configs/repro_20260210_forest_a_pairs_short20_v1.json`
- `configs/repro_20260210_forest_a_pairs_long20_v1.json`

Template (reuse a profile to keep env/action-space settings consistent with the checkpoint):

```bash
PROFILE=repro_20260211_forest_a_cnn_ddqn_v5_smoke
MODELS_DIR="runs/<exp>/<train_timestamp>/models"

# strict-argmax (short)
conda run -n ros2py310 python infer.py --profile "$PROFILE" --baselines \\
  --envs forest_a::short --no-rand-two-suites --random-start-goal --runs 20 \\
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json \\
  --models "$MODELS_DIR" --out repro_reval_strict_short_pairs20 \\
  --forest-no-fallback

# hybrid/shielded (short)
conda run -n ros2py310 python infer.py --profile "$PROFILE" --baselines \\
  --envs forest_a::short --no-rand-two-suites --random-start-goal --runs 20 \\
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json \\
  --models "$MODELS_DIR" --out repro_reval_hybrid_short_pairs20 \\
  --no-forest-no-fallback
```

For the long suite, replace `forest_a::short` + `pairs_short20` with `forest_a::long` + `pairs_long20`.

## Demonstrations (DQfD)

By default, training uses `--demo-mode dqfd` (strict DQfD-style):

- Prioritized experience replay (PER) + importance sampling (IS) weights
- 1-step TD loss + n-step TD loss + large-margin expert loss + L2 regularization
- No behavior cloning CE loss (to match the DQfD definition)

To reproduce the previous demo stabilizer behavior, use `--demo-mode legacy`.

For A*+MPC expert training with curve optimization (shortcut + resample + minimum-turn-radius + dual-circle collision checks),
use `--forest-expert astar_mpc` together with `--forest-astar-opt-*` and `--forest_mpc_*` flags, or load profile:

```bash
conda run -n ros2py310 python train.py --profile repro_20260208_forest_a_cnn_ddqn_dqfd_astar_mpc_curveopt_300
```

Paper copies + BibTeX are archived under `paper/dqfd_refs/`.

## Baseline eval (no RL checkpoints required)

`--baselines all` now includes six baselines (fixed order):

1. `astar`
2. `hybrid_astar`
3. `rrt_star`
4. `astar_mpc` (`A*-MPC`)
5. `hybrid_astar_mpc` (`Hybrid A*-MPC`)
6. `rrt_mpc` (`RRT-MPC`)

Run all six on CPU:

```bash
conda run -n ros2py310 python infer.py --envs forest_a --out outputs_forest_baselines --baselines all --skip-rl --runs 5 --device cpu
```

Run only MPC-combo baselines:

```bash
conda run -n ros2py310 python infer.py --envs forest_a --out outputs_forest_mpc_baselines --baselines astar_mpc hybrid_astar_mpc rrt_mpc --skip-rl --runs 5 --device cpu
```

### Fixed random pairs (fair baseline comparison)

Use the frozen random-pair profile to compare planners on the exact same `(start, goal)` samples:

```bash
conda run -n ros2py310 python infer.py --profile repro_20260206_6baselines_fair_forest_a_fixedpairs --skip-rl
```

This profile reads pairs from `configs/repro_20260206_6baselines_fair_forest_a_pairs.json`.

Suite-split fixed pairs (short/long, 20 each):

- `configs/repro_20260210_forest_a_pairs_short20_v1.json`
- `configs/repro_20260210_forest_a_pairs_long20_v1.json`

Legacy `forest_baseline_mpc_*` profile keys are ignored during infer config loading (deprecated).

## Success definition

Forest bicycle success is:

- `reached_pose`: within goal tolerance, and (optionally) within a heading-to-goal tolerance
- `reached_stop`: stopped and nearly straight wheels (near-zero `|v|` and `|delta|`)
- `reached` / "success" == `reached_pose AND reached_stop`

Implemented in `forest_vehicle_dqn/env.py` (`AMRBicycleEnv._step_with_controls`, `_goal_pose_reached`, `_goal_stop_reached`).

More runnable examples + flag reference: [`runtxt.md`](runtxt.md).
