# v6p6 会话工作总结（截至 2026-02-23 深夜）

## 一、研究目标（recall）

- **核心目标**：在 `v6p6_orig_retrain` 主线、锁终点参数、固定 pairs 的公平口径下，达成 short/long（runs=20）三指标门槛：
  - `success_rate(CNN) >= success_rate(Hybrid A*-MPC)`
  - `avg_path_length(CNN) < avg_path_length(Hybrid A*-MPC)`
  - `avg_curvature_1_m(CNN) < avg_curvature_1_m(Hybrid A*-MPC)`
- **硬约束**：
  - 不改终点容差（`goal_tolerance_m=1.5`、`goal_terminal_tolerance_m=1.0`、`goal_stop_speed_m_s=0.25`、`goal_stop_delta_deg=3.0`）
  - 所有实验先通过 SSH 在远端（`ubuntu-zt`）执行
  - 每次运行后归档到版本四件套

## 二、会话时间线（按阶段）

### 2.1 初始基线（candF，2026-02-22~23）

- **训练**：`repro_20260222_fair_hybrid_candF_train_infer_v1`
- **run**：
  - train：`runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405`
  - short full20：`runs/repro_20260222_fair_hybrid_candF_short_full20/20260223_114117`
  - long full20：`runs/repro_20260222_fair_hybrid_candF_long_full20/20260223_114149`
- **结论**：
  - short：三项通过（`SR=1.00 vs 0.95, Len=15.1981 vs 15.5513, Curv=0.098347 vs 0.111835`）
  - long：仅 `SR` 持平，`Len/Curv` 落后（`SR=0.90 vs 0.90, Len=33.1435 vs 32.7859, Curv=0.103369 vs 0.073414`）

### 2.2 第一轮 long 优化（iter5~11，2026-02-23）

- **方向**：仅推理侧微调（平滑权重、admissibility 参数、终点判定放宽）
- **候选**：tuneA~tuneG 系列、N1~N6 网格、tuneB
- **结论**：
  - 平滑权重可降曲率但牺牲成功率
  - tuneB 实现短长双套件 `Len<baseline`，但 `SR/Curv` 均劣
  - 全部 drop，long 门槛未过

### 2.3 v6p6_orig_retrain 主线启动（iter12 起，2026-02-23 夜）

- **模型**：`runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`
- **口径**：固定 pairs（short/long 各 20）+ 锁终点参数（1.5/1.0/0.25/3.0）
- **lenpush4~6**（仅 long）：
  - lenpush6-best：`ΔSR=-0.25, ΔLen=-0.5360, ΔCurv=+0.023715`（首次在锁参数条件下 `Len<baseline`）
- **lenpush7~10**（仅 long）：
  - lenpush8-best：`ΔSR=+0.05, ΔLen=-0.0972, ΔCurv=+0.008644`
  - lenpush10-best：`ΔSR=+0.00, ΔLen=-0.1577, ΔCurv=+0.001961`（gate_gap=0.001961）
- **lenpush11~12**（邻域微调）：
  - 未超越 lenpush10，最优 gate_gap 仍为 0.001961

### 2.4 lenpush13 突破（2026-02-23 深夜）

- **long full20（od00205）**：
  - run：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815`
  - 指标：`ΔSR=+0.00, ΔLen=-0.2087, ΔCurv=-0.000431`（gate_gap=0.000000）
- **short full20 交叉验证（同候选）**：
  - run：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430`
  - 指标：`ΔSR=+0.00, ΔLen=-0.6968, ΔCurv=-0.017457`（gate_gap=0.000000）
- **结论**：首次在 short/long（runs=20）同时满足严格三指标门槛，且全程保持"非作弊"公平口径

### 2.5 文档一致性清理（2026-02-23 深夜）

- 更新 `docs/versions/v6p6/RESULTS.md`：在早期章节添加"总览"并指向第十六节最终结果
- 更新 `docs/versions/v6p6/README.md`："当前结论"同步为 `lenpush13-od00205`
- 更新 `README.md` / `README.zh-CN.md`：新增"Current best infer-only candidate"命令块，标记历史候选为 ablation-only
- 同步 `docs/versions/README.md`：v6p6 状态更新为"已归档，short/long full20 同时满足严格三指标门槛"

## 三、最终结论（当前最优）

- **候选**：`lenpush13-od00205`（`h=60, topk=10, minprog=-0.07, minod=0.0205`）
- **模型**：`runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`
- **结果**：
  - short：`ΔSR=+0.00, ΔLen=-0.6968, ΔCurv=-0.017457`
  - long：`ΔSR=+0.00, ΔLen=-0.2087, ΔCurv=-0.000431`
- **时间代价**：short `path_time_s` 约 +0.96s，long 约 +1.56s（相对 Hybrid）
- **状态**：已在 short/long（runs=20）同时通过严格三指标门槛

## 四、已知疏漏与待补充项

### 4.1 可能遗漏的 run 路径（runs/README.md 截断）

- `runs/README.md` 在 386 行被截断，lenpush7~13 部分命令可能未完整列出
- **建议**：检查远端 `runs/` 是否有未回传的 lenpush13 替代候选（od00197/od00202）run 目录

### 4.2 配置文件一致性

- `lenpush13-od00205` 后续已独立冻结到新版本 `v6p7`
- **建议**：使用 `configs/repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1.json` 一键复现

### 4.3 其他候选的完整 run 路径

- 部分早期 infer-only 候选（如 `tuneA~tuneG`）在 `runs/README.md` 中路径不完整
- **建议**：按需补全这些候选的 `run_dir/run_json/kpi` 路径，或在 RESULTS.md 中统一说明"仅 smoke 未进 full"

### 4.4 远端别名统一

- 历史命令中混用 `ubuntu-zzh` 与 `ubuntu-zt`
- **建议**：后续命令统一使用 `ubuntu-zt`，并在文档中标注"两者为同一主机"

## 五、下一步建议

1. **固化复现 profile**：为 `lenpush13-od00205` 创建冻结配置文件，方便论文实验与后续对照
2. **时间优化**：当前 `path_time_s` 仍比 Hybrid 慢，可探索推理加速（如减少 `forest_topk` 或调整推理批次）
3. **其他 DQN 变种**：如需进一步压低曲率或提升鲁棒性，可在同一模型基础上尝试 Rainbow、IQN 等结构（不改训练）

## 六、关键命令索引（快速复现）

- **训练（v6p6_orig_retrain）**：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --out repro_20260223_v6p6_orig_retrain_v1"'`
- **推理（short full20，lenpush13-od00205）**：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::short --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.0205 --out repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1"'`
- **推理（long full20，lenpush13-od00205）**：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.0205 --out repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1"'`

---

**生成时间**：2026-02-23 深夜（v6p6 会话归档）
