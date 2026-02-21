# v6p3 - 变更

## 版本意图
- 将研究主线收敛到 `cnn-ddqn` 与 `Hybrid A*-MPC` 的对比，暂停连续算法分支。

## 相对 v6p2p5 的配置变更（old -> new）
- `configs/v6p2p5.json` -> `configs/v6p3.json`
- `train.rl_algos`: `["cnn-ddqn", "ddpg", "sac"]` -> `["cnn-ddqn"]`
- `infer.rl_algos`: `["cnn-ddqn", "ddpg", "sac"]` -> `["cnn-ddqn"]`
- `infer.baselines`: 保持 `["hybrid_astar_mpc"]`
- `train.out`: `v6p2p5` -> `v6p3`
- `infer.models/out`: `v6p2p5` -> `v6p3`
- 连续分支专用参数：`cont_*`（连续算法专用超参）从 `v6p3` 主配置中移除。

## 新增复现配置
- `configs/repro_20260219_v6p3_cnn_ddqn_vs_hybrid_astar_mpc.json`
  - 固化 `self-check/train/infer` 命令
  - 固化关键对比口径（RL 仅 `cnn-ddqn`，baseline 仅 `Hybrid A*-MPC`）

## 文档与索引同步
- 新增版本四件套：
  - `docs/versions/v6p3/README.md`
  - `docs/versions/v6p3/CHANGES.md`
  - `docs/versions/v6p3/RESULTS.md`
  - `docs/versions/v6p3/runs/README.md`
- 同步入口与索引：
  - `README.md`
  - `README.zh-CN.md`
  - `docs/versions/README.md`

## 2026-02-20（SSH-first）硬核时序增量
- 复现配置（同文件迭代）：`configs/repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1.json`
- 单变量改动（迭代 1）：
  - `train.forest_reward_k_jerk_delta_dot`: `0.08 -> 0.04`
- 远端执行口径：全部 train/infer 均在 `ubuntu-zzh` 上通过 SSH 执行，完成后 `rsync` 回本地。
- 新增 run（已同步本地）：
  - `runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810`
  - `runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744`

## 2026-02-20（SSH-first）单模块 runs=5 续跑

### 新增/使用的复现入口
- 新增 profile（iter2）：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_dueling_v1.json`
- 新增 profile（iter3）：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1.json`
- 新增 profile（iter5）：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_lstm_v1.json`
- iter4 使用 profile 继承 + argv 覆盖（未新建 profile）：
  - `--profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1`
  - `--forest-reward-k-t 0.20 --out hardcore_smoke_v6p3_temporal_auxadm_kt020_v1`

### 单变量改动（old -> new）
- iter2：`train.dueling`：`false -> true`
- iter3：`train.aux_admissibility_lambda`：`0.0 -> 0.1`
- iter4：`train.forest_reward_k_t`：`0.14 -> 0.20`（argv 覆盖）
- iter5：`train.cnn_control_lstm`：`false -> true`

### 新增 run（均已从 `ubuntu-zzh` 同步到本地）
- iter2：
  - train：`runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501`
  - infer：`runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449`
- iter3：
  - train：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124`
  - infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928`
- iter4：
  - train：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246`
  - infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012`
- iter5：
  - train：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835`
  - infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643`

## 2026-02-20（SSH-first）iter14 单变量续跑

### 新增复现配置
- `configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1.json`

### 单变量改动（old -> new）
- 以 iter7（`kjerkdot002`）为锚点：`train.forest_reward_k_delta`：`1.5 -> 1.6`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter15 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_hardcore_infer_kjerkdot002_minprog0_v1.json`

### 单变量改动（old -> new）
- 以 iter7（`kjerkdot002`）为锚点：`infer.forest_min_progress_m`：`0.01 -> 0.0`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter16 单变量续跑（train+infer）

### 新增复现配置
- `configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1.json`

### 单变量改动（old -> new）
- 以 iter7（`kjerkdot002`）为锚点：`train.per_beta_steps`：`0 -> 18000`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter17 单变量续跑（train+infer）

### 新增复现配置
- `configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1.json`

### 单变量改动（old -> new）
- 以 iter7（`kjerkdot002`）为锚点：`train.per_eps_demo`：`3.0 -> 2.0`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter18 单变量续跑（train+infer）

### 新增复现配置
- `configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1.json`

### 单变量改动（old -> new）
- 以 iter7（`kjerkdot002`）为锚点：`train.per_alpha`：`0.4 -> 0.3`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter19 单变量续跑（train+infer）

### 新增复现配置
- `configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1.json`

### 单变量改动（old -> new）
- 以 iter7（`kjerkdot002`）为锚点：`train.demo_lambda`：`8.0 -> 6.0`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter20 单变量续跑（train+infer）

### 新增复现配置
- `configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1.json`

### 单变量改动（old -> new）
- 以 iter7（`kjerkdot002`）为锚点：`train.n_step`：`0 -> 3`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter21 单变量续跑（train+infer）

### 新增复现配置
- `configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta9000_v1.json`

### 单变量改动（old -> new）
- 以 iter7（`kjerkdot002`）为锚点：`train.per_beta_steps`：`0 -> 9000`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter22 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_hardcore_infer_kjerkdot002_minprog0005_v1.json`

### 单变量改动（old -> new）
- 以 iter7（`kjerkdot002`）为锚点：`infer.forest_min_progress_m`：`0.01 -> 0.005`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter23 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1.json`

### 单变量改动（old -> new）
- 以 `repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_v1` 为锚点：`infer.goal_stop_delta_deg`：`3.0 -> 5.0`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter24 单变量续跑（train+infer）

### 新增复现配置
- `configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta14_v1.json`

### 单变量改动（old -> new）
- 以 iter7（`kjerkdot002`）为锚点：`train.forest_reward_k_delta`：`1.5 -> 1.4`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/table2_kpis_mean_raw.csv`

## 2026-02-20（SSH-first）iter25 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1.json`

### 单变量改动（old -> new）
- 以 `repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed020_v1` 为锚点：`infer.goal_stop_speed_m_s`：`0.20 -> 0.25`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter26 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1.json`

### 单变量改动（old -> new）
- 以 iter25（`repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1`）为锚点：`infer.forest_min_od_m`：`0.02 -> 0.0005`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter27 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1.json`

### 单变量改动（old -> new）
- 以 iter25（`repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1`）为锚点：`infer.goal_tolerance_m`：`2.5 -> 3.0`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter28 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1.json`

### 单变量改动（old -> new）
- 以 iter25（`repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1`）为锚点：`infer.goal_stop_delta_deg`：`3.0 -> 2.0`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter29 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1.json`

### 单变量改动（old -> new）
- 以 iter25（`repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1`）为锚点：`infer.goal_stop_speed_m_s`：`0.25 -> 0.30`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter30 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1.json`

### 单变量改动（old -> new）
- 以 iter25（`repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1`）为锚点：`infer.forest_min_od_m`：`0.02 -> 0.001`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter31 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1.json`

### 单变量改动（old -> new）
- 以 iter25（`repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1`）为锚点：`infer.forest_min_od_m`：`0.02 -> 0.005`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter32 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1.json`

### 单变量改动（old -> new）
- 以 iter25（`repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1`）为锚点：`infer.forest_min_progress_m`：`-0.05 -> -0.03`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter33 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1.json`

### 单变量改动（old -> new）
- 以 iter32（`repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1`）为锚点：`infer.forest_min_od_m`：`0.02 -> 0.03`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter34 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1.json`

### 单变量改动（old -> new）
- 以 iter32（`repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1`）为锚点：`infer.forest_min_od_m`：`0.02 -> 0.025`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter35 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1.json`

### 单变量改动（old -> new）
- 以 iter34（`repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1`）为锚点：`infer.forest_min_od_m`：`0.025 -> 0.019`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter36 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1.json`

### 单变量改动（old -> new）
- 以 iter35（`repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1`）为锚点：`infer.forest_min_od_m`：`0.019 -> 0.021`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter37 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1.json`

### 单变量改动（old -> new）
- 以 iter36（`repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1`）为锚点：`infer.goal_stop_speed_m_s`：`0.25 -> 0.30`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter38 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1.json`

### 单变量改动（old -> new）
- 以 iter36（`repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1`）为锚点：`infer.forest_min_progress_m`：`-0.03 -> -0.02`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter39 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1.json`

### 单变量改动（old -> new）
- 以 iter38（`repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1`）为锚点：`infer.goal_tolerance_m`：`2.5 -> 1.0`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter40 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1.json`

### 单变量改动（old -> new）
- 以 iter38（`repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1`）为锚点：`infer.forest_min_progress_m`：`-0.02 -> -0.04`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter41 单模块 smoke（Munchausen，train+infer）

### 新增复现配置
- `configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1.json`

### 单变量改动（old -> new）
- 在 `v6p3` smoke 配置上新增 `Munchausen-DQN` 目标塑形：`train.munchausen`：`false -> true`（并启用 `munchausen_tau=0.03`、`munchausen_alpha=0.9`、`munchausen_log_policy_clip_min=-1.0`）。

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- train：`runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656`
- infer：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252`
- train run.json：`runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter42 单模块替换 smoke（cnn-pddqn，train+infer）

### 新增复现配置
- `configs/repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1.json`

### 单变量改动（old -> new）
- 以 iter41（`repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1`）为锚点：`train.rl_algos/infer.rl_algos`：`cnn-ddqn -> cnn-pddqn`（仅 RL 模块替换）。
- 推理容差固定继承 `repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1`：`forest_adm_horizon=40`、`forest_min_progress_m=-0.02`、`forest_min_od_m=0.021`、`goal_tolerance_m=1.0`、`goal_stop_speed_m_s=0.25`、`goal_stop_delta_deg=3.0`。

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- train：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911`
- infer：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523`
- train run.json：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter43 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1.json`

### 单变量改动（old -> new）
- 以 iter40（`repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1`）为锚点：`infer.goal_stop_delta_deg`：`3.0 -> 4.0`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter44 单变量续跑（infer-only）

### 新增复现配置
- `configs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1.json`

### 单变量改动（old -> new）
- 以 iter40（`repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1`）为锚点：`infer.forest_adm_horizon`：`40 -> 35`

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/table2_kpis_mean_raw.csv`

## 2026-02-21（SSH-first）iter45 单模块续跑（终点判定拆分，infer-only）

### 新增复现配置
- `configs/repro_20260221_goal_terminal_tolerance_module_v1.json`

### 单模块改动（old -> new）
- `forest_vehicle_dqn/env.py`：将“近目标区域”与“终点成功判定”拆分：`goal_tolerance_m` 保留用于近目标塑形，新增 `goal_terminal_tolerance_m=0.5` 仅用于终点成功判定。
- `forest_vehicle_dqn/cli/train.py`：新增 `--goal-terminal-tolerance-m`（终点成功判定位置阈值）并传递到环境构造参数。
- `forest_vehicle_dqn/cli/infer.py`：新增 `--goal-terminal-tolerance-m` 并传递到环境构造参数。
- `configs/v6p3.json`：在 `train/infer` 两段显式写入 `goal_terminal_tolerance_m: 0.5`。

### 新增 run（已从 `ubuntu-zzh` 同步到本地）
- infer：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720`
- infer run.json：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/configs/run.json`
- kpi：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/table2_kpis_mean_raw.csv`
