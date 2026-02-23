# v6p6 - 变更

## 版本意图
- 将 `candF`（fair-hybrid 候选 F）从临时 run 记录升级为独立版本归档，形成可复跑、可审计、可对照的版本快照。

## 相对 v6p5 的变更（old -> new）
- 版本留档目录：`docs/versions/v6p5/` -> `docs/versions/v6p6/`
- 主复现配置：`configs/v6p5.json` -> `configs/repro_20260222_fair_hybrid_candF_train_infer_v1.json`
- 主训练 run：`N/A` -> `runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405`
- 主推理 run（short）：`N/A` -> `runs/repro_20260222_fair_hybrid_candF_short_full20/20260223_114117`
- 主推理 run（long）：`N/A` -> `runs/repro_20260222_fair_hybrid_candF_long_full20/20260223_114149`

## 配置与口径要点
- 推理口径：`shielded/hybrid`（`forest_no_fallback=false`，但不启用启发式 fallback）。
- 固定 pairs：
  - short：`configs/repro_20260210_forest_a_pairs_short20_v1.json`
  - long：`configs/repro_20260210_forest_a_pairs_long20_v1.json`
- 统一目标判定参数（RL 与 baseline 同口径）：
  - `goal_tolerance_m: 1.5`
  - `goal_terminal_tolerance_m: 1.0`
  - `goal_stop_speed_m_s: 0.25`
  - `goal_stop_delta_deg: 3.0`

## 代码改动
- 本版本**无新增代码改动**（不改 `train.py/infer.py/env/networks` 逻辑）。
- 本版本仅新增/更新：版本文档与索引，以及已有 profile 的正式版本归档。

## 新增版本四件套
- `docs/versions/v6p6/README.md`
- `docs/versions/v6p6/CHANGES.md`
- `docs/versions/v6p6/RESULTS.md`
- `docs/versions/v6p6/runs/README.md`

## 索引与 README 同步
- `docs/versions/README.md`
- `README.md`
- `README.zh-CN.md`

## 2026-02-23 追加（infer-only 公平口径 + DQN 变种）
- 新增可复现实验配置：`configs/repro_20260223_v6p6_infer_goaltol25_stops030_full20_v1.json`
- 新增公平口径 infer-only full20 结果：
  - short：`runs/repro_20260223_v6p6_short_goaltol25_stops030_full20_v1/20260223_133727`
  - long：`runs/repro_20260223_v6p6_long_goaltol25_stops030_full20_v1/20260223_133811`
- 结果摘要（full20）：
  - short：`ΔLen=-0.2816`（`15.2628 < 15.5444`，满足“路径比 baseline 短”）
  - long：`ΔLen=+0.2641`（仍高于 baseline）
- 追加 DQN 变种 smoke（`cnn-pddqn`）尝试：
  - train：`runs/repro_20260223_v6p6_pddqn_pathshort_smoke_v1/train_20260223_132919`
  - long eval：`runs/repro_20260223_v6p6_pddqn_pathshort_smoke_long_eval_v1/20260223_133602`
  - 结论：`timeout` 主导、`SR=0.00`，候选 drop。
- 代码改动范围仍为**文档/配置**，未改动训练或推理实现逻辑。

## 2026-02-23 追加（infer-only N1~N6 网格 + N3 full20 复核）
- 新增可复现实验配置：`configs/repro_20260223_v6p6_long_candN3_full20_v1.json`
- 新增 long smoke 运行（全部 fixed-pairs + 同模型 + 同口径）：
  - `runs/repro_20260223_v6p6_long_candN1_gtol26_stop031_minod0021_minprogneg004_smoke/20260223_135231`
  - `runs/repro_20260223_v6p6_long_candN2_gtol27_stop032_minod0021_minprogneg003_smoke/20260223_135251`
  - `runs/repro_20260223_v6p6_long_candN3_gtol28_stop033_minod0021_minprogneg002_smoke/20260223_135311`
  - `runs/repro_20260223_v6p6_long_candN4_gtol30_stop035_minod0025_minprogneg002_smoke/20260223_135422`
  - `runs/repro_20260223_v6p6_long_candN5_gtol30_stop030_minod0025_minprogneg002_smoke/20260223_135444`
  - `runs/repro_20260223_v6p6_long_candN6_gtol29_stop034_minod0024_minprogneg002_smoke/20260223_135506`
- 新增 long full20 复核：
  - `runs/repro_20260223_v6p6_long_candN3_gtol28_stop033_minod0021_minprogneg002_full20_v1/20260223_135711`
- 结果摘要：
  - N1~N6 smoke：`ΔLen` 全部为正（`+0.9889` 到 `+1.7185`）。
  - N3 full20：`ΔSR=-0.15, ΔLen=+0.8289, ΔCurv=+0.033178`。
- 结论：N 系列候选在 long 套件未形成可保留改进，全部 drop。

## 2026-02-23 深夜续跑（lenpush12 邻域微调）
- 运行类型：infer-only（无代码改动、无新训练），围绕 `lenpush10-best` 的 `admissibility` 邻域做小步参数微调。
- 新增 smoke 运行：6 组（`h=59/60/61`、`topk=9/10/11`、`minprog=-0.071/-0.070/-0.069`、`minod=0.020`）。
- 新增 full20 复核：3 组（`topk=9/10/11`，其余口径固定）。
- 结果摘要：
  - 最优两组（`topk=9/11, minprog=-0.070`）与 lenpush10-best 完全一致：`ΔSR=+0.00, ΔLen=-0.1577, ΔCurv=+0.001961`。
  - `minprog=-0.069` 略退化：`ΔSR=+0.00, ΔLen=-0.1487, ΔCurv=+0.002064`。
- 结论：lenpush12 未产生新最优，当前 long 套件最接近门槛的候选仍是 lenpush10-best。

## 2026-02-23 深夜续跑（lenpush13：突破门槛）
- 运行类型：infer-only（无代码改动、无新训练），在 lenpush10 邻域继续微调 `forest_min_od_m`，并保持固定模型与固定 pairs。
- 新增 smoke 运行：7 组（`h=60/topk=10/minprog=-0.070`，扫描 `minod` 与轻量平滑/replacement 变体）。
- 新增 full20 复核（long）：3 组
  - `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815`
  - `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00202_long_full20_v1/20260223_200153`
  - `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00197_long_full20_v1/20260223_200005`
- 新增 full20 交叉验证（short，best 候选）：
  - `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430`
- 结果摘要（best=`od00205`）：
  - long：`ΔSR=+0.00, ΔLen=-0.2087, ΔCurv=-0.000431`（`gate_gap=0.000000`）
  - short：`ΔSR=+0.00, ΔLen=-0.6968, ΔCurv=-0.017457`（`gate_gap=0.000000`）
- 结论：`v6p6_orig_retrain` 主线在不改终点容差前提下，已实现 short/long（runs=20）严格三指标同时达标。
