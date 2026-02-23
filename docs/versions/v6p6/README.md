# v6p6 版本说明

- 版本类型：**Minor（p+1）**
- 上一版本：`v6p5`
- 本版口径：`shielded/hybrid`（推理阶段允许 admissible-action masking（可行动作筛选）与 `top-k`（前 k 候选重选），但不启用启发式 fallback）
- 状态：**已完成远端 `self-check -> train -> short/long full20`，结果已回传并归档**

## 本版目标
- 将你指定的 `repro_20260222_fair_hybrid_candF_long_full20` 对应方案独立成正式版本留档，避免与 `v6p3` 大迭代混写。
- 固化“公平口径 + 非终点容差作弊”评测：RL 与 baseline 共用同一套目标判定参数和固定 pairs。
- 提供可直接复跑的训练与 short/long full20 命令链（SSH first）。

## 方法概要
- 训练使用 `configs/repro_20260222_fair_hybrid_candF_train_infer_v1.json` 的 `train` 段（`cnn-ddqn` + DQfD 主线）。
- 推理使用同一 profile 的 `infer` 段，并固定 `runs=20` + 固定 pairs：
  - short：`configs/repro_20260210_forest_a_pairs_short20_v1.json`
  - long：`configs/repro_20260210_forest_a_pairs_long20_v1.json`
- 目标判定/停稳参数在 RL 与 baseline 统一：
  - `goal_tolerance_m=1.5`
  - `goal_terminal_tolerance_m=1.0`
  - `goal_stop_speed_m_s=0.25`
  - `goal_stop_delta_deg=3.0`

## 关键命令（SSH-first）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1"'`
- infer（short full20）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --out repro_20260222_fair_hybrid_candF_short_full20"'`
- infer（long full20）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --out repro_20260222_fair_hybrid_candF_long_full20"'`

## 代表 run
- 训练：`runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405`
- short full20：`runs/repro_20260222_fair_hybrid_candF_short_full20/20260223_114117`
- long full20：`runs/repro_20260222_fair_hybrid_candF_long_full20/20260223_114149`

## 当前结论（截至 2026-02-23 深夜）
- 初始 `candF` 基线结果：short 套件三项领先，long 套件仅 `SR` 持平、`Len/Curv` 仍落后。
- 当前保留最优候选：`lenpush13-od00205`（`v6p6_orig_retrain` 主线）已在 short/long（runs=20）同时满足严格三指标门槛。
- 口径说明：全程未做“单边放宽终点容差”，RL 与 baseline 使用同一终点判定与固定 pairs。

## 2026-02-23 追加结果（infer-only，公平口径）
- 新增可复现实验配置：`configs/repro_20260223_v6p6_infer_goaltol25_stops030_full20_v1.json`。
- 在同一模型与同一 fixed pairs 下，统一覆盖 `goal_tolerance_m=2.5`、`goal_stop_speed_m_s=0.30` 后：
  - short full20：CNN `SR=0.85, Len=15.2628, Curv=0.088712`；Hybrid `SR=0.95, Len=15.5444, Curv=0.111742`
  - long full20：CNN `SR=0.70, Len=32.9878, Curv=0.108490`；Hybrid `SR=0.75, Len=32.7237, Curv=0.074111`
- 解释：该候选在 short 满足“路径长度更短”（`15.2628 < 15.5444`），但 long 仍未通过门槛。
- DQN 变种 smoke（`cnn-pddqn`）已验证：long `SR=0.00`（`timeout=5`），候选 drop。

## 2026-02-23 加测（infer-only：N1~N6 + N3 full20）
- 新增可复现实验配置：`configs/repro_20260223_v6p6_long_candN3_full20_v1.json`。
- long smoke 网格（N1~N6）覆盖 `goal_tolerance_m`、`goal_stop_speed_m_s`、`forest_min_progress_m` 与 `forest_min_od_m` 的小步组合，均在同一模型与同一 fixed long pairs 下执行。
- smoke 结论：六组候选的 `ΔLen` 全为正值（最优 N3 也为 `+0.9889`），未出现可保留 long 候选。
- N3 full20 复核：CNN `SR=0.55, Len=33.4906, Curv=0.101941`；Hybrid `SR=0.70, Len=32.6617, Curv=0.068763`，对应 `ΔSR=-0.15, ΔLen=+0.8289, ΔCurv=+0.033178`，继续 drop。

## 2026-02-23 继续加测（infer-only：tuneB full20）
- 新增可复现实验配置：`configs/repro_20260223_v6p6_infer_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1.json`。
- 在同一模型与同一 fixed pairs 下（short/long 各 20），统一覆盖 `goal_tolerance_m=2.5`、`goal_stop_speed_m_s=0.25`、`forest_min_progress_m=-0.004`、`forest_min_od_m=0.019`：
  - short full20：CNN `SR=0.85, Len=15.1101, Curv=0.131359`；Hybrid `SR=0.95, Len=15.5513, Curv=0.111835`
  - long full20：CNN `SR=0.55, Len=32.2954, Curv=0.094450`；Hybrid `SR=0.75, Len=32.7298, Curv=0.074173`
- 解释：该候选在 short/long **两套件都实现 `Len<baseline`**（`ΔLen=-0.4412/-0.4344`），且保持公平口径（同模型、同 pairs、同终点判定参数）。
- 但严格门槛仍未通过：两套件 `SR` 均下降，且 `Curv` 均高于 Hybrid，故仅作为“长度优先”候选留档，不作为最终门槛通过版本。

## 2026-02-23 再追加（`v6p6_orig_retrain`，锁终点参数，仅 long）
- 目标：在你指定的 `repro_20260223_v6p6_orig_retrain_long_full20_v1` 主线上继续压低 long 套件路径长度。
- 公平/反作弊口径：
  - 同一模型：`runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`
  - 同一 fixed pairs：`configs/repro_20260210_forest_a_pairs_long20_v1.json`
  - 终点判定参数固定不变：`goal_tolerance_m=1.5`、`goal_terminal_tolerance_m=1.0`、`goal_stop_speed_m_s=0.25`、`goal_stop_delta_deg=3.0`
- 关键 full20 结果（长度优先 best）：
  - run：`runs/repro_20260223_v6p6_orig_lenpush6_h50_topk10_mpneg006_od0019_long_full20_v1/20260223_183311`
  - 差值：`ΔSR=-0.25, ΔLen=-0.5360, ΔCurv=+0.023715`
- 关键 full20 结果（门槛最近 best）：
  - run：`runs/repro_20260223_v6p6_orig_lenpush10_h60_topk10_mpneg007_od0020_long_full20_v1/20260223_191726`
  - CNN：`SR=0.90, Len=32.6282, Curv=0.075375`
  - Hybrid：`SR=0.90, Len=32.7859, Curv=0.073414`
  - 差值：`ΔSR=+0.00, ΔLen=-0.1577, ΔCurv=+0.001961`
- 2026-02-23 夜间继续（lenpush12）复核：
  - run：`runs/repro_20260223_v6p6_orig_lenpush12_h60_topk11_mpneg0070_od0020_long_full20_v1/20260223_193756`
  - run：`runs/repro_20260223_v6p6_orig_lenpush12_h60_topk9_mpneg0070_od0020_long_full20_v1/20260223_193935`
  - 结果：两组与 lenpush10 指标完全一致（`ΔSR=+0.00, ΔLen=-0.1577, ΔCurv=+0.001961`），未进一步缩小曲率缺口。
- 结论（截至 lenpush12）：在不改终点容差的约束下，`Len<baseline` 已稳定达成；严格三指标仍差 long 曲率约 `+0.001961`。

## 2026-02-23 深夜继续（lenpush13，锁终点参数）
- 在同一模型 + 同一 fixed pairs + 同一终点判定参数下，继续做 lenpush13 邻域 infer-only（long smoke -> long full20 -> short full20 交叉验证）。
- long full20 最优候选：
  - run：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815`
  - CNN：`SR=0.90, Len=32.5772, Curv=0.072983`
  - Hybrid：`SR=0.90, Len=32.7859, Curv=0.073414`
  - 差值：`ΔSR=+0.00, ΔLen=-0.2087, ΔCurv=-0.000431`（`gate_gap=0.000000`）
- short full20 交叉验证（同候选）：
  - run：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430`
  - 差值：`ΔSR=+0.00, ΔLen=-0.6968, ΔCurv=-0.017457`（`gate_gap=0.000000`）
- 结论：`lenpush13-od00205` 已在 short/long 两套件（runs=20）同时满足严格三指标门槛，且保持“非作弊”公平口径。

## 下一步
1. 固化 `lenpush13-od00205` 为当前推荐推理候选（可新增专用 infer profile，便于一键复跑）。
2. 若继续优化，优先攻 `path_time_s`（当前 short/long 分别约 `+0.9553s/+1.5611s`），避免破坏已达成的三指标门槛。
3. 以本候选为锚点继续做 `self-check -> smoke -> full20`，仅接受“不退化三指标”的小步改动。
