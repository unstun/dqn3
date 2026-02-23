# v6p7 最佳候选归档（lenpush13-od00205）

## 1) 候选身份
- 候选名：`lenpush13-od00205`
- 版本：`v6p7`
- 冻结配置：`configs/repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1.json`

## 2) 关键 run 路径
- long：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815`
- short：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430`

## 3) 相对 v6p6 初始基线（candF）的改动
- 模型：
  - `runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models`
  - -> `runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`
- 参数：
  - `forest_adm_horizon: 40 -> 60`
  - `forest_topk: 10 -> 10`（不变）
  - `forest_min_progress_m: -0.04 -> -0.070`
  - `forest_min_od_m: 0.021 -> 0.0205`
- 保持不变：
  - `goal_tolerance_m=1.5`
  - `goal_terminal_tolerance_m=1.0`
  - `goal_stop_speed_m_s=0.25`
  - `goal_stop_delta_deg=3.0`
  - fixed pairs + `runs=20`

## 4) 门槛结果
- short：`dSR=+0.00, dLen=-0.6968, dCurv=-0.017457`，`gate_gap=0.0`
- long：`dSR=+0.00, dLen=-0.2087, dCurv=-0.000431`，`gate_gap=0.0`

## 5) 结论
- 该候选在 short/long full20 两套件同时满足严格三指标门槛，作为 `v6p7` 主归档候选。
