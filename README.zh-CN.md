# dqn（森林场景车辆规划 + 跟踪）

[English](README.md) | 简体中文

本仓库聚焦于森林场景的运动学车辆（Ackermann/自行车模型）环境：`forest_a`、`forest_b`、`forest_c`、`forest_d`。

默认 conda 环境：`ros2py310`。

## 快速开始（Ubuntu/bash）

下面的命令默认你在 `dqn/` 目录下运行，因此输出默认写入 `runs/`：

```bash
cd /home/sun/phdproject/dqn/dqn
```

命令有两种用法：

- 推荐（可复现/CI 友好）：保留 `conda run -n ros2py310 ...`。
- 可选（交互式终端）：先执行一次 `conda activate ros2py310`，随后直接使用 `python ...`。

自检（快速检查依赖导入/设备配置）：

```bash
bash scripts/self_check.sh

#（等价的显式命令）
conda run -n ros2py310 python train.py --self-check
conda run -n ros2py310 python infer.py --self-check
conda run -n ros2py310 python game.py --self-check
```

可选依赖（训练实时窗口）：

```bash
conda run -n ros2py310 python -m pip install -r requirements-optional.txt
```

## 破坏性变更（2026-02-06）

- Forest 环境内部 cost-to-go 链路已移除，改为距离语义的塑形/采样。
- Forest 训练专家支持 `hybrid_astar` 与 `astar_mpc`（`--forest-expert {auto,hybrid_astar,astar_mpc}`，其中 `auto -> hybrid_astar`）。
- Forest 自行车观测从 `11 + 2*N*N` 改为 `10 + N*N`（仅占据图通道）。
- 随机对参数由 `*-cost-m` 全部更名为 `*-dist-m`（旧参数名已删除）。
- 推理新增 short/long 比例阈值参数：
  - `--rand-short-min-dist-ratio`、`--rand-short-max-dist-ratio`
  - `--rand-long-min-dist-ratio`、`--rand-long-max-dist-ratio`

旧版观测布局/参数命名下训练出的模型与配置不再兼容。

## 训练 / 推理（推荐：配置 profile）

profile 位于 `configs/*.json`，通过 `--profile <name>` 加载：

```bash
conda run -n ros2py310 python train.py --profile forest_a_all6_300_cuda
conda run -n ros2py310 python infer.py --profile forest_a_all6_300_cuda
```

在已激活环境（`conda activate ros2py310`）下的等价命令：

```bash
python train.py --profile forest_a_all6_300_cuda
python infer.py --profile forest_a_all6_300_cuda
```

### 最新训练/推理命令（请持续维护）

最后更新：2026-02-24  
当前推荐训练/推理 profile：`repro_20260222_fair_hybrid_candF_train_infer_v1`

```bash
conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1

# 训练完成后，按固定 pairs 跑 short full20
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_<train_timestamp>/models \
  --out repro_20260222_fair_hybrid_candF_short_full20

# 同一 checkpoint 跑 long full20（固定 long pairs）
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --envs forest_a::long \
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json \
  --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_<train_timestamp>/models \
  --out repro_20260222_fair_hybrid_candF_long_full20
```

快速 smoke（同 profile，缩短训练回路）：

```bash
conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --episodes 120 --out candF_smoke
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --models candF_smoke --runs 5 --out candF_smoke
```

说明：该 profile 固化了公平口径（fixed short/long pairs、`runs=20`，且 RL 与 baseline 使用相同 `goal_tolerance_m/goal_terminal_tolerance_m`）。

补充历史 infer-only 候选（同模型 + 同 fixed-pairs 公平口径，无单边容差放宽）：

该区块仅用于消融复现实验，不作为当前最终主结论候选。

```bash
# short full20（2026-02-23 候选）
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --envs forest_a::short \
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json \
  --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models \
  --runs 20 --goal-tolerance-m 2.5 --goal-stop-speed-m-s 0.30 \
  --out repro_20260223_v6p6_short_goaltol25_stops030_full20_v1

# long full20（同覆盖参数）
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --envs forest_a::long \
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json \
  --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models \
  --runs 20 --goal-tolerance-m 2.5 --goal-stop-speed-m-s 0.30 \
  --out repro_20260223_v6p6_long_goaltol25_stops030_full20_v1
```

当前最优 infer-only 候选（`v6p6_orig_retrain`，终点判定参数锁定的公平口径）：

```bash
# short full20（best=od00205）
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --envs forest_a::short \
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json \
  --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models \
  --runs 20 --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 \
  --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.0205 \
  --out repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1

# long full20（同一候选 + 同一约束）
conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 \
  --envs forest_a::long \
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json \
  --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models \
  --runs 20 --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 \
  --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.0205 \
  --out repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1
```

该最优候选的冻结复现 profile（推荐）：

```bash
# short full20
conda run -n ros2py310 python infer.py --profile repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1 \
  --envs forest_a::short --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json --runs 20

# long full20
conda run -n ros2py310 python infer.py --profile repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1 \
  --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20
```

硬核时序 smoke（多步控制历史观测，不挑样本）：

```bash
conda run -n ros2py310 python train.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v5_lstm_stable
conda run -n ros2py310 python infer.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v5_lstm_stable
```

### SSH 优先实验记录（`ubuntu-zzh`，2026-02-20）

- 远端自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- 远端迭代 0（原始 `v6p3_temporal_v1`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1 --models runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810/models"'`
- 远端迭代 1（单变量改动：`forest_reward_k_jerk_delta_dot: 0.08 -> 0.04`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1 --models runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744/models"'`
- 已同步回本地目录：
  - `runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810`
  - `runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744`
- KPI（均值）路径：
  - 迭代0：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810/infer/20260220_114613/table2_kpis_mean_raw.csv`
  - 迭代1：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744/infer/20260220_115546/table2_kpis_mean_raw.csv`
- 门槛差值（`CNN-DDQN - Hybrid A*-MPC`）：
  - 迭代0：short `ΔSR=-0.333, ΔLen=+4.4328, ΔTime=+1.8833`；long `ΔSR=-0.333, ΔLen=+16.5331, ΔTime=+11.9583`
  - 迭代1：short `ΔSR=-0.667, ΔLen=+20.2909, ΔTime=+12.1833`；long `ΔSR=-0.333, ΔLen=+26.3401, ΔTime=+15.9833`
  - 结论：两轮 short/long 三条门槛均未通过，且迭代1进一步退化。
- 远端迭代2（单变量：`dueling false -> true`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_dueling_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_dueling_v1 --models runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501/models"'`
- 远端迭代3（单变量：`aux_admissibility_lambda 0.0 -> 0.1`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/models"'`
- 远端迭代4（继承 iter3 profile + argv 覆盖 `forest_reward_k_t 0.14 -> 0.20`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1 --forest-reward-k-t 0.20 --out hardcore_smoke_v6p3_temporal_auxadm_kt020_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246/models --out hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval"'`
- 远端迭代5（单变量：`cnn_control_lstm false -> true`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_lstm_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_lstm_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835/models --out hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval"'`
- 新增已同步目录：
  - `runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501`
  - `runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835`
  - `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643`
- run.json 路径：
  - iter2 train：`runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501/configs/run.json`
  - iter2 infer：`runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449/configs/run.json`
  - iter3 train：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/configs/run.json`
  - iter3 infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928/configs/run.json`
  - iter4 train：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246/configs/run.json`
  - iter4 infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012/configs/run.json`
  - iter5 train：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835/configs/run.json`
  - iter5 infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643/configs/run.json`
- 新增 KPI（均值）：
  - iter2：`runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449/table2_kpis_mean_raw.csv`
  - iter3：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928/table2_kpis_mean_raw.csv`
  - iter4：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012/table2_kpis_mean_raw.csv`
  - iter5：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643/table2_kpis_mean_raw.csv`
- 新增门槛差值（`CNN-DDQN - Hybrid A*-MPC`）：
  - iter2（short/mid/long）：`ΔSR=-0.200/-0.600/-0.400`，`ΔLen=-0.1107/+11.0572/+13.5322`，`ΔTime=+1.9875/+10.7050/+19.5300`
  - iter3（short/mid/long）：`ΔSR=-0.200/+0.000/+0.000`，`ΔLen=+5.4263/+9.5675/+17.4513`，`ΔTime=+3.5500/+6.9900/+12.0300`
  - iter4（short/mid/long）：`ΔSR=-0.400/-0.200/+0.000`，`ΔLen=+3.1446/+12.1114/+21.4181`，`ΔTime=+2.4667/+7.5925/+11.7500`
  - iter5（short/mid/long）：`ΔSR=-0.200/-0.600/+0.000`，`ΔLen=+6.8288/+23.7504/+28.1549`，`ΔTime=+6.9750/+11.9300/+16.4400`
  - 结论：iter2/iter3/iter4/iter5 均未满足三条门槛，全部 `drop`。
- 远端迭代6（固定 `goal_tolerance_m=1.0` 复评 `kdelta17`）：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p2p1 --models runs/hardcore_smoke_v6p2p1_kdelta17_v1/train_20260220_153753/models --out hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1"'`
- 远端迭代7（固定 `goal_tolerance_m=1.0` 复评 `kjerkdot002`）：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p2p1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_v1/train_20260220_154501/models --out hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1"'`
- 远端迭代8（单变量：`demo_lambda: 8.0 -> 10.0`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile v6p2p1 --demo-lambda 10.0 --out hardcore_smoke_v6p2p1_demolambda10_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p2p1 --models runs/hardcore_smoke_v6p2p1_demolambda10_v1/train_20260220_172633/models --out hardcore_smoke_v6p2p1_demolambda10_v1_eval"'`
- 远端迭代9（单变量：`per_boost_stuck: 0.0 -> 0.25`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_perstuck025_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_perstuck025_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/models"'`
- 远端迭代10（单变量：`forest_reward_k_kappa: 0.20 -> 0.35`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_kkappa035_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_kkappa035_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/models"'`
- 远端迭代11（单变量：`forest_expert_exploration: false -> true`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/models"'`
- 远端迭代12（单变量：`forest_expert_prob_start: 0.70 -> 0.90`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/models"'`
- 远端迭代13（单变量：`forest_demo_pretrain_early_stop_sr: 0.50 -> 0.95`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/models"'`
- 远端迭代14（以 iter7 为锚点单变量：`forest_reward_k_delta: 1.5 -> 1.6`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756/models"'`
- 远端迭代15（以 iter7 为锚点单变量，仅推理：`forest_min_progress_m: 0.01 -> 0.0`）
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_infer_kjerkdot002_minprog0_v1"'`
- 远端迭代16（以 iter7 为锚点单变量：`per_beta_steps: 0 -> 18000`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/models"'`
- 远端迭代17（以 iter7 为锚点单变量：`per_eps_demo: 3.0 -> 2.0`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/models"'`
- 远端迭代18（以 iter7 为锚点单变量：`per_alpha: 0.4 -> 0.3`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/models"'`
- 远端迭代19（以 iter7 为锚点单变量：`demo_lambda: 8.0 -> 6.0`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/models --out hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval"'`
- 远端迭代20（以 iter7 为锚点单变量：`n_step: 0 -> 3`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/models --out hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval"'`
- 远端迭代22（以 iter7 为锚点单变量，仅推理：`forest_min_progress_m: 0.01 -> 0.005`）
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_infer_kjerkdot002_minprog0005_v1"'`
- 远端迭代24（以 iter7 为锚点单变量：`forest_reward_k_delta: 1.5 -> 1.4`）
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --forest-reward-k-delta 1.4 --out hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/models --out hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval"'`
- 远端迭代25（以 `...stopspeed020_v1` 为锚点单变量，仅推理：`goal_stop_speed_m_s: 0.20 -> 0.25`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1"'`
- 远端迭代26（以 iter25 为锚点单变量，仅推理：`forest_min_od_m: 0.02 -> 0.0005`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1"'`
- 远端迭代27（以 iter25 为锚点单变量，仅推理：`goal_tolerance_m: 2.5 -> 3.0`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1"'`
- 远端迭代28（以 iter25 为锚点单变量，仅推理：`goal_stop_delta_deg: 3.0 -> 2.0`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1"'`
- 远端迭代29（以 iter25 为锚点单变量，仅推理：`goal_stop_speed_m_s: 0.25 -> 0.30`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1"'`
- 远端迭代30（以 iter25 为锚点单变量，仅推理：`forest_min_od_m: 0.02 -> 0.001`）
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代31（以 iter25 为锚点单变量，仅推理：`forest_min_od_m: 0.02 -> 0.005`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代32（以 iter25 为锚点单变量，仅推理：`forest_min_progress_m: -0.05 -> -0.03`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代33（以 iter32 为锚点单变量，仅推理：`forest_min_od_m: 0.02 -> 0.03`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代34（以 iter32 为锚点单变量，仅推理：`forest_min_od_m: 0.02 -> 0.025`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代35（以 iter34 为锚点单变量，仅推理：`forest_min_od_m: 0.025 -> 0.019`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代36（以 iter35 为锚点单变量，仅推理：`forest_min_od_m: 0.019 -> 0.021`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代37（以 iter36 为锚点单变量，仅推理：`goal_stop_speed_m_s: 0.25 -> 0.30`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代38（以 iter36 为锚点单变量，仅推理：`forest_min_progress_m: -0.03 -> -0.02`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代39（以 iter38 为锚点单变量，仅推理：`goal_tolerance_m: 2.5 -> 1.0`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代40（以 iter38 为锚点单变量，仅推理：`forest_min_progress_m: -0.02 -> -0.04`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代41（单模块 smoke：启用 `Munchausen-DQN`，train+infer）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1 --models runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/models --out hardcore_smoke_v6p3_munchausen_v1_eval"'`
- 远端迭代42（单模块 smoke：`cnn-ddqn -> cnn-pddqn`，保留 `Munchausen-DQN`，train+infer）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 训练：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1 --models runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/models --out hardcore_smoke_v6p3_pddqn_munchausen_v1_eval"'`
- 远端迭代43（以 iter40 为锚点单变量，仅推理：`goal_stop_delta_deg: 3.0 -> 4.0`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代44（以 iter40 为锚点单变量，仅推理：`forest_adm_horizon: 40 -> 35`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- 远端迭代45（单模块，仅推理：终点判定拆分 `goal_tolerance_m` 与 `goal_terminal_tolerance_m`）
  - 自检：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
  - 推理：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_goal_terminal_tolerance_module_v1 --models runs/v6p3_smoke_ssh_ubuntu_zzh_20260219/train_20260220_110242/models"'`
- 新增已同步目录：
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
- run.json 路径补充：
  - iter6 infer：`runs/hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1/20260220_171858/configs/run.json`
  - iter7 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1/20260220_172434/configs/run.json`
  - iter8 train：`runs/hardcore_smoke_v6p2p1_demolambda10_v1/train_20260220_172633/configs/run.json`
  - iter8 infer：`runs/hardcore_smoke_v6p2p1_demolambda10_v1_eval/20260220_173314/configs/run.json`
  - iter9 train：`runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/configs/run.json`
  - iter9 infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/infer/20260220_175801/configs/run.json`
  - iter10 train：`runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/configs/run.json`
  - iter10 infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/infer/20260220_183021/configs/run.json`
  - iter11 train：`runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/configs/run.json`
  - iter11 infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/infer/20260220_184328/configs/run.json`
  - iter12 train：`runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/configs/run.json`
  - iter12 infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/infer/20260220_185348/configs/run.json`
  - iter13 train：`runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/configs/run.json`
  - iter13 infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/infer/20260220_190359/configs/run.json`
  - iter14 train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756/configs/run.json`
  - iter14 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/configs/run.json`
  - iter15 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/configs/run.json`
  - iter16 train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/configs/run.json`
  - iter16 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/configs/run.json`
  - iter17 train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/configs/run.json`
  - iter17 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/configs/run.json`
  - iter18 train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/configs/run.json`
  - iter18 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/configs/run.json`
  - iter19 train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/configs/run.json`
  - iter19 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/configs/run.json`
  - iter20 train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/configs/run.json`
  - iter20 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/configs/run.json`
  - iter21 train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539/configs/run.json`
  - iter21 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/configs/run.json`
  - iter22 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/configs/run.json`
  - iter23 infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/configs/run.json`
  - iter24 train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/configs/run.json`
  - iter24 infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/configs/run.json`
  - iter25 infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/configs/run.json`
  - iter26 infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/configs/run.json`
  - iter27 infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/configs/run.json`
  - iter28 infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/configs/run.json`
  - iter29 infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/configs/run.json`
  - iter30 infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/configs/run.json`
  - iter31 infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/configs/run.json`
  - iter32 infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/configs/run.json`
  - iter33 infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/configs/run.json`
  - iter34 infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/configs/run.json`
  - iter35 infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/configs/run.json`
  - iter36 infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/configs/run.json`
  - iter37 infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/configs/run.json`
  - iter38 infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/configs/run.json`
  - iter39 infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/configs/run.json`
  - iter40 infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/configs/run.json`
- iter41 train：`runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/configs/run.json`
- iter41 infer：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/configs/run.json`
- iter42 train：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/configs/run.json`
- iter42 infer：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/configs/run.json`
- iter43 infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/configs/run.json`
- iter44 infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/configs/run.json`
- iter45 infer：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/configs/run.json`
- 新增 KPI（均值）补充：
  - iter6：`runs/hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1/20260220_171858/table2_kpis_mean_raw.csv`
  - iter7：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1/20260220_172434/table2_kpis_mean_raw.csv`
  - iter8：`runs/hardcore_smoke_v6p2p1_demolambda10_v1_eval/20260220_173314/table2_kpis_mean_raw.csv`
  - iter9：`runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/infer/20260220_175801/table2_kpis_mean_raw.csv`
  - iter10：`runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/infer/20260220_183021/table2_kpis_mean_raw.csv`
  - iter11：`runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/infer/20260220_184328/table2_kpis_mean_raw.csv`
  - iter12：`runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/infer/20260220_185348/table2_kpis_mean_raw.csv`
  - iter13：`runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/infer/20260220_190359/table2_kpis_mean_raw.csv`
  - iter14：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/table2_kpis_mean_raw.csv`
  - iter15：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/table2_kpis_mean_raw.csv`
  - iter16：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/table2_kpis_mean_raw.csv`
  - iter17：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/table2_kpis_mean_raw.csv`
  - iter18：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/table2_kpis_mean_raw.csv`
  - iter19：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/table2_kpis_mean_raw.csv`
  - iter20：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/table2_kpis_mean_raw.csv`
  - iter21：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/table2_kpis_mean_raw.csv`
  - iter22：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/table2_kpis_mean_raw.csv`
  - iter23：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/table2_kpis_mean_raw.csv`
  - iter24：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/table2_kpis_mean_raw.csv`
  - iter25：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/table2_kpis_mean_raw.csv`
  - iter26：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/table2_kpis_mean_raw.csv`
  - iter27：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/table2_kpis_mean_raw.csv`
  - iter28：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/table2_kpis_mean_raw.csv`
  - iter29：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/table2_kpis_mean_raw.csv`
  - iter30：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/table2_kpis_mean_raw.csv`
  - iter31：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/table2_kpis_mean_raw.csv`
  - iter32：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/table2_kpis_mean_raw.csv`
  - iter33：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/table2_kpis_mean_raw.csv`
  - iter34：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/table2_kpis_mean_raw.csv`
  - iter35：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/table2_kpis_mean_raw.csv`
  - iter36：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/table2_kpis_mean_raw.csv`
  - iter37：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/table2_kpis_mean_raw.csv`
  - iter38：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/table2_kpis_mean_raw.csv`
  - iter39：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/table2_kpis_mean_raw.csv`
- iter40：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/table2_kpis_mean_raw.csv`
- iter41：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/table2_kpis_mean_raw.csv`
- iter42：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/table2_kpis_mean_raw.csv`
- iter43：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/table2_kpis_mean_raw.csv`
- iter44：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/table2_kpis_mean_raw.csv`
- iter45：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/table2_kpis_mean_raw.csv`
- 新增门槛差值补充（`CNN-DDQN - Hybrid A*-MPC`）：
  - iter6（short/mid/long）：`ΔSR=+0.000/-0.400/+0.000`，`ΔLen=+0.2733/-0.9139/+0.9742`，`ΔTime=+2.4900/+0.2633/+1.3700`，`ΔCurv=+0.085693/+0.046367/+0.100965`
  - iter7（short/mid/long）：`ΔSR=-0.200/+0.000/+0.000`，`ΔLen=-1.2912/+1.6558/+0.8634`，`ΔTime=-0.2000/+2.0600/+1.0700`，`ΔCurv=-0.001931/+0.044993/+0.069156`
  - iter8（short/mid/long）：`ΔSR=-0.200/-0.400/-0.200`，`ΔLen=+14.2185/+0.4817/+4.2839`，`ΔTime=+17.3000/+0.7800/+7.4800`，`ΔCurv=+0.058761/+0.037373/+0.147371`
  - iter9（short/mid/long）：`ΔSR=-0.400/-0.600/-0.200`，`ΔLen=+7.6033/+9.6855/+21.9580`，`ΔTime=+5.2500/+6.8050/+12.5425`，`ΔCurv=+0.113559/+0.113894/+0.178721`
  - iter10（short/mid/long）：`ΔSR=-0.200/+0.000/-0.400`，`ΔLen=+8.1029/+16.5516/+26.4317`，`ΔTime=+7.6375/+12.4000/+20.4133`，`ΔCurv=+0.197484/+0.192980/+0.209274`
  - iter11（short/mid/long）：`ΔSR=-0.600/-0.600/-0.400`，`ΔLen=+8.5769/+14.8181/+24.1104`，`ΔTime=+4.0250/+11.5300/+18.9467`，`ΔCurv=+0.013541/+0.066527/+0.148825`
  - iter12（short/mid/long）：`ΔSR=+0.000/+0.000/-0.400`，`ΔLen=+9.4504/+17.0660/+22.7286`，`ΔTime=+6.6300/+14.1200/+24.0633`，`ΔCurv=+0.098877/+0.192016/+0.228503`
  - iter13（short/mid/long）：`ΔSR=+0.000/-0.200/-0.800`，`ΔLen=+2.9500/+14.2731/+32.3369`，`ΔTime=+7.7300/+22.7300/+21.1300`，`ΔCurv=+0.283662/+0.471229/+0.217925`
  - iter14（short/mid/long）：`ΔSR=-0.200/+0.000/-0.200`，`ΔLen=-1.0105/+0.0473/+1.8267`，`ΔTime=-0.6375/+0.2200/+1.5925`，`ΔCurv=+0.050395/+0.058223/+0.099700`
  - iter15（short/mid/long）：`ΔSR=-0.200/+0.000/-0.200`，`ΔLen=-1.2912/+1.6601/+0.5252`，`ΔTime=-0.2000/+2.1100/+0.8300`，`ΔCurv=-0.001931/+0.049692/+0.063114`
  - iter16（short/mid/long）：`ΔSR=-0.200/-0.200/+0.000`，`ΔLen=-1.1226/+1.3755/+1.7113`，`ΔTime=-0.6875/+4.0300/+5.4100`，`ΔCurv=+0.034446/+0.069245/+0.096009`
  - iter17（short/mid/long）：`ΔSR=-0.200/-0.200/-0.400`，`ΔLen=-1.0835/+0.3474/+3.4743`，`ΔTime=-0.6625/+0.4675/+7.3800`，`ΔCurv=+0.022110/+0.042381/+0.123238`
  - iter18（short/mid/long）：`ΔSR=+0.000/-0.200/+0.000`，`ΔLen=+2.2200/+3.1837/+2.0088`，`ΔTime=+8.1300/+6.6050/+1.7900`，`ΔCurv=+0.163429/+0.112781/+0.140018`
  - iter19（short/mid/long）：`ΔSR=-0.400/-0.200/-0.400`，`ΔLen=-2.1082/-0.1574/+0.8991`，`ΔTime=-1.0833/+2.0050/+2.3133`，`ΔCurv=-0.033810/+0.053324/+0.064787`
  - iter20（short/mid/long）：`ΔSR=-0.200/-0.400/-0.800`，`ΔLen=+3.4283/+1.8184/+2.9520`，`ΔTime=+4.6250/+3.7633/+3.8800`，`ΔCurv=+0.094259/+0.072498/+0.082539`
  - iter21（short/mid/long）：`ΔSR=-0.400/-0.200/-0.600`，`ΔLen=-2.3091/+2.4022/+2.7409`，`ΔTime=-1.1833/+10.0050/+1.9800`，`ΔCurv=+0.011402/+0.068140/+0.127167`
  - iter22（short/mid/long）：`ΔSR=-0.200/+0.000/-0.200`，`ΔLen=-1.2912/+1.6660/+0.6902`，`ΔTime=-0.2000/+2.0900/+0.8800`，`ΔCurv=-0.001931/+0.049762/+0.064975`
  - iter23（short/mid/long）：`ΔSR=-0.200/+0.000/+0.000`，`ΔLen=-2.1582/-0.6153/-0.5872`，`ΔTime=-1.0375/+0.6300/+0.0800`，`ΔCurv=-0.017899/+0.070544/+0.007390`
  - iter24（short/mid/long）：`ΔSR=+0.000/-0.200/-0.200`，`ΔLen=-1.0569/+0.3507/-0.1226`，`ΔTime=-0.3900/+0.2300/+0.5800`，`ΔCurv=+0.016018/+0.021342/+0.044549`
  - iter25（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.6342/-1.1599/-1.0481`，`ΔTime=-1.3300/+0.3000/-0.1100`，`ΔCurv=+0.020555/+0.067915/+0.008201`
  - iter26（short/mid/long）：`ΔSR=+0.000/-0.200/-0.200`，`ΔLen=-2.5793/+0.2332/-0.7387`，`ΔTime=-1.2700/+6.6550/+0.2475`，`ΔCurv=+0.024839/+0.082897/+0.023740`
  - iter27（short/mid/long）：`ΔSR=-0.200/+0.000/+0.000`，`ΔLen=-3.6040/-1.6124/-1.3131`，`ΔTime=-1.7750/+0.0500/-0.2700`，`ΔCurv=+0.016947/+0.068318/+0.008261`
  - iter28（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.7318/-1.1599/-1.0481`，`ΔTime=-1.6000/+0.3000/-0.1100`，`ΔCurv=+0.020961/+0.067915/+0.008201`
  - iter29（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.6339/-1.1533/-1.0513`，`ΔTime=-1.3300/+0.3300/-0.1200`，`ΔCurv=+0.020621/+0.067999/+0.008256`
  - iter30（short/mid/long）：`ΔSR=+0.000/-0.200/+0.000`，`ΔLen=-2.5793/+0.2149/+0.4192`，`ΔTime=-1.2700/+6.6425/+1.7200`，`ΔCurv=+0.024839/+0.082388/+0.026110`
  - iter31（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.5793/-0.1306/-0.5369`，`ΔTime=-1.2700/+5.7500/+0.9900`，`ΔCurv=+0.024839/+0.107921/+0.045249`
  - iter32（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.6208/-1.1017/-0.9498`，`ΔTime=-1.3300/+0.3300/-0.1200`，`ΔCurv=+0.019560/+0.069576/+0.007490`
  - iter33（short/mid/long）：`ΔSR=+0.000/+0.000/-0.200`，`ΔLen=-2.6040/-0.7769/-0.8771`，`ΔTime=-1.3200/+0.9700/-0.1650`，`ΔCurv=+0.018609/+0.100912/+0.012065`
  - iter34（short/mid/long）：`ΔSR=+0.000/+0.000/-0.200`，`ΔLen=-2.6208/-0.9845/-0.5702`，`ΔTime=-1.3300/+0.7100/-0.0025`，`ΔCurv=+0.019560/+0.071521/+0.016168`
  - iter35（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.6133/-0.9376/-0.3637`，`ΔTime=-1.3200/+0.9800/+0.2000`，`ΔCurv=+0.018468/+0.068749/+0.017812`
  - iter36（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.6208/-1.1377/-0.9498`，`ΔTime=-1.3300/+0.1100/-0.1200`，`ΔCurv=+0.019560/+0.057419/+0.007490`
  - iter37（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.6186/-1.1350/-0.9509`，`ΔTime=-1.3200/+0.1200/-0.1200`，`ΔCurv=+0.019617/+0.057460/+0.007576`
  - iter38（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.6208/-1.0987/-0.9498`，`ΔTime=-1.3300/+0.1500/-0.1200`，`ΔCurv=+0.019560/+0.054722/+0.007490`
  - iter39（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-0.5911/+0.2831/+0.1027`，`ΔTime=+0.5700/+0.9900/+0.7300`，`ΔCurv=+0.054146/+0.052398/+0.016759`
- iter40（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.6220/-1.1718/-1.1054`，`ΔTime=-1.3300/+0.0900/-0.1400`，`ΔCurv=+0.019594/+0.057609/+0.008304`
- iter41（short/mid/long）：`ΔSR=+0.000/-0.200/-0.400`，`ΔLen=-0.8100/+1.9877/+3.5508`，`ΔTime=-0.2200/+3.5425/+4.0100`，`ΔCurv=-0.024898/+0.020388/+0.029146`
- iter42（short/mid/long，`cnn-pddqn`）：`ΔSR=-0.200/-0.200/-0.600`，`ΔLen=+0.1707/+2.6254/+6.8958`，`ΔTime=+1.4125/+3.2050/+6.7600`，`ΔCurv=+0.099053/+0.088106/+0.117315`
- iter43（short/mid/long）：`ΔSR=+0.000/+0.000/+0.000`，`ΔLen=-2.6220/-1.1718/-1.1048`，`ΔTime=-1.3300/+0.0900/-0.1300`，`ΔCurv=+0.019594/+0.057609/+0.008361`
- iter44（short/mid/long）：`ΔSR=+0.000/+0.000/-0.200`，`ΔLen=-2.3777/-0.8283/-0.8253`，`ΔTime=-0.7600/+0.7100/-0.1650`，`ΔCurv=+0.044134/+0.074414/+0.017628`
- iter45（short/long）：`ΔSR=-0.800/-0.800`，`ΔLen=-3.8650/+22.1077`，`ΔTime=-2.1700/+18.9200`，`ΔCurv=-0.068477/+0.145456`
- 结论：iter6/iter7/iter8/iter9/iter10/iter11/iter12/iter13/iter14/iter15/iter16/iter17/iter18/iter19/iter20/iter21/iter22/iter23/iter24/iter25/iter26/iter27/iter28/iter29/iter30/iter31/iter32/iter33/iter34/iter35/iter36/iter37/iter38/iter39/iter40/iter41/iter42/iter43/iter44/iter45 均未满足三条门槛，全部 `drop`。

固定 mid（14–42m）推理命令（strict vs hybrid，runs=20）：

```bash
conda run -n ros2py310 python infer.py --profile repro_20260211_v5_reval_v3p11_strict_mid_pairs20_v1
conda run -n ros2py310 python infer.py --profile repro_20260211_v5_reval_v3p11_hybrid_mid_pairs20_v1
```

v6p1 timeout-tune 固定 pairs 推理命令（hybrid/shielded，runs=20；profile 内已固定 checkpoint）：

```bash
# NOTE: v6p1 的 long/mid gating 会让 short 回退；short 仍沿用 v6。
conda run -n ros2py310 python infer.py --profile repro_20260211_v6_timeout_tune_hybrid_short_pairs20_v1
conda run -n ros2py310 python infer.py --profile repro_20260211_v6p1_timeout_tune_hybrid_mid_pairs20_v1
conda run -n ros2py310 python infer.py --profile repro_20260211_v6p1_timeout_tune_hybrid_long_pairs20_v1
```

### 训练实时显示（pygame，仅 RL 阶段）

默认关闭；训练时显式开启：

```bash
conda run -n ros2py310 python train.py --profile repro_20260210_train_live_view_pygame_smoke --live-view --live-view-fps 0 --live-view-window-size 900 --live-view-trail-len 300 --live-view-skip-steps 1
```

- 仅在 RL 训练 `env+algo` 阶段显示；demo collect / demo pretrain 不显示。
- 手动关闭 pygame 窗口不会中断训练，会自动降级为无窗口模式。
- 若未安装 `pygame`，训练继续执行，并打印安装提示。
- 碰撞检测框默认开启（固定车体外框，按 `pose_m` 航向角旋转）；可用 `--no-live-view-collision-box` 关闭显示。

### 交互式点目标 game（pygame）

在地图上鼠标左键点 goal（目标点），选择规划器，然后用 `mpc` 跟踪规划路径。

```bash
conda run -n ros2py310 python game.py --profile repro_20260212_interactive_game_forest_a_v1
```

规划器快捷键：`1`=hybrid A*，`2`=RRT*，`3`=grid A*，`4`=cnn-ddqn（需要 `--rl-checkpoint <path>`）。  
其他：`R` 重置，`SPACE` 暂停，`P` 重新规划。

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

## 推荐迭代流程（时间优先）

日常 DDQN/CNN 调参建议采用两阶段流程，优先缩短反馈周期：

1. 阶段 0（自检）：

```bash
conda run -n ros2py310 python train.py --self-check
conda run -n ros2py310 python infer.py --self-check
```

2. 阶段 1（smoke 快速回路）：

```bash
conda run -n ros2py310 python train.py --profile repro_20260211_forest_a_cnn_ddqn_v5_smoke_midcover_v1
conda run -n ros2py310 python infer.py --profile repro_20260211_forest_a_cnn_ddqn_v5_smoke_midcover_v1
```

3. 阶段 2（full 门槛评测，仅在 smoke 明显改善后执行）：

```bash
conda run -n ros2py310 python infer.py --profile repro_20260211_forest_a_cnn_ddqn_v5_smoke --models runs/repro_20260211_v5_retrain_v3p11_smoke/train_20260211_080356/models --out repro_20260211_v5_full20 --runs 20
```

默认约定：若 smoke 未显示有效提升，不直接进入长时 full 全量评测。

## 最终验收门槛（short/long 双套件 + runs=20）

最终结论必须在 short/long 双套件上分别使用 `runs=20` 汇报。

使用 `table2_kpis_mean_raw.csv`，将 `CNN-DDQN` 对比 `Hybrid A*-MPC`，并同时满足：

- `success_rate(CNN-DDQN) >= success_rate(Hybrid A*-MPC)`
- `avg_path_length(CNN-DDQN) < avg_path_length(Hybrid A*-MPC)`
- `avg_curvature_1_m(CNN-DDQN) < avg_curvature_1_m(Hybrid A*-MPC)`

终点判定模块说明（2026-02-21）：`--goal-tolerance-m` 用于“近目标区域”塑形，
`--goal-terminal-tolerance-m` 用于终点成功判定，默认收紧为 `0.5m`。

任一套件未满足任一条件，即视为未通过最终门槛。

推理口径命名说明：本仓库区分 `strict-argmax`（旧称 strict no-fallback）与 `shielded/masked/hybrid`。`strict-argmax` 指推理期纯 `argmax(Q)`（不做 masking/top-k/stop-override/replacement/启发式接管/规划器接管）；允许计算 mask 仅用于统计/诊断。若推理期启用任何干预，请按 `shielded/masked/hybrid` 命名（不得宣称 `strict-argmax`/strict no-fallback）。

### strict-argmax vs hybrid（固定 pairs 复评测模板）

为避免 random pair 漂移，建议在**固定随机样本**上同时汇报两套推理口径：

- `strict-argmax`：使用 `--forest-no-fallback`（推理纯 `argmax(Q)`）
- `hybrid/shielded`：使用 `--no-forest-no-fallback`（允许 stop-override + replacement；不启用启发式 fallback）

固定 pairs（forest_a，short/long 各 20）：

- `configs/repro_20260210_forest_a_pairs_short20_v1.json`
- `configs/repro_20260210_forest_a_pairs_long20_v1.json`

模板（复用 profile 以保证与 checkpoint 的 env/action-space 参数一致）：

```bash
PROFILE=repro_20260211_forest_a_cnn_ddqn_v5_smoke
MODELS_DIR="runs/<exp>/<train_timestamp>/models"

# strict-argmax（short）
conda run -n ros2py310 python infer.py --profile "$PROFILE" --baselines \\
  --envs forest_a::short --no-rand-two-suites --random-start-goal --runs 20 \\
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json \\
  --models "$MODELS_DIR" --out repro_reval_strict_short_pairs20 \\
  --forest-no-fallback

# hybrid/shielded（short）
conda run -n ros2py310 python infer.py --profile "$PROFILE" --baselines \\
  --envs forest_a::short --no-rand-two-suites --random-start-goal --runs 20 \\
  --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json \\
  --models "$MODELS_DIR" --out repro_reval_hybrid_short_pairs20 \\
  --no-forest-no-fallback
```

long 套件同理：把 `forest_a::short` 与 `pairs_short20` 改为 `forest_a::long` 与 `pairs_long20`。

## 示教数据（DQfD）

默认训练使用 `--demo-mode dqfd`（严格 DQfD 风格）：

- 优先回放（PER）+ 重要性采样（IS）权重
- 1-step TD + n-step TD + large-margin 专家损失 + L2 正则
- 不包含 behavior cloning 的 CE（以满足 DQfD 定义口径）

如需复现旧版示教稳定器行为，请使用 `--demo-mode legacy`。

如需使用 A*+MPC 专家并启用曲线优化（shortcut + 重采样 + 最小转弯半径约束 + 双圆碰撞检测），可使用
`--forest-expert astar_mpc` 配合 `--forest-astar-opt-*` 与 `--forest_mpc_*` 参数，或直接加载 profile：

```bash
conda run -n ros2py310 python train.py --profile repro_20260208_forest_a_cnn_ddqn_dqfd_astar_mpc_curveopt_300
```

论文 PDF 与 BibTeX 已归档在 `paper/dqfd_refs/`。

## 基线评估（无需 RL checkpoint）

现在 `--baselines all` 默认包含 6 个基线（固定顺序）：

1. `astar`
2. `hybrid_astar`
3. `rrt_star`
4. `astar_mpc`（`A*-MPC`）
5. `hybrid_astar_mpc`（`Hybrid A*-MPC`）
6. `rrt_mpc`（`RRT-MPC`）

CPU 运行六基线：

```bash
conda run -n ros2py310 python infer.py --envs forest_a --out outputs_forest_baselines --baselines all --skip-rl --runs 5 --device cpu
```

只跑 MPC 组合基线：

```bash
conda run -n ros2py310 python infer.py --envs forest_a --out outputs_forest_mpc_baselines --baselines astar_mpc hybrid_astar_mpc rrt_mpc --skip-rl --runs 5 --device cpu
```

旧的 `forest_baseline_mpc_*` 配置键在 infer 加载时会被忽略（已弃用）。

### 固定随机样本公平对比（规划基线）

推荐使用固定随机样本 profile，对规划基线（A* / Hybrid A* / RRT*）进行公平评测：

```bash
conda run -n ros2py310 python infer.py --profile repro_20260206_6baselines_fair_forest_a_fixedpairs --skip-rl
```

该 profile 使用固定 start-goal 样本文件：

- `configs/repro_20260206_6baselines_fair_forest_a_pairs.json`
- （short/long 分套件固定样本）`configs/repro_20260210_forest_a_pairs_short20_v1.json`、`configs/repro_20260210_forest_a_pairs_long20_v1.json`

## 成功判定

森林自行车模型的成功条件：

- `reached_pose`：到达目标位置容差内，并且（可选）满足朝向容差
- `reached_stop`：车辆已停止且车轮几乎打直（`|v|` 与 `|delta|` 接近 0）
- `reached` / “success” == `reached_pose AND reached_stop`

实现位置：`forest_vehicle_dqn/env.py`（`AMRBicycleEnv._step_with_controls`、`_goal_pose_reached`、`_goal_stop_reached`）。

更多可运行示例与参数速查：[`runtxt.md`](runtxt.md)。
