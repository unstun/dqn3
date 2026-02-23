# v6p7 - 变更

## 版本意图
- 将已验证通过门槛的 `lenpush13-od00205` 单独归档为新版本，避免改变 `v6p6` 原始叙事与索引口径。

## 相对 v6p6 的核心改动（old -> new）
- 主配置：
  - `configs/repro_20260222_fair_hybrid_candF_train_infer_v1.json`
  - -> `configs/repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1.json`
- 模型 checkpoint：
  - `runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models`
  - -> `runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`
- 推理参数：
  - `forest_adm_horizon: 40 -> 60`
  - `forest_topk: 10 -> 10`（不变）
  - `forest_min_progress_m: -0.04 -> -0.070`
  - `forest_min_od_m: 0.021 -> 0.0205`
- 保持不变：
  - `goal_tolerance_m=1.5`
  - `goal_terminal_tolerance_m=1.0`
  - `goal_stop_speed_m_s=0.25`
  - `goal_stop_delta_deg=3.0`
  - fixed short/long pairs + `runs=20`

## 代码改动
- 无训练/推理实现代码变动；本版为配置与文档归档版本。

## 新增文件
- `configs/repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1.json`
- `docs/versions/v6p7/README.md`
- `docs/versions/v6p7/CHANGES.md`
- `docs/versions/v6p7/RESULTS.md`
- `docs/versions/v6p7/runs/README.md`
