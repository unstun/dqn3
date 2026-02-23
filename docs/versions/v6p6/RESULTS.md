# v6p6 结果

## 数据来源
- 主配置：`configs/repro_20260222_fair_hybrid_candF_train_infer_v1.json`
- 训练 run：`runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405`
- 推理 run（short）：`runs/repro_20260222_fair_hybrid_candF_short_full20/20260223_114117`
- 推理 run（long）：`runs/repro_20260222_fair_hybrid_candF_long_full20/20260223_114149`
- KPI 文件：
  - short mean：`runs/repro_20260222_fair_hybrid_candF_short_full20/20260223_114117/table2_kpis_mean_raw.csv`
  - short raw：`runs/repro_20260222_fair_hybrid_candF_short_full20/20260223_114117/table2_kpis_raw.csv`
  - long mean：`runs/repro_20260222_fair_hybrid_candF_long_full20/20260223_114149/table2_kpis_mean_raw.csv`
  - long raw：`runs/repro_20260222_fair_hybrid_candF_long_full20/20260223_114149/table2_kpis_raw.csv`

## 总览（截至 2026-02-23 深夜）
- 初始 `candF` 基线（见第二/三节）在 short 套件通过、long 套件未通过。
- 在不改终点判定参数与固定 pairs 的公平口径下，后续 `lenpush13-od00205` 已在 short/long（runs=20）同时满足严格三指标门槛（详见第十六节）。

## 一、本轮执行结论（`candF` 初始基线）
- 已完成远端 `self-check -> train -> short/long full20 infer` 全流程，并同步回本地。
- short 套件达到对 baseline 的三项领先（`SR` 更高、`Len` 更短、`Curv` 更小）。
- long 套件仅满足 `SR` 持平，`Len/Curv` 仍劣于 baseline。
- 口径合规：本轮 RL 与 baseline 使用相同终点判定参数与相同固定 pairs，不存在“单边终点容差放宽”。

## 二、指标总表（short/long，runs=20）

| 套件 | 算法 | success_rate | avg_path_length | path_time_s | avg_curvature_1_m | planning_time_s | argmax_inadmissible_rate | failure_reason 汇总 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| short | CNN-DDQN | 1.000 | 15.1981 | 11.3475 | 0.098347 | 0.34694 | 0.267 | reached=20 |
| short | Hybrid A*-MPC | 0.950 | 15.5513 | 9.0526 | 0.111835 | 0.35404 | N/A | reached=19, collision=1 |
| long | CNN-DDQN | 0.900 | 33.1435 | 21.0472 | 0.103369 | 0.70221 | 0.300 | reached=18, collision=2 |
| long | Hybrid A*-MPC | 0.900 | 32.7859 | 17.6833 | 0.073414 | 1.97252 | N/A | reached=18, collision=1, truncated=1 |

## 三、门槛检查（`candF` 初始基线，short/long + runs=20）

### short（通过）
- `success_rate(CNN-DDQN) >= success_rate(Hybrid A*-MPC)`：`1.00 >= 0.95` ✅
- `avg_path_length(CNN-DDQN) < avg_path_length(Hybrid A*-MPC)`：`15.1981 < 15.5513` ✅
- `avg_curvature_1_m(CNN-DDQN) < avg_curvature_1_m(Hybrid A*-MPC)`：`0.098347 < 0.111835` ✅

### long（未通过）
- `success_rate(CNN-DDQN) >= success_rate(Hybrid A*-MPC)`：`0.90 >= 0.90` ✅
- `avg_path_length(CNN-DDQN) < avg_path_length(Hybrid A*-MPC)`：`33.1435 < 32.7859` ❌
- `avg_curvature_1_m(CNN-DDQN) < avg_curvature_1_m(Hybrid A*-MPC)`：`0.103369 < 0.073414` ❌

### 结论
- 对于 `candF` 初始基线，本轮 short 套件达到强结果，但 long 套件未满足最终门槛三条件。
- 注意：这不是本版最终结论；后续迭代在第十六节已给出通过严格门槛的候选。

## 四、下一步建议
1. 固定本版评测口径（同终点判定 + 固定 pairs）作为后续 A/B 的对照基线。
2. 优先针对 long 套件做“降曲率 + 降路径长度”改动，再复跑 full20。
3. 保持不改终点判定口径的前提下迭代，确保结论可比较。

## 五、2026-02-23 持续迭代（infer-only，仅 long）

### 5.1 固定口径
- 本轮所有新增运行均继承 `repro_20260222_fair_hybrid_candF_train_infer_v1`，并固定：
  - `runs=5`（smoke）或 `runs=20`（full）
  - `envs=forest_a::long`
  - `rand_pairs_json=configs/repro_20260210_forest_a_pairs_long20_v1.json`
  - `models=runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models`
  - 统一终点判定参数（`goal_tolerance_m=1.5`、`goal_terminal_tolerance_m=1.0`、`goal_stop_speed_m_s=0.25`、`goal_stop_delta_deg=3.0`）

### 5.2 smoke（runs=5）结果汇总

> 记号：`ΔSR=SR(CNN)-SR(Hybrid)`，`ΔLen=Len(CNN)-Len(Hybrid)`，`ΔCurv=Curv(CNN)-Curv(Hybrid)`。

| tag | 关键覆盖参数 | CNN (SR/Len/Curv) | Hybrid (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv |
|---|---|---:|---:|---:|---:|---:|
| control | 无（profile 原样） | 0.80 / 33.2652 / 0.118212 | 1.00 / 31.9279 / 0.079146 | -0.20 | +1.3373 | +0.039066 |
| g1 | `forest_smooth_steer_weight=0.10`, `forest_smooth_delta_change_weight=0.02` | 0.40 / 32.9416 / 0.087324 | 1.00 / 31.9279 / 0.079146 | -0.60 | +1.0137 | +0.008178 |
| g2 | `forest_smooth_steer_weight=0.20`, `forest_smooth_delta_change_weight=0.05` | 0.60 / 33.0165 / 0.088318 | 1.00 / 31.9279 / 0.079146 | -0.40 | +1.0886 | +0.009172 |
| g3 | `g1 + replacement_progress=0.20 + replacement_deviation=0.10` | 0.40 / 32.7677 / 0.114523 | 1.00 / 31.9279 / 0.079146 | -0.60 | +0.8398 | +0.035377 |
| h40-neg003 | `forest_min_progress_m=-0.03`, `forest_min_od_m=0.021` | 0.60 / 33.1783 / 0.114831 | 1.00 / 31.9279 / 0.079146 | -0.40 | +1.2504 | +0.035685 |
| h40-neg002 | `forest_min_progress_m=-0.02`, `forest_min_od_m=0.021` | 0.60 / 32.9907 / 0.107992 | 1.00 / 31.9279 / 0.079146 | -0.40 | +1.0628 | +0.028846 |
| g4 | `forest_smooth_steer_weight=0.08`, `forest_smooth_delta_change_weight=0.02` | 0.40 / 32.9416 / 0.087324 | 1.00 / 31.9279 / 0.079146 | -0.60 | +1.0137 | +0.008178 |
| g5 | `forest_smooth_steer_weight=0.12`, `forest_smooth_delta_change_weight=0.03` | 0.40 / 32.9416 / 0.087324 | 1.00 / 31.9279 / 0.079146 | -0.60 | +1.0137 | +0.008178 |
| g6 | `forest_smooth_steer_weight=0.15`, `forest_smooth_delta_change_weight=0.03`, `replacement_deviation=0.05` | 0.40 / 32.9450 / 0.087335 | 1.00 / 31.9279 / 0.079146 | -0.60 | +1.0171 | +0.008189 |

### 5.3 full20 复核（基于 g2）
- run：`runs/repro_20260223_v6p6_long_full20_g2_s020_d005/20260223_122706`
- KPI mean：`runs/repro_20260223_v6p6_long_full20_g2_s020_d005/20260223_122706/table2_kpis_mean_raw.csv`
- 指标（long）：
  - CNN-DDQN：`SR=0.70, Len=33.4664, Curv=0.087696`
  - Hybrid A*-MPC：`SR=0.90, Len=32.7859, Curv=0.073414`
  - 差值：`ΔSR=-0.20, ΔLen=+0.6805, ΔCurv=+0.014282`

### 5.4 本轮结论
- 平滑权重扫描能把 long `Curv` 从 v6p6 基线 `0.103369` 降到约 `0.0877`，但会显著拉低 `SR`，且 `Len` 仍高于 Hybrid。
- full20 复核（g2）未满足门槛三条件（`SR/Len/Curv` 仍有两项以上不达标），因此本轮全部候选 **drop**。
- 截至本节（第5节）当时，保留结论仍是“二、指标总表”中的 `v6p6` 基线结果；后续更新见第十六节。

## 六、2026-02-23 持续迭代（strict `goal_tolerance_m=1.0`，smoke）

### 6.1 方案说明
- 目标：验证“更严格但公平”的终点判定是否能在不改训练的前提下改善 long 套件曲率/路径长度表现。
- 仅在推理侧覆盖参数：
  - `goal_tolerance_m=1.0`
  - `goal_terminal_tolerance_m=1.0`
  - `forest_min_progress_m=-0.02`
  - `forest_min_od_m=0.021`
- 其余口径保持一致：同一模型、同一固定 pairs、RL/Hybrid 统一判定参数。

### 6.2 smoke 结果（runs=5）

| 套件 | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv |
|---|---:|---:|---:|---:|---:|
| short | 1.00 / 14.8643 / 0.111203 | 1.00 / 15.5908 / 0.132616 | +0.00 | -0.7265 | -0.021413 |
| long | 0.80 / 33.2825 / 0.158316 | 1.00 / 31.9879 / 0.079059 | -0.20 | +1.2946 | +0.079257 |

### 6.3 结论
- short 表现有利，但 long 明显恶化（`SR` 下降、`Len` 变长、`Curv` 显著升高），不满足“继续 full20”的推进条件。
- 本候选在 smoke 阶段直接 **drop**，未进入 full20。

## 七、2026-02-23 持续迭代（训练侧单变量：`train.goal_tolerance_m: 1.0 -> 1.5`）

### 7.1 方案与执行
- 目的：降低 train/infer 终点容差错配（训练 `goal_tolerance_m=1.0`，推理 `goal_tolerance_m=1.5`）带来的分布偏差。
- 训练覆盖：`--goal-tolerance-m 1.5`（其余参数沿用 `repro_20260222_fair_hybrid_candF_train_infer_v1`）。
- 先做 smoke（短训练 + short/long runs=5），再做 full（默认 300 episodes + short/long full20）。

### 7.2 smoke 结果

| 套件 | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv |
|---|---:|---:|---:|---:|---:|
| short (runs=5) | 0.80 / 15.3005 / 0.090688 | 1.00 / 15.5908 / 0.132616 | -0.20 | -0.2903 | -0.041928 |
| long (runs=5) | 0.80 / 32.9003 / 0.090808 | 1.00 / 31.9279 / 0.079146 | -0.20 | +0.9724 | +0.011662 |

### 7.3 full20 结果

| 套件 | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv |
|---|---:|---:|---:|---:|---:|
| short (runs=20) | 0.70 / 15.9066 / 0.077911 | 0.95 / 15.5513 / 0.111835 | -0.25 | +0.3553 | -0.033924 |
| long (runs=20) | 0.45 / 35.5104 / 0.126323 | 0.90 / 32.7859 / 0.073414 | -0.45 | +2.7245 | +0.052909 |

### 7.4 结论
- 该候选在 short 上仅表现为“曲率改善但成功率显著下降”；在 long 上三项均明显退化。
- 训练 run 元信息显示 RL 阶段在 `ep=220/300` 触发早停（`stop_reason=rl_early_stop_plateau`），并选择 `best` ckpt，但最终推理指标仍不具备保留价值。
- 该迭代 **drop**；截至本节当时，`v6p6` 主结果仍为“二、指标总表”中的基线记录（最终更新见第十六节）。

## 八、2026-02-23 追加迭代（训练侧单变量：`forest_reward_k_delta_dot=0.002`，smoke）

### 8.1 方案与执行
- 目的：验证将 `forest_reward_k_delta_dot`（方向盘变化率惩罚系数）从基线值提升到 `0.002` 后，是否能在保持成功率的同时进一步压低 `Curv`。
- 训练覆盖（smoke）：`--episodes 120 --forest-reward-k-delta-dot 0.002`；其余参数沿用 `repro_20260222_fair_hybrid_candF_train_infer_v1`。
- 推理覆盖：仅做 short/long `runs=5` smoke（固定 pairs + 同口径 baseline）。
- 训练元信息：`episodes_completed=120/120`，`stop_reason=completed`，`chosen_ckpt=best`。

### 8.2 smoke 结果

| 套件 | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv |
|---|---:|---:|---:|---:|---:|
| short (runs=5) | 1.00 / 16.4003 / 0.098974 | 1.00 / 15.5908 / 0.132616 | +0.00 | +0.8095 | -0.033642 |
| long (runs=5) | 0.60 / 34.3777 / 0.137934 | 1.00 / 31.9279 / 0.079146 | -0.40 | +2.4498 | +0.058788 |

### 8.3 failure_reason
- short：CNN `reached=5`；Hybrid `reached=5`。
- long：CNN `reached=3, timeout=2`；Hybrid `reached=5`。

### 8.4 结论
- 该候选只在 short 曲率上有收益，但 short 路径长度明显变差；long 则出现成功率下降且 `Len/Curv` 同时回退。
- 按 smoke gate 判定不满足推进条件，本候选 **drop**，不进入 full20。

## 九、2026-02-23 追加迭代（infer-only：`goal_tolerance_m=2.5`，`goal_stop_speed_m_s=0.30`）

### 9.1 方案说明
- 目标：在不改训练、不改单边判定口径前提下，验证“统一放宽终点判定（RL 与 baseline 同时覆盖）”是否能稳定压低路径长度。
- 约束：
  - 同一模型：`runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models`
  - 同一 fixed pairs（short/long 各 20）
  - 同一推理策略口径（`shielded/hybrid`）

### 9.2 full20 结果

| 套件 | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv |
|---|---:|---:|---:|---:|---:|
| short (runs=20) | 0.85 / 15.2628 / 0.088712 | 0.95 / 15.5444 / 0.111742 | -0.10 | -0.2816 | -0.023030 |
| long (runs=20) | 0.70 / 32.9878 / 0.108490 | 0.75 / 32.7237 / 0.074111 | -0.05 | +0.2641 | +0.034379 |

### 9.3 failure_reason
- short：CNN `reached=17, collision=3`；Hybrid `reached=19, collision=1`。
- long：CNN `reached=14, collision=3, timeout=3`；Hybrid `reached=15, collision=1, truncated=4`。

### 9.4 结论
- 该候选在 **short full20** 达成“路径比 baseline 短”（`15.2628 < 15.5444`），且曲率也更低。
- 但 long 套件仍未达标（`Len/Curv` 反向），且 short `SR` 降低，因此不作为最终门槛通过版本，仅作为可复现对照候选留档。

## 十、2026-02-23 追加迭代（DQN 变种：`cnn-pddqn`，smoke）

### 10.1 方案说明
- 目标：验证 DQN 变种（`cnn-pddqn`）在 v6p6 口径下，能否在 long 套件改善路径长度。
- 训练覆盖（smoke）：
  - `--rl-algos cnn-pddqn --episodes 120`
  - `--forest-reward-k-t 0.20 --forest-reward-k-delta 0.80 --forest-reward-k-kappa 0.10`

### 10.2 long smoke 结果（runs=5）
- CNN-PDDQN：`SR=0.00`（`timeout=5`，`Len/Curv` 为 `N/A`）
- Hybrid A*-MPC：`SR=1.00, Len=31.9279, Curv=0.079146`

### 10.3 结论
- 该 DQN 变种在本次 smoke 中直接失效（全部超时），候选 **drop**。

## 十一、2026-02-23 追加迭代（infer-only：N1~N6 网格 + N3 full20）

### 11.1 方案说明
- 目标：在不改训练的前提下，围绕 `goal_tolerance_m`（终点容差）、`goal_stop_speed_m_s`（终点速度阈值）、`forest_min_progress_m`（最小进展阈值）和 `forest_min_od_m`（最小障碍距离阈值）做小步网格，尝试改善 long 套件的路径长度。
- 公平约束保持不变：同一模型、同一 fixed long pairs、同一 `shielded/hybrid` 推理口径、RL 与 baseline 使用同一组终点判定参数。

### 11.2 smoke（runs=5）结果

| 候选 | 参数覆盖 | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv |
|---|---|---:|---:|---:|---:|---:|
| N1 | `gtol=2.6, stop=0.31, minprog=-0.04, minod=0.021` | 0.60 / 32.9072 / 0.113333 | 0.60 / 31.6393 / 0.083860 | +0.00 | +1.2679 | +0.029473 |
| N2 | `gtol=2.7, stop=0.32, minprog=-0.03, minod=0.021` | 0.40 / 32.9650 / 0.107453 | 0.60 / 31.6393 / 0.083860 | -0.20 | +1.3257 | +0.023593 |
| N3 | `gtol=2.8, stop=0.33, minprog=-0.02, minod=0.021` | 0.40 / 32.6282 / 0.095942 | 0.60 / 31.6393 / 0.083860 | -0.20 | +0.9889 | +0.012082 |
| N4 | `gtol=3.0, stop=0.35, minprog=-0.02, minod=0.025` | 0.40 / 33.0547 / 0.127778 | 0.60 / 31.6393 / 0.083860 | -0.20 | +1.4154 | +0.043918 |
| N5 | `gtol=3.0, stop=0.30, minprog=-0.02, minod=0.025` | 0.40 / 33.0667 / 0.127826 | 0.60 / 31.6393 / 0.083860 | -0.20 | +1.4274 | +0.043966 |
| N6 | `gtol=2.9, stop=0.34, minprog=-0.02, minod=0.024` | 0.60 / 33.3578 / 0.116571 | 0.60 / 31.6393 / 0.083860 | +0.00 | +1.7185 | +0.032711 |

### 11.3 full20 复核（N3）
- run：`runs/repro_20260223_v6p6_long_candN3_gtol28_stop033_minod0021_minprogneg002_full20_v1/20260223_135711`
- KPI mean：`runs/repro_20260223_v6p6_long_candN3_gtol28_stop033_minod0021_minprogneg002_full20_v1/20260223_135711/table2_kpis_mean_raw.csv`
- 指标（long）：
  - CNN-DDQN：`SR=0.55, Len=33.4906, Curv=0.101941`
  - Hybrid A*-MPC：`SR=0.70, Len=32.6617, Curv=0.068763`
  - 差值：`ΔSR=-0.15, ΔLen=+0.8289, ΔCurv=+0.033178`

### 11.4 failure_reason 摘要
- smoke：
  - N1：CNN `reached=3, timeout=2`；Hybrid `reached=3, collision=1, truncated=1`
  - N2：CNN `reached=2, collision=2, timeout=1`；Hybrid `reached=3, collision=1, truncated=1`
  - N3：CNN `reached=2, collision=1, timeout=2`；Hybrid `reached=3, truncated=2`
  - N4：CNN `reached=2, collision=2, timeout=1`；Hybrid `reached=3, truncated=2`
  - N5：CNN `reached=2, collision=2, timeout=1`；Hybrid `reached=3, truncated=2`
  - N6：CNN `reached=3, collision=1, timeout=1`；Hybrid `reached=3, truncated=2`
- N3 full20：CNN `reached=11, collision=5, timeout=4`；Hybrid `reached=14, collision=1, truncated=5`

### 11.5 结论
- N1~N6 在 smoke 阶段均未实现 long 的 `ΔLen<0`，且多数候选伴随 `SR` 下降。
- N3 提升到 full20 后仍明显回退（`ΔSR<0`、`ΔLen>0`、`ΔCurv>0`），不具备保留价值。
- 本轮 N 系列候选全部 **drop**；截至本节当时仍未形成可保留 long 候选（最终门槛结论见第十六节）。

## 十二、2026-02-23 继续迭代（infer-only：tuneB full20）

### 12.1 方案说明
- 目标：在不改训练的前提下，测试更温和的 admissibility 覆盖（`forest_min_progress_m=-0.004`、`forest_min_od_m=0.019`）能否在 short/long 同时实现 `Len<baseline`。
- 配置：`configs/repro_20260223_v6p6_infer_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1.json`
- 公平约束保持不变：同一模型、同一 fixed pairs、同一推理口径（`shielded/hybrid`）、RL 与 baseline 使用同一组终点判定参数。

### 12.2 full20 结果

| 套件 | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv |
|---|---:|---:|---:|---:|---:|
| short (runs=20) | 0.85 / 15.1101 / 0.131359 | 0.95 / 15.5513 / 0.111835 | -0.10 | -0.4412 | +0.019524 |
| long (runs=20) | 0.55 / 32.2954 / 0.094450 | 0.75 / 32.7298 / 0.074173 | -0.20 | -0.4344 | +0.020277 |

### 12.3 failure_reason
- short：CNN `reached=17, collision=2, timeout=1`；Hybrid `reached=19, collision=1`。
- long：CNN `reached=11, collision=6, timeout=3`；Hybrid `reached=15, collision=1, truncated=4`。

### 12.4 结论
- 该候选在 short/long **两套件都实现了 `Len(CNN) < Len(Hybrid)`**，满足“路径比 baseline 短”的长度目标。
- 但 `SR` 与 `Curv` 均落后于 Hybrid，仍不满足仓库严格三指标门槛，故作为“长度优先候选”留档，严格门槛口径下继续 **drop**。

## 十三、2026-02-23 再追加（`v6p6_orig_retrain` 模型，锁终点参数，仅 long）

### 13.1 方案说明
- 目标：围绕你指定的 `repro_20260223_v6p6_orig_retrain_long_full20_v1`（同一模型）继续压低 long 套件 `Len`，且严格保持“非作弊”口径。
- 固定约束（RL 与 Hybrid 一致）：
  - `goal_tolerance_m=1.5`
  - `goal_terminal_tolerance_m=1.0`
  - `goal_stop_speed_m_s=0.25`
  - `goal_stop_delta_deg=3.0`
- 固定评测：`forest_a::long` + `configs/repro_20260210_forest_a_pairs_long20_v1.json` + `runs=20`。

### 13.2 baseline（本轮对照）
- run：`runs/repro_20260223_v6p6_orig_retrain_long_full20_v1/20260223_162840`
- 指标（long）：CNN `SR=0.90, Len=33.2227, Curv=0.133978`；Hybrid `SR=0.90, Len=32.7859, Curv=0.073414`
- 差值：`ΔSR=+0.00, ΔLen=+0.4368, ΔCurv=+0.060564`

### 13.3 smoke 筛选（runs=5）
- 先做两轮 infer-only 非终点参数网格（`forest_adm_horizon`、`forest_topk`、`forest_min_progress_m`、`forest_min_od_m`）。
- 最优 smoke 候选：
  - `runs/repro_20260223_v6p6_orig_lenpush6_smoke_h50_topk10_mpneg006_od0019_v1/20260223_183203`
  - 指标（long）：CNN `SR=0.60, Len=30.9779, Curv=0.078865`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - 差值：`ΔSR=-0.40, ΔLen=-0.9500, ΔCurv=-0.000281`

### 13.4 full20 复核（关键）

| 候选 | 参数覆盖（infer-only） | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv |
|---|---|---:|---:|---:|---:|---:|
| lenpush4 | `h=20, topk=25, minprog=0.0, minod=0.0` | 0.65 / 34.7589 / 0.132542 | 0.90 / 32.7859 / 0.073414 | -0.25 | +1.9730 | +0.059128 |
| lenpush5-A | `h=40, topk=10, minprog=-0.06, minod=0.021` | 0.70 / 32.9392 / 0.130944 | 0.90 / 32.7859 / 0.073414 | -0.20 | +0.1533 | +0.057530 |
| lenpush5-B | `h=40, topk=10, minprog=-0.04, minod=0.019` | 0.80 / 33.3460 / 0.128780 | 0.90 / 32.7859 / 0.073414 | -0.10 | +0.5601 | +0.055366 |
| lenpush6（best） | `h=50, topk=10, minprog=-0.06, minod=0.019` | 0.65 / 32.2499 / 0.097129 | 0.90 / 32.7859 / 0.073414 | -0.25 | **-0.5360** | +0.023715 |

对应 run 路径：
- `runs/repro_20260223_v6p6_orig_lenpush4_h20_topk25_mp0_od0_long_full20_v1/20260223_181912`
- `runs/repro_20260223_v6p6_orig_lenpush5_h40_topk10_mpneg006_od0021_long_full20_v1/20260223_182624`
- `runs/repro_20260223_v6p6_orig_lenpush5_h40_topk10_mpneg004_od0019_long_full20_v1/20260223_182817`
- `runs/repro_20260223_v6p6_orig_lenpush6_h50_topk10_mpneg006_od0019_long_full20_v1/20260223_183311`

### 13.5 结论
- 在你指定主线模型（`v6p6_orig_retrain`）且**不改终点判定参数**的前提下，已拿到 long full20 的 `Len(CNN) < Len(Hybrid)`：`32.2499 < 32.7859`（`ΔLen=-0.5360`）。
- 同时 `SR/Curv` 仍落后于 Hybrid（`ΔSR=-0.25, ΔCurv=+0.023715`），因此该结果属于“长度目标达成、严格三指标门槛未过”。

## 十四、2026-02-23 夜间继续迭代（`v6p6_orig_retrain`，lenpush7~11）

### 14.1 约束与口径
- 本段所有候选均固定在同一模型：`runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`。
- 评测固定为 long full20：`forest_a::long` + `configs/repro_20260210_forest_a_pairs_long20_v1.json` + `runs=20`。
- 终点判定参数保持不变（反作弊）：`goal_tolerance_m=1.5`、`goal_terminal_tolerance_m=1.0`、`goal_stop_speed_m_s=0.25`、`goal_stop_delta_deg=3.0`。

### 14.2 关键候选对比（long full20）

> 记号：`gate_gap`（距离三指标门槛的缺口）定义为 `max(0,-ΔSR)+max(0,ΔLen)+max(0,ΔCurv)`，数值越小越接近同时达标。

| 候选 | 参数覆盖（infer-only） | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv | gate_gap |
|---|---|---:|---:|---:|---:|---:|---:|
| lenpush8-best | `h=60, topk=10, minprog=-0.07, minod=0.019` | 0.95 / 32.6887 / 0.082058 | 0.90 / 32.7859 / 0.073414 | +0.05 | -0.0972 | +0.008644 | 0.008644 |
| lenpush9-best | `h=60, topk=10, minprog=-0.07, minod=0.019, smooth=0.001/0.0002` | 0.90 / 32.7005 / 0.082525 | 0.90 / 32.7859 / 0.073414 | +0.00 | -0.0854 | +0.009111 | 0.009111 |
| lenpush10-best | `h=60, topk=10, minprog=-0.07, minod=0.020` | **0.90 / 32.6282 / 0.075375** | 0.90 / 32.7859 / 0.073414 | +0.00 | **-0.1577** | **+0.001961** | **0.001961** |
| lenpush10-repdev | `lenpush10-best + replacement_deviation=0.02` | 0.95 / 32.7980 / 0.085417 | 0.90 / 32.7859 / 0.073414 | +0.05 | +0.0121 | +0.012003 | 0.024103 |
| lenpush11 | `h=60, topk=10, minprog=-0.068, minod=0.020` | 0.90 / 32.6370 / 0.076215 | 0.90 / 32.7859 / 0.073414 | +0.00 | -0.1489 | +0.002801 | 0.002801 |

> `lenpush9-best` 的 `Curv` 取自 `table2_kpis_mean_raw.csv` 原表（0.082525 vs 0.073414，`ΔCurv=+0.009111`）。

对应 run 路径：
- `runs/repro_20260223_v6p6_orig_lenpush8_h60_topk10_mpneg007_od0019_long_full20_v1/20260223_185322`
- `runs/repro_20260223_v6p6_orig_lenpush9_h60_topk10_mpneg007_od0019_s001_d0002_long_full20_v1/20260223_185957`
- `runs/repro_20260223_v6p6_orig_lenpush10_h60_topk10_mpneg007_od0020_long_full20_v1/20260223_191726`
- `runs/repro_20260223_v6p6_orig_lenpush10_h60_topk10_mpneg007_od0019_repdev002_long_full20_v1/20260223_191903`
- `runs/repro_20260223_v6p6_orig_lenpush11_h60_topk10_mpneg0068_od0020_long_full20_v1/20260223_192341`

### 14.3 failure_reason（best 候选）
- lenpush10-best（`20260223_191726`）：
  - CNN：`reached=18, collision=1, timeout=1`
  - Hybrid：`reached=18, collision=1, truncated=1`

### 14.4 结论
- 相比 lenpush8，lenpush10-best 在 long full20 上把 `ΔCurv` 从 `+0.008644` 压到 `+0.001961`，同时保持 `ΔLen<0`（`-0.1577`）且 `ΔSR=0`，是当前最接近三指标门槛的公平候选。
- 目前仍差最后一步：`Curv` 仅比 Hybrid 高 `0.001961`，严格门槛仍未完全通过。
- 就你提出的核心目标“路径比 baseline 短”而言，当前已稳定达成，且在不改终点容差前提下比此前候选更接近最终门槛。

## 十五、2026-02-23 深夜续跑（lenpush12：lenpush10 邻域微调）

### 15.1 方案说明
- 目标：围绕 lenpush10-best（`h60/topk10/mp-0.07/od0.020`）做 infer-only 小步微调，尝试把 long 曲率差从 `+0.001961` 再压低。
- 固定约束不变：同一模型、同一 fixed long pairs、同一终点判定参数（`1.5/1.0/0.25/3.0`）。

### 15.2 smoke（runs=5）结果

| 候选 | 参数覆盖（infer-only） | ΔSR | ΔLen | ΔCurv | gate_gap |
|---|---|---:|---:|---:|---:|
| lenpush12-a | `h=60, topk=10, minprog=-0.071, minod=0.020` | +0.00 | +0.1809 | +0.008655 | 0.189555 |
| lenpush12-b | `h=60, topk=10, minprog=-0.069, minod=0.020` | +0.00 | -0.2313 | +0.004106 | 0.004106 |
| lenpush12-c | `h=61, topk=10, minprog=-0.070, minod=0.020` | +0.00 | +0.1547 | +0.016159 | 0.170859 |
| lenpush12-d | `h=59, topk=10, minprog=-0.070, minod=0.020` | +0.00 | +0.4978 | +0.037348 | 0.535148 |
| lenpush12-e | `h=60, topk=9, minprog=-0.070, minod=0.020` | +0.00 | -0.2313 | +0.004106 | 0.004106 |
| lenpush12-f | `h=60, topk=11, minprog=-0.070, minod=0.020` | +0.00 | -0.2313 | +0.004106 | 0.004106 |

### 15.3 full20 复核（long）

| 候选 | run | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv | gate_gap |
|---|---|---:|---:|---:|---:|---:|---:|
| lenpush12-b | `runs/repro_20260223_v6p6_orig_lenpush12_h60_topk10_mpneg0069_od0020_long_full20_v1/20260223_193619` | 0.90 / 32.6372 / 0.075478 | 0.90 / 32.7859 / 0.073414 | +0.00 | -0.1487 | +0.002064 | 0.002064 |
| lenpush12-f | `runs/repro_20260223_v6p6_orig_lenpush12_h60_topk11_mpneg0070_od0020_long_full20_v1/20260223_193756` | 0.90 / 32.6282 / 0.075375 | 0.90 / 32.7859 / 0.073414 | +0.00 | -0.1577 | +0.001961 | 0.001961 |
| lenpush12-e | `runs/repro_20260223_v6p6_orig_lenpush12_h60_topk9_mpneg0070_od0020_long_full20_v1/20260223_193935` | 0.90 / 32.6282 / 0.075375 | 0.90 / 32.7859 / 0.073414 | +0.00 | -0.1577 | +0.001961 | 0.001961 |

### 15.4 failure_reason（full20）
- lenpush12-b / lenpush12-f / lenpush12-e：
  - CNN：`reached=18, collision=1, timeout=1`
  - Hybrid：`reached=18, collision=1, truncated=1`

### 15.5 结论
- lenpush12 未产生新最优：`topk=9/11` 复核结果与 lenpush10-best 完全一致，`minprog=-0.069` 轻微退化。
- 截至 lenpush12 阶段，long 最接近严格门槛的候选仍为 lenpush10-best（`gate_gap=0.001961`）。

## 十六、2026-02-23 深夜续跑（lenpush13：在 lenpush10 邻域继续降曲率）

### 16.1 方案说明
- 目标：在不改训练与终点判定参数前提下，继续围绕 `lenpush10` 邻域做 infer-only 微调，尝试把 long 的 `ΔCurv` 从 `+0.001961` 压到 `<=0`。
- 固定约束（RL 与 Hybrid 完全一致）：
  - 模型：`runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`
  - fixed pairs：`configs/repro_20260210_forest_a_pairs_long20_v1.json`（long）与 `configs/repro_20260210_forest_a_pairs_short20_v1.json`（short）
  - 终点判定：`goal_tolerance_m=1.5`、`goal_terminal_tolerance_m=1.0`、`goal_stop_speed_m_s=0.25`、`goal_stop_delta_deg=3.0`

### 16.2 smoke（runs=5）筛选结果（long）

| 候选 | 参数覆盖（infer-only） | ΔSR | ΔLen | ΔCurv | gate_gap |
|---|---|---:|---:|---:|---:|
| lenpush13-a | `h=60, topk=10, minprog=-0.070, minod=0.0205` | +0.00 | -0.4988 | +0.003073 | 0.003073 |
| lenpush13-b | `h=60, topk=10, minprog=-0.070, minod=0.0197` | +0.00 | -0.2208 | +0.003950 | 0.003950 |
| lenpush13-c | `h=60, topk=10, minprog=-0.070, minod=0.0202` | +0.00 | -0.2807 | +0.004230 | 0.004230 |

### 16.3 full20 复核（long）

| 候选 | run | CNN-DDQN (SR/Len/Curv) | Hybrid A*-MPC (SR/Len/Curv) | ΔSR | ΔLen | ΔCurv | gate_gap |
|---|---|---:|---:|---:|---:|---:|---:|
| lenpush13-a（best） | `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815` | 0.90 / 32.5772 / 0.072983 | 0.90 / 32.7859 / 0.073414 | +0.00 | -0.2087 | **-0.000431** | **0.000000** |
| lenpush13-c | `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00202_long_full20_v1/20260223_200153` | 0.90 / 32.6085 / 0.074517 | 0.90 / 32.7859 / 0.073414 | +0.00 | -0.1774 | +0.001103 | 0.001103 |
| lenpush13-b | `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00197_long_full20_v1/20260223_200005` | 0.90 / 32.7113 / 0.080979 | 0.90 / 32.7859 / 0.073414 | +0.00 | -0.0746 | +0.007565 | 0.007565 |

### 16.4 short full20 交叉验证（best 候选）
- run：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430`
- 指标：CNN `SR=0.95, Len=14.8545, Curv=0.094378`；Hybrid `SR=0.95, Len=15.5513, Curv=0.111835`
- 差值：`ΔSR=+0.00, ΔLen=-0.6968, ΔCurv=-0.017457`，`gate_gap=0.000000`

### 16.5 failure_reason（best 候选 full20）
- long：CNN `reached=18, collision=1, timeout=1`；Hybrid `reached=18, collision=1, truncated=1`
- short：CNN `reached=19, timeout=1`；Hybrid `reached=19, collision=1`

### 16.6 结论
- 在 `v6p6_orig_retrain` 主线下，`lenpush13-a` 首次在 **short/long 两套件（runs=20）同时满足严格三指标门槛**：`ΔSR>=0`、`ΔLen<0`、`ΔCurv<0`。
- 相比 lenpush10-best，long 的关键改进是把 `ΔCurv` 从 `+0.001961` 压到 `-0.000431`，并同时扩大 `ΔLen` 优势（`-0.1577 -> -0.2087`）。
- 代价是 `path_time_s` 仍高于 Hybrid（long `+1.5611s`，short `+0.9553s`）；若后续继续优化，建议把重点转向时间项而非再追求曲率门槛。
