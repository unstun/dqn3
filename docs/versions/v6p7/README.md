# v6p7 版本说明

- 版本类型：**Minor（p+1）**
- 上一版本：`v6p6`
- 本版目标：将 `lenpush13-od00205` 作为独立版本归档，避免继续改写 `v6p6` 原档案。
- 本版口径：`shielded/hybrid`（推理阶段允许 admissible-action masking 与 top-k 重选，不启用启发式 fallback）。

## 主配置与代表 run
- 主配置：`configs/repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1.json`
- 训练模型：`runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`
- short full20：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430`
- long full20：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815`

## 相对 v6p6 的改动（old -> new）
- 模型 checkpoint：
  - `runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models`
  - -> `runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`
- `forest_adm_horizon`（可行动作前瞻步数）：`40 -> 60`
- `forest_topk`（候选重选上限）：`10 -> 10`（不变）
- `forest_min_progress_m`（最小进展阈值）：`-0.04 -> -0.070`
- `forest_min_od_m`（最小障碍距离阈值）：`0.021 -> 0.0205`
- 终点判定参数、fixed pairs、`runs=20`：保持不变（公平口径锁定）。

## 门槛结果（short/long + runs=20）
- short：`dSR=+0.00, dLen=-0.6968, dCurv=-0.017457`，`gate_gap=0.0`
- long：`dSR=+0.00, dLen=-0.2087, dCurv=-0.000431`，`gate_gap=0.0`
- 结论：`v6p7` 满足严格三指标门槛。

## 复现命令（SSH-first）
```bash
# short full20
ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1 --envs forest_a::short --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json --runs 20"'

# long full20
ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20"'
```
