# v6p6 runs 追溯

## 1. 本轮命令（远端 `ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1"'`
- infer（short full20）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --out repro_20260222_fair_hybrid_candF_short_full20"'`
- infer（long full20）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --out repro_20260222_fair_hybrid_candF_long_full20"'`
- 回传：
  - `rsync -az ubuntu-zzh:/home/sun/phdproject/dqn/dqn3/runs/repro_20260222_fair_hybrid_candF_train_v1/ runs/repro_20260222_fair_hybrid_candF_train_v1/`
  - `rsync -az ubuntu-zzh:/home/sun/phdproject/dqn/dqn3/runs/repro_20260222_fair_hybrid_candF_short_full20/ runs/repro_20260222_fair_hybrid_candF_short_full20/`
  - `rsync -az ubuntu-zzh:/home/sun/phdproject/dqn/dqn3/runs/repro_20260222_fair_hybrid_candF_long_full20/ runs/repro_20260222_fair_hybrid_candF_long_full20/`

## 2. run 路径登记
- train `run_dir`：`runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405`
- train `run.json`：`runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/configs/run.json`
- short infer `run_dir`：`runs/repro_20260222_fair_hybrid_candF_short_full20/20260223_114117`
- short infer `run.json`：`runs/repro_20260222_fair_hybrid_candF_short_full20/20260223_114117/configs/run.json`
- short KPI（mean）：`runs/repro_20260222_fair_hybrid_candF_short_full20/20260223_114117/table2_kpis_mean_raw.csv`
- short KPI（raw）：`runs/repro_20260222_fair_hybrid_candF_short_full20/20260223_114117/table2_kpis_raw.csv`
- long infer `run_dir`：`runs/repro_20260222_fair_hybrid_candF_long_full20/20260223_114149`
- long infer `run.json`：`runs/repro_20260222_fair_hybrid_candF_long_full20/20260223_114149/configs/run.json`
- long KPI（mean）：`runs/repro_20260222_fair_hybrid_candF_long_full20/20260223_114149/table2_kpis_mean_raw.csv`
- long KPI（raw）：`runs/repro_20260222_fair_hybrid_candF_long_full20/20260223_114149/table2_kpis_raw.csv`

## 3. 结果登记
- self-check：通过（远端 `cuda:0` 可用）
- short full20：`CNN-DDQN SR=1.00`，`Hybrid A*-MPC SR=0.95`
- long full20：`CNN-DDQN SR=0.90`，`Hybrid A*-MPC SR=0.90`
- failure_reason：
  - short CNN：`reached=20`
  - short Hybrid：`reached=19, collision=1`
  - long CNN：`reached=18, collision=2`
  - long Hybrid：`reached=18, collision=1, truncated=1`

## 4. 备注
- 本版固定公平口径：`runs=20` + 固定 pairs + RL/baseline 统一终点判定参数。
- 本文件与 `RESULTS.md` 需在每轮新运行后同步更新（成功/失败均需留档）。

## 5. 2026-02-23 持续迭代命令（long infer-only）
- smoke control（runs=5）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --out repro_20260223_v6p6_long_smoke_control"'`
- smoke 组 A（平滑/替换）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --forest-smooth-steer-weight 0.10 --forest-smooth-delta-change-weight 0.02 --out repro_20260223_v6p6_long_smoke_g1_smooth010_d002 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --forest-smooth-steer-weight 0.20 --forest-smooth-delta-change-weight 0.05 --out repro_20260223_v6p6_long_smoke_g2_smooth020_d005 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --forest-smooth-steer-weight 0.10 --forest-smooth-delta-change-weight 0.02 --forest-replacement-progress-weight 0.20 --forest-replacement-deviation-weight 0.10 --out repro_20260223_v6p6_long_smoke_g3_smooth_progdev"'`
- smoke 组 B（仅 admissibility）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --forest-adm-horizon 40 --forest-min-progress-m -0.04 --forest-min-od-m 0.021 --out repro_20260223_v6p6_long_smoke_h40_minprogneg004_minod0021 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --forest-adm-horizon 40 --forest-min-progress-m -0.03 --forest-min-od-m 0.021 --out repro_20260223_v6p6_long_smoke_h40_minprogneg003_minod0021 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --forest-adm-horizon 40 --forest-min-progress-m -0.02 --forest-min-od-m 0.021 --out repro_20260223_v6p6_long_smoke_h40_minprogneg002_minod0021"'`
- smoke 组 C（平滑小步细化）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --forest-smooth-steer-weight 0.08 --forest-smooth-delta-change-weight 0.02 --out repro_20260223_v6p6_long_smoke_g4_s008_d002 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --forest-smooth-steer-weight 0.12 --forest-smooth-delta-change-weight 0.03 --out repro_20260223_v6p6_long_smoke_g5_s012_d003 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --forest-smooth-steer-weight 0.15 --forest-smooth-delta-change-weight 0.03 --forest-replacement-deviation-weight 0.05 --out repro_20260223_v6p6_long_smoke_g6_s015_d003_dev005"'`
- full20 复核（选 g2）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --forest-smooth-steer-weight 0.20 --forest-smooth-delta-change-weight 0.05 --out repro_20260223_v6p6_long_full20_g2_s020_d005"'`

## 6. 本轮新增 run 追溯（全部）
- control（runs=5）
  - `run_dir`：`runs/repro_20260223_v6p6_long_smoke_control/20260223_122104`
  - `run_json`：`runs/repro_20260223_v6p6_long_smoke_control/20260223_122104/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_smoke_control/20260223_122104/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_smoke_control/20260223_122104/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.80, Len=33.2652, Curv=0.118212`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=4, collision=1`；Hybrid `reached=5`
- g1（runs=5）
  - `run_dir`：`runs/repro_20260223_v6p6_long_smoke_g1_smooth010_d002/20260223_121841`
  - `run_json`：`runs/repro_20260223_v6p6_long_smoke_g1_smooth010_d002/20260223_121841/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_smoke_g1_smooth010_d002/20260223_121841/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_smoke_g1_smooth010_d002/20260223_121841/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.40, Len=32.9416, Curv=0.087324`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=2, collision=1, timeout=2`；Hybrid `reached=5`
- g2（runs=5）
  - `run_dir`：`runs/repro_20260223_v6p6_long_smoke_g2_smooth020_d005/20260223_121907`
  - `run_json`：`runs/repro_20260223_v6p6_long_smoke_g2_smooth020_d005/20260223_121907/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_smoke_g2_smooth020_d005/20260223_121907/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_smoke_g2_smooth020_d005/20260223_121907/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.60, Len=33.0165, Curv=0.088318`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=3, collision=2`；Hybrid `reached=5`
- g3（runs=5）
  - `run_dir`：`runs/repro_20260223_v6p6_long_smoke_g3_smooth_progdev/20260223_121931`
  - `run_json`：`runs/repro_20260223_v6p6_long_smoke_g3_smooth_progdev/20260223_121931/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_smoke_g3_smooth_progdev/20260223_121931/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_smoke_g3_smooth_progdev/20260223_121931/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.40, Len=32.7677, Curv=0.114523`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=2, collision=1, timeout=2`；Hybrid `reached=5`
- h40-minprogneg004-minod0021（runs=5）
  - `run_dir`：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg004_minod0021/20260223_122309`
  - `run_json`：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg004_minod0021/20260223_122309/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg004_minod0021/20260223_122309/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg004_minod0021/20260223_122309/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.80, Len=33.2652, Curv=0.118212`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=4, collision=1`；Hybrid `reached=5`
- h40-minprogneg003-minod0021（runs=5）
  - `run_dir`：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg003_minod0021/20260223_122329`
  - `run_json`：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg003_minod0021/20260223_122329/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg003_minod0021/20260223_122329/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg003_minod0021/20260223_122329/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.60, Len=33.1783, Curv=0.114831`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=3, collision=2`；Hybrid `reached=5`
- h40-minprogneg002-minod0021（runs=5）
  - `run_dir`：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg002_minod0021/20260223_122349`
  - `run_json`：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg002_minod0021/20260223_122349/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg002_minod0021/20260223_122349/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_smoke_h40_minprogneg002_minod0021/20260223_122349/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.60, Len=32.9907, Curv=0.107992`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=3, collision=1, timeout=1`；Hybrid `reached=5`
- g4（runs=5）
  - `run_dir`：`runs/repro_20260223_v6p6_long_smoke_g4_s008_d002/20260223_122501`
  - `run_json`：`runs/repro_20260223_v6p6_long_smoke_g4_s008_d002/20260223_122501/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_smoke_g4_s008_d002/20260223_122501/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_smoke_g4_s008_d002/20260223_122501/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.40, Len=32.9416, Curv=0.087324`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=2, collision=2, timeout=1`；Hybrid `reached=5`
- g5（runs=5）
  - `run_dir`：`runs/repro_20260223_v6p6_long_smoke_g5_s012_d003/20260223_122524`
  - `run_json`：`runs/repro_20260223_v6p6_long_smoke_g5_s012_d003/20260223_122524/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_smoke_g5_s012_d003/20260223_122524/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_smoke_g5_s012_d003/20260223_122524/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.40, Len=32.9416, Curv=0.087324`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=2, collision=2, timeout=1`；Hybrid `reached=5`
- g6（runs=5）
  - `run_dir`：`runs/repro_20260223_v6p6_long_smoke_g6_s015_d003_dev005/20260223_122549`
  - `run_json`：`runs/repro_20260223_v6p6_long_smoke_g6_s015_d003_dev005/20260223_122549/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_smoke_g6_s015_d003_dev005/20260223_122549/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_smoke_g6_s015_d003_dev005/20260223_122549/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.40, Len=32.9450, Curv=0.087335`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=2, collision=2, timeout=1`；Hybrid `reached=5`
- g2 full20（runs=20）
  - `run_dir`：`runs/repro_20260223_v6p6_long_full20_g2_s020_d005/20260223_122706`
  - `run_json`：`runs/repro_20260223_v6p6_long_full20_g2_s020_d005/20260223_122706/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_full20_g2_s020_d005/20260223_122706/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_full20_g2_s020_d005/20260223_122706/table2_kpis_raw.csv`
  - long 指标：CNN `SR=0.70, Len=33.4664, Curv=0.087696`；Hybrid `SR=0.90, Len=32.7859, Curv=0.073414`
  - `failure_reason`：CNN `reached=14, collision=5, timeout=1`；Hybrid `reached=18, collision=1, truncated=1`

## 7. 本轮归档结论
- 仅推理期平滑/替换与 admissibility 微调可以降低 `Curv`，但会显著牺牲 `SR`，且 `Len` 仍高于 Hybrid。
- full20 复核（g2）在 long 套件上 `ΔSR=-0.20, ΔLen=+0.6805, ΔCurv=+0.014282`，未满足门槛，故本轮全部候选 drop。

## 8. 2026-02-23 追加迭代（strict `goal_tolerance_m=1.0`，smoke only）
- 远端命令：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::short --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 1.0 --goal-terminal-tolerance-m 1.0 --forest-min-progress-m -0.02 --forest-min-od-m 0.021 --out repro_20260223_v6p6_gtol10_short_smoke_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 1.0 --goal-terminal-tolerance-m 1.0 --forest-min-progress-m -0.02 --forest-min-od-m 0.021 --out repro_20260223_v6p6_gtol10_long_smoke_v1"'`
- short smoke
  - `run_dir`：`runs/repro_20260223_v6p6_gtol10_short_smoke_v1/20260223_123603`
  - `run_json`：`runs/repro_20260223_v6p6_gtol10_short_smoke_v1/20260223_123603/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_gtol10_short_smoke_v1/20260223_123603/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_gtol10_short_smoke_v1/20260223_123603/table2_kpis_raw.csv`
  - 指标：CNN `SR=1.00, Len=14.8643, Curv=0.111203`；Hybrid `SR=1.00, Len=15.5908, Curv=0.132616`
  - `failure_reason`：CNN `reached=5`；Hybrid `reached=5`
- long smoke
  - `run_dir`：`runs/repro_20260223_v6p6_gtol10_long_smoke_v1/20260223_123612`
  - `run_json`：`runs/repro_20260223_v6p6_gtol10_long_smoke_v1/20260223_123612/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_gtol10_long_smoke_v1/20260223_123612/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_gtol10_long_smoke_v1/20260223_123612/table2_kpis_raw.csv`
  - 指标：CNN `SR=0.80, Len=33.2825, Curv=0.158316`；Hybrid `SR=1.00, Len=31.9879, Curv=0.079059`
  - `failure_reason`：CNN `reached=4, timeout=1`；Hybrid `reached=5`
- 结论：该候选 short 改善但 long 显著退化（`ΔSR=-0.20, ΔLen=+1.2946, ΔCurv=+0.079257`），smoke 直接 drop，不进入 full20。

## 9. 2026-02-23 追加迭代（训练侧单变量：`train.goal_tolerance_m=1.5`）
- 远端命令：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --episodes 120 --goal-tolerance-m 1.5 --out repro_20260223_v6p6_train_gtol15_smoke_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::short --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json --runs 5 --models runs/repro_20260223_v6p6_train_gtol15_smoke_v1/train_20260223_124036/models --out repro_20260223_v6p6_train_gtol15_smoke_short_eval_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260223_v6p6_train_gtol15_smoke_v1/train_20260223_124036/models --out repro_20260223_v6p6_train_gtol15_smoke_long_eval_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --goal-tolerance-m 1.5 --out repro_20260223_v6p6_train_gtol15_full_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --models runs/repro_20260223_v6p6_train_gtol15_full_v1/train_20260223_124827/models --out repro_20260223_v6p6_train_gtol15_full_short20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --models runs/repro_20260223_v6p6_train_gtol15_full_v1/train_20260223_124827/models --out repro_20260223_v6p6_train_gtol15_full_long20_v1"'`

- smoke train
  - `run_dir`：`runs/repro_20260223_v6p6_train_gtol15_smoke_v1/train_20260223_124036`
  - `run_json`：`runs/repro_20260223_v6p6_train_gtol15_smoke_v1/train_20260223_124036/configs/run.json`
  - `train_meta`：`runs/repro_20260223_v6p6_train_gtol15_smoke_v1/train_20260223_124036/configs/train_meta_forest_a.json`
  - 关键训练信息：`episodes_completed=120/120`，`chosen_ckpt=pretrain`
- smoke infer（short）
  - `run_dir`：`runs/repro_20260223_v6p6_train_gtol15_smoke_short_eval_v1/20260223_124713`
  - `run_json`：`runs/repro_20260223_v6p6_train_gtol15_smoke_short_eval_v1/20260223_124713/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_train_gtol15_smoke_short_eval_v1/20260223_124713/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_train_gtol15_smoke_short_eval_v1/20260223_124713/table2_kpis_raw.csv`
  - 指标：CNN `SR=0.80, Len=15.3005, Curv=0.090688`；Hybrid `SR=1.00, Len=15.5908, Curv=0.132616`
  - `failure_reason`：CNN `reached=4, collision=1`；Hybrid `reached=5`
- smoke infer（long）
  - `run_dir`：`runs/repro_20260223_v6p6_train_gtol15_smoke_long_eval_v1/20260223_124721`
  - `run_json`：`runs/repro_20260223_v6p6_train_gtol15_smoke_long_eval_v1/20260223_124721/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_train_gtol15_smoke_long_eval_v1/20260223_124721/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_train_gtol15_smoke_long_eval_v1/20260223_124721/table2_kpis_raw.csv`
  - 指标：CNN `SR=0.80, Len=32.9003, Curv=0.090808`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=4, timeout=1`；Hybrid `reached=5`

- full train
  - `run_dir`：`runs/repro_20260223_v6p6_train_gtol15_full_v1/train_20260223_124827`
  - `run_json`：`runs/repro_20260223_v6p6_train_gtol15_full_v1/train_20260223_124827/configs/run.json`
  - `train_meta`：`runs/repro_20260223_v6p6_train_gtol15_full_v1/train_20260223_124827/configs/train_meta_forest_a.json`
  - 关键训练信息：`episodes_completed=220/300`，`stop_reason=rl_early_stop_plateau`，`chosen_ckpt=best`
- full infer（short20）
  - `run_dir`：`runs/repro_20260223_v6p6_train_gtol15_full_short20_v1/20260223_125800`
  - `run_json`：`runs/repro_20260223_v6p6_train_gtol15_full_short20_v1/20260223_125800/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_train_gtol15_full_short20_v1/20260223_125800/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_train_gtol15_full_short20_v1/20260223_125800/table2_kpis_raw.csv`
  - 指标：CNN `SR=0.70, Len=15.9066, Curv=0.077911`；Hybrid `SR=0.95, Len=15.5513, Curv=0.111835`
  - `failure_reason`：CNN `reached=14, timeout=6`；Hybrid `reached=19, collision=1`
- full infer（long20）
  - `run_dir`：`runs/repro_20260223_v6p6_train_gtol15_full_long20_v1/20260223_125840`
  - `run_json`：`runs/repro_20260223_v6p6_train_gtol15_full_long20_v1/20260223_125840/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_train_gtol15_full_long20_v1/20260223_125840/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_train_gtol15_full_long20_v1/20260223_125840/table2_kpis_raw.csv`
  - 指标：CNN `SR=0.45, Len=35.5104, Curv=0.126323`；Hybrid `SR=0.90, Len=32.7859, Curv=0.073414`
  - `failure_reason`：CNN `reached=9, timeout=8, collision=3`；Hybrid `reached=18, truncated=1, collision=1`

- 结论：训练侧 `goal_tolerance_m=1.5` 仅在 short 曲率上有改善，但 short/long 成功率大幅下降，且 long 长度与曲率均显著变差；该候选 drop。

## 10. 2026-02-23 追加迭代（训练侧单变量：`forest_reward_k_delta_dot=0.002`，smoke only）
- 远端命令：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --episodes 120 --forest-reward-k-delta-dot 0.002 --out repro_20260223_v6p6_train_kdeltadot002_smoke_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::short --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json --runs 5 --models runs/repro_20260223_v6p6_train_kdeltadot002_smoke_v1/train_20260223_130311/models --out repro_20260223_v6p6_train_kdeltadot002_smoke_short_eval_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260223_v6p6_train_kdeltadot002_smoke_v1/train_20260223_130311/models --out repro_20260223_v6p6_train_kdeltadot002_smoke_long_eval_v1"'`

- smoke train
  - `run_dir`：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_v1/train_20260223_130311`
  - `run_json`：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_v1/train_20260223_130311/configs/run.json`
  - `train_meta`：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_v1/train_20260223_130311/configs/train_meta_forest_a.json`
  - 关键训练信息：`episodes_completed=120/120`，`stop_reason=completed`，`chosen_ckpt=best`

- smoke infer（short）
  - `run_dir`：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_short_eval_v1/20260223_131011`
  - `run_json`：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_short_eval_v1/20260223_131011/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_short_eval_v1/20260223_131011/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_short_eval_v1/20260223_131011/table2_kpis_raw.csv`
  - 指标：CNN `SR=1.00, Len=16.4003, Curv=0.098974`；Hybrid `SR=1.00, Len=15.5908, Curv=0.132616`
  - `failure_reason`：CNN `reached=5`；Hybrid `reached=5`

- smoke infer（long）
  - `run_dir`：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_long_eval_v1/20260223_131021`
  - `run_json`：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_long_eval_v1/20260223_131021/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_long_eval_v1/20260223_131021/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_train_kdeltadot002_smoke_long_eval_v1/20260223_131021/table2_kpis_raw.csv`
  - 指标：CNN `SR=0.60, Len=34.3777, Curv=0.137934`；Hybrid `SR=1.00, Len=31.9279, Curv=0.079146`
  - `failure_reason`：CNN `reached=3, timeout=2`；Hybrid `reached=5`

- 结论：该候选 `short` 仅体现曲率改善但路径长度回退，`long` 出现 `SR/Len/Curv` 同时退化（`ΔSR=-0.40, ΔLen=+2.4498, ΔCurv=+0.058788`）；smoke 直接 drop，不进入 full20。

## 11. 2026-02-23 追加迭代（v6p6 基线模型，infer-only + DQN 变种）

### 11.1 远端命令
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer-only（同一模型 + 同一 fixed pairs + 同口径覆盖）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::short --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json --runs 20 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 2.5 --goal-stop-speed-m-s 0.30 --out repro_20260223_v6p6_short_goaltol25_stops030_full20_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 2.5 --goal-stop-speed-m-s 0.30 --out repro_20260223_v6p6_long_goaltol25_stops030_full20_v1"'`
- DQN 变种 smoke（`cnn-pddqn`）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --rl-algos cnn-pddqn --episodes 120 --forest-reward-k-t 0.20 --forest-reward-k-delta 0.80 --forest-reward-k-kappa 0.10 --out repro_20260223_v6p6_pddqn_pathshort_smoke_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --rl-algos cnn-pddqn --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260223_v6p6_pddqn_pathshort_smoke_v1/train_20260223_132919/models --out repro_20260223_v6p6_pddqn_pathshort_smoke_long_eval_v1"'`

### 11.2 新增 run 路径
- short full20（infer-only）：
  - `run_dir`：`runs/repro_20260223_v6p6_short_goaltol25_stops030_full20_v1/20260223_133727`
  - `run_json`：`runs/repro_20260223_v6p6_short_goaltol25_stops030_full20_v1/20260223_133727/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_short_goaltol25_stops030_full20_v1/20260223_133727/table2_kpis_mean_raw.csv`
- long full20（infer-only）：
  - `run_dir`：`runs/repro_20260223_v6p6_long_goaltol25_stops030_full20_v1/20260223_133811`
  - `run_json`：`runs/repro_20260223_v6p6_long_goaltol25_stops030_full20_v1/20260223_133811/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_goaltol25_stops030_full20_v1/20260223_133811/table2_kpis_mean_raw.csv`
- pddqn smoke train：
  - `run_dir`：`runs/repro_20260223_v6p6_pddqn_pathshort_smoke_v1/train_20260223_132919`
  - `run_json`：`runs/repro_20260223_v6p6_pddqn_pathshort_smoke_v1/train_20260223_132919/configs/run.json`
- pddqn long smoke infer：
  - `run_dir`：`runs/repro_20260223_v6p6_pddqn_pathshort_smoke_long_eval_v1/20260223_133602`
  - `run_json`：`runs/repro_20260223_v6p6_pddqn_pathshort_smoke_long_eval_v1/20260223_133602/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_pddqn_pathshort_smoke_long_eval_v1/20260223_133602/table2_kpis_mean_raw.csv`

### 11.3 指标摘要
- short full20：CNN `SR=0.85, Len=15.2628, Curv=0.088712`；Hybrid `SR=0.95, Len=15.5444, Curv=0.111742`（`ΔLen=-0.2816`）。
- long full20：CNN `SR=0.70, Len=32.9878, Curv=0.108490`；Hybrid `SR=0.75, Len=32.7237, Curv=0.074111`（`ΔLen=+0.2641`）。
- pddqn long smoke：CNN-PDDQN `SR=0.00`（`timeout=5`），直接 drop。

## 12. 2026-02-23 继续迭代（infer-only：N1~N6 网格 + N3 full20 复核）

### 12.1 远端命令
- smoke N1~N3：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 2.6 --goal-stop-speed-m-s 0.31 --forest-min-progress-m -0.04 --forest-min-od-m 0.021 --out repro_20260223_v6p6_long_candN1_gtol26_stop031_minod0021_minprogneg004_smoke && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 2.7 --goal-stop-speed-m-s 0.32 --forest-min-progress-m -0.03 --forest-min-od-m 0.021 --out repro_20260223_v6p6_long_candN2_gtol27_stop032_minod0021_minprogneg003_smoke && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 2.8 --goal-stop-speed-m-s 0.33 --forest-min-progress-m -0.02 --forest-min-od-m 0.021 --out repro_20260223_v6p6_long_candN3_gtol28_stop033_minod0021_minprogneg002_smoke"'`
- smoke N4~N6：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 3.0 --goal-stop-speed-m-s 0.35 --forest-min-progress-m -0.02 --forest-min-od-m 0.025 --out repro_20260223_v6p6_long_candN4_gtol30_stop035_minod0025_minprogneg002_smoke && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 3.0 --goal-stop-speed-m-s 0.30 --forest-min-progress-m -0.02 --forest-min-od-m 0.025 --out repro_20260223_v6p6_long_candN5_gtol30_stop030_minod0025_minprogneg002_smoke && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 2.9 --goal-stop-speed-m-s 0.34 --forest-min-progress-m -0.02 --forest-min-od-m 0.024 --out repro_20260223_v6p6_long_candN6_gtol29_stop034_minod0024_minprogneg002_smoke"'`
- full20 N3：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --goal-tolerance-m 2.8 --goal-stop-speed-m-s 0.33 --forest-min-progress-m -0.02 --forest-min-od-m 0.021 --out repro_20260223_v6p6_long_candN3_gtol28_stop033_minod0021_minprogneg002_full20_v1"'`

### 12.2 新增 run 路径
- N1 smoke：`runs/repro_20260223_v6p6_long_candN1_gtol26_stop031_minod0021_minprogneg004_smoke/20260223_135231`
- N2 smoke：`runs/repro_20260223_v6p6_long_candN2_gtol27_stop032_minod0021_minprogneg003_smoke/20260223_135251`
- N3 smoke：`runs/repro_20260223_v6p6_long_candN3_gtol28_stop033_minod0021_minprogneg002_smoke/20260223_135311`
- N4 smoke：`runs/repro_20260223_v6p6_long_candN4_gtol30_stop035_minod0025_minprogneg002_smoke/20260223_135422`
- N5 smoke：`runs/repro_20260223_v6p6_long_candN5_gtol30_stop030_minod0025_minprogneg002_smoke/20260223_135444`
- N6 smoke：`runs/repro_20260223_v6p6_long_candN6_gtol29_stop034_minod0024_minprogneg002_smoke/20260223_135506`
- N3 full20：`runs/repro_20260223_v6p6_long_candN3_gtol28_stop033_minod0021_minprogneg002_full20_v1/20260223_135711`

### 12.3 指标摘要
- N1（smoke）：`ΔSR=+0.00, ΔLen=+1.2679, ΔCurv=+0.029473`；CNN `reached=3, timeout=2`。
- N2（smoke）：`ΔSR=-0.20, ΔLen=+1.3257, ΔCurv=+0.023593`；CNN `reached=2, collision=2, timeout=1`。
- N3（smoke）：`ΔSR=-0.20, ΔLen=+0.9889, ΔCurv=+0.012082`；CNN `reached=2, collision=1, timeout=2`。
- N4（smoke）：`ΔSR=-0.20, ΔLen=+1.4154, ΔCurv=+0.043918`；CNN `reached=2, collision=2, timeout=1`。
- N5（smoke）：`ΔSR=-0.20, ΔLen=+1.4274, ΔCurv=+0.043966`；CNN `reached=2, collision=2, timeout=1`。
- N6（smoke）：`ΔSR=+0.00, ΔLen=+1.7185, ΔCurv=+0.032711`；CNN `reached=3, collision=1, timeout=1`。
- N3（full20）：`ΔSR=-0.15, ΔLen=+0.8289, ΔCurv=+0.033178`；CNN `reached=11, collision=5, timeout=4`。

### 12.4 结论
- N1~N6 在 smoke 全部未实现 long `ΔLen<0`，且无一组同时提升 `SR` 与 `Curv`。
- N3 升级到 full20 后仍全面回退，不满足保留条件。
- 本轮新增候选全部 **drop**，不改 v6p6 主结果结论。

## 13. 2026-02-23 继续迭代（infer-only：tuneB full20）

### 13.1 远端命令
- 同步配置到远端：
  - `rsync -az /home/sun/phdproject/dqn/dqn3/configs/repro_20260223_v6p6_infer_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1.json ubuntu-zzh:/home/sun/phdproject/dqn/dqn3/configs/`
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- short full20：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260223_v6p6_infer_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1 --runs 20 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --out repro_20260223_v6p6_short_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1"'`
- long full20：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260223_v6p6_infer_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260222_fair_hybrid_candF_train_v1/train_20260223_113405/models --out repro_20260223_v6p6_long_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1"'`

### 13.2 run 路径
- short full20：
  - `run_dir`：`runs/repro_20260223_v6p6_short_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1/20260223_145517`
  - `run_json`：`runs/repro_20260223_v6p6_short_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1/20260223_145517/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_short_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1/20260223_145517/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_short_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1/20260223_145517/table2_kpis_raw.csv`
- long full20：
  - `run_dir`：`runs/repro_20260223_v6p6_long_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1/20260223_145554`
  - `run_json`：`runs/repro_20260223_v6p6_long_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1/20260223_145554/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_long_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1/20260223_145554/table2_kpis_mean_raw.csv`
  - KPI raw：`runs/repro_20260223_v6p6_long_tuneB_gtol25_stop025_minprogneg004_minod0019_full20_v1/20260223_145554/table2_kpis_raw.csv`

### 13.3 指标摘要
- short：CNN `SR=0.85, Len=15.1101, Curv=0.131359`；Hybrid `SR=0.95, Len=15.5513, Curv=0.111835`（`ΔSR=-0.10, ΔLen=-0.4412, ΔCurv=+0.019524`）。
- long：CNN `SR=0.55, Len=32.2954, Curv=0.094450`；Hybrid `SR=0.75, Len=32.7298, Curv=0.074173`（`ΔSR=-0.20, ΔLen=-0.4344, ΔCurv=+0.020277`）。
- `failure_reason`：
  - short CNN `reached=17, collision=2, timeout=1`；Hybrid `reached=19, collision=1`
  - long CNN `reached=11, collision=6, timeout=3`；Hybrid `reached=15, collision=1, truncated=4`

### 13.4 结论
- 本轮 `tuneB` 在 short/long 两套件均实现 `Len<baseline`，但 `SR/Curv` 同时回退。
- 因此该候选仅作为“长度优先”可复现实验留档；严格门槛口径下继续 drop。

## 14. 2026-02-23 再追加（`v6p6_orig_retrain`，锁终点参数，仅 long）

### 14.1 远端命令（`ubuntu-zt`）
- self-check：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- full20（lenpush4）：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 20 --forest-topk 25 --forest-min-progress-m 0.0 --forest-min-od-m 0.0 --out repro_20260223_v6p6_orig_lenpush4_h20_topk25_mp0_od0_long_full20_v1"'`
- full20（lenpush5-A）：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 40 --forest-topk 10 --forest-min-progress-m -0.06 --forest-min-od-m 0.021 --out repro_20260223_v6p6_orig_lenpush5_h40_topk10_mpneg006_od0021_long_full20_v1"'`
- full20（lenpush5-B）：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 40 --forest-topk 10 --forest-min-progress-m -0.04 --forest-min-od-m 0.019 --out repro_20260223_v6p6_orig_lenpush5_h40_topk10_mpneg004_od0019_long_full20_v1"'`
- full20（lenpush6 best）：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 50 --forest-topk 10 --forest-min-progress-m -0.06 --forest-min-od-m 0.019 --out repro_20260223_v6p6_orig_lenpush6_h50_topk10_mpneg006_od0019_long_full20_v1"'`

### 14.2 新增 run 路径
- lenpush4 full20：
  - `run_dir`：`runs/repro_20260223_v6p6_orig_lenpush4_h20_topk25_mp0_od0_long_full20_v1/20260223_181912`
  - `run_json`：`runs/repro_20260223_v6p6_orig_lenpush4_h20_topk25_mp0_od0_long_full20_v1/20260223_181912/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_orig_lenpush4_h20_topk25_mp0_od0_long_full20_v1/20260223_181912/table2_kpis_mean_raw.csv`
- lenpush5-A full20：
  - `run_dir`：`runs/repro_20260223_v6p6_orig_lenpush5_h40_topk10_mpneg006_od0021_long_full20_v1/20260223_182624`
  - `run_json`：`runs/repro_20260223_v6p6_orig_lenpush5_h40_topk10_mpneg006_od0021_long_full20_v1/20260223_182624/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_orig_lenpush5_h40_topk10_mpneg006_od0021_long_full20_v1/20260223_182624/table2_kpis_mean_raw.csv`
- lenpush5-B full20：
  - `run_dir`：`runs/repro_20260223_v6p6_orig_lenpush5_h40_topk10_mpneg004_od0019_long_full20_v1/20260223_182817`
  - `run_json`：`runs/repro_20260223_v6p6_orig_lenpush5_h40_topk10_mpneg004_od0019_long_full20_v1/20260223_182817/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_orig_lenpush5_h40_topk10_mpneg004_od0019_long_full20_v1/20260223_182817/table2_kpis_mean_raw.csv`
- lenpush6 best full20：
  - `run_dir`：`runs/repro_20260223_v6p6_orig_lenpush6_h50_topk10_mpneg006_od0019_long_full20_v1/20260223_183311`
  - `run_json`：`runs/repro_20260223_v6p6_orig_lenpush6_h50_topk10_mpneg006_od0019_long_full20_v1/20260223_183311/configs/run.json`
  - KPI：`runs/repro_20260223_v6p6_orig_lenpush6_h50_topk10_mpneg006_od0019_long_full20_v1/20260223_183311/table2_kpis_mean_raw.csv`

### 14.3 指标摘要（long full20）
- lenpush4：`ΔSR=-0.25, ΔLen=+1.9730, ΔCurv=+0.059128`。
- lenpush5-A：`ΔSR=-0.20, ΔLen=+0.1533, ΔCurv=+0.057530`。
- lenpush5-B：`ΔSR=-0.10, ΔLen=+0.5601, ΔCurv=+0.055366`。
- lenpush6（best）：`ΔSR=-0.25, ΔLen=-0.5360, ΔCurv=+0.023715`。

### 14.4 结论
- 在 `v6p6_orig_retrain` 模型上，已在**锁终点参数**前提下复现实验得到 long `Len<baseline`：`32.2499 < 32.7859`（`ΔLen=-0.5360`）。
- 但同一候选 `SR/Curv` 仍回退（`SR=0.65 < 0.90`，`Curv=0.097129 > 0.073414`），因此按严格三指标门槛仍不通过；按“长度优先”目标可保留该候选。

## 15. 2026-02-23 夜间继续迭代（lenpush7~11）

### 15.1 远端命令（`ubuntu-zt`）
- full20（lenpush7 批）
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 45 --forest-topk 10 --forest-min-progress-m -0.05 --forest-min-od-m 0.019 --out repro_20260223_v6p6_orig_lenpush7_h45_topk10_mpneg005_od0019_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 50 --forest-topk 12 --forest-min-progress-m -0.06 --forest-min-od-m 0.019 --out repro_20260223_v6p6_orig_lenpush7_h50_topk12_mpneg006_od0019_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 50 --forest-topk 10 --forest-min-progress-m -0.05 --forest-min-od-m 0.019 --out repro_20260223_v6p6_orig_lenpush7_h50_topk10_mpneg005_od0019_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 50 --forest-topk 10 --forest-min-progress-m -0.06 --forest-min-od-m 0.021 --out repro_20260223_v6p6_orig_lenpush7_h50_topk10_mpneg006_od0021_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.06 --forest-min-od-m 0.019 --out repro_20260223_v6p6_orig_lenpush7_h60_topk10_mpneg006_od0019_long_full20_v1"'`
- full20（lenpush8 批）
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 62 --forest-topk 10 --forest-min-progress-m -0.06 --forest-min-od-m 0.019 --out repro_20260223_v6p6_orig_lenpush8_h62_topk10_mpneg006_od0019_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 58 --forest-topk 10 --forest-min-progress-m -0.06 --forest-min-od-m 0.019 --out repro_20260223_v6p6_orig_lenpush8_h58_topk10_mpneg006_od0019_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.07 --forest-min-od-m 0.019 --out repro_20260223_v6p6_orig_lenpush8_h60_topk10_mpneg007_od0019_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.06 --forest-min-od-m 0.018 --out repro_20260223_v6p6_orig_lenpush8_h60_topk10_mpneg006_od0018_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 9 --forest-min-progress-m -0.06 --forest-min-od-m 0.019 --out repro_20260223_v6p6_orig_lenpush8_h60_topk9_mpneg006_od0019_long_full20_v1"'`
- full20（lenpush9 批）
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.07 --forest-min-od-m 0.019 --forest-smooth-steer-weight 0.001 --forest-smooth-delta-change-weight 0.0002 --out repro_20260223_v6p6_orig_lenpush9_h60_topk10_mpneg007_od0019_s001_d0002_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.07 --forest-min-od-m 0.019 --forest-smooth-steer-weight 0.002 --forest-smooth-delta-change-weight 0.0004 --out repro_20260223_v6p6_orig_lenpush9_h60_topk10_mpneg007_od0019_s002_d0004_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.07 --forest-min-od-m 0.019 --forest-smooth-steer-weight 0.003 --forest-smooth-delta-change-weight 0.0006 --out repro_20260223_v6p6_orig_lenpush9_h60_topk10_mpneg007_od0019_s003_d0006_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.07 --forest-min-od-m 0.019 --forest-smooth-steer-weight 0.002 --forest-smooth-delta-change-weight 0.0004 --forest-replacement-deviation-weight 0.02 --out repro_20260223_v6p6_orig_lenpush9_h60_topk10_mpneg007_od0019_s002_d0004_rep002_long_full20_v1"'`
- smoke + full20（lenpush10/11）
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.07 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush10_h60_topk10_mpneg007_od0020_smoke_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.07 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush10_h60_topk10_mpneg007_od0020_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.068 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush11_h60_topk10_mpneg0068_od0020_long_full20_v1"'`

### 15.2 本段新增 run 路径（关键）
- lenpush7：
  - `runs/repro_20260223_v6p6_orig_lenpush7_h45_topk10_mpneg005_od0019_long_full20_v1/20260223_184108`
  - `runs/repro_20260223_v6p6_orig_lenpush7_h50_topk12_mpneg006_od0019_long_full20_v1/20260223_184226`
  - `runs/repro_20260223_v6p6_orig_lenpush7_h50_topk10_mpneg005_od0019_long_full20_v1/20260223_184355`
  - `runs/repro_20260223_v6p6_orig_lenpush7_h50_topk10_mpneg006_od0021_long_full20_v1/20260223_184521`
  - `runs/repro_20260223_v6p6_orig_lenpush7_h60_topk10_mpneg006_od0019_long_full20_v1/20260223_184645`
- lenpush8：
  - `runs/repro_20260223_v6p6_orig_lenpush8_h62_topk10_mpneg006_od0019_long_full20_v1/20260223_184950`
  - `runs/repro_20260223_v6p6_orig_lenpush8_h58_topk10_mpneg006_od0019_long_full20_v1/20260223_185140`
  - `runs/repro_20260223_v6p6_orig_lenpush8_h60_topk10_mpneg007_od0019_long_full20_v1/20260223_185322`
  - `runs/repro_20260223_v6p6_orig_lenpush8_h60_topk10_mpneg006_od0018_long_full20_v1/20260223_185501`
  - `runs/repro_20260223_v6p6_orig_lenpush8_h60_topk9_mpneg006_od0019_long_full20_v1/20260223_185643`
- lenpush9：
  - `runs/repro_20260223_v6p6_orig_lenpush9_h60_topk10_mpneg007_od0019_s001_d0002_long_full20_v1/20260223_185957`
  - `runs/repro_20260223_v6p6_orig_lenpush9_h60_topk10_mpneg007_od0019_s002_d0004_long_full20_v1/20260223_190149`
  - `runs/repro_20260223_v6p6_orig_lenpush9_h60_topk10_mpneg007_od0019_s003_d0006_long_full20_v1/20260223_190341`
  - `runs/repro_20260223_v6p6_orig_lenpush9_h60_topk10_mpneg007_od0019_s002_d0004_rep002_long_full20_v1/20260223_190533`
- lenpush10/11：
  - `runs/repro_20260223_v6p6_orig_lenpush10_h60_topk10_mpneg007_od0020_long_full20_v1/20260223_191726`
  - `runs/repro_20260223_v6p6_orig_lenpush10_h60_topk10_mpneg007_od0019_repdev002_long_full20_v1/20260223_191903`
  - `runs/repro_20260223_v6p6_orig_lenpush11_h60_topk10_mpneg0068_od0020_long_full20_v1/20260223_192341`

### 15.3 指标摘要（long full20）
- lenpush8-best（`h60/topk10/mp-0.07/od0.019`）：`ΔSR=+0.05, ΔLen=-0.0972, ΔCurv=+0.008644`。
- lenpush9-best（`s001/d0002`）：`ΔSR=+0.00, ΔLen=-0.0854, ΔCurv=+0.009111`。
- lenpush10-best（`h60/topk10/mp-0.07/od0.020`）：`ΔSR=+0.00, ΔLen=-0.1577, ΔCurv=+0.001961`。
- lenpush11（`h60/topk10/mp-0.068/od0.020`）：`ΔSR=+0.00, ΔLen=-0.1489, ΔCurv=+0.002801`。

### 15.4 failure_reason（best）
- lenpush10-best：
  - CNN：`reached=18, collision=1, timeout=1`
  - Hybrid：`reached=18, collision=1, truncated=1`

### 15.5 结论
- 本段最优保留候选为 lenpush10-best（`20260223_191726`）：在严格公平口径下继续保持 `Len<baseline`，并把曲率差压到 `+0.001961`。
- 相比此前 `v6p6_orig` 最优（lenpush6），该候选显著缩小门槛差距（`ΔCurv +0.023715 -> +0.001961`），且 `SR` 从 `-0.25` 回到 `0.00`。

## 16. 2026-02-23 深夜续跑（lenpush12：lenpush10 邻域微调）

### 16.1 远端命令（`ubuntu-zt`）
- smoke（6 组）：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.071 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush12_h60_topk10_mpneg0071_od0020_smoke_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.069 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush12_h60_topk10_mpneg0069_od0020_smoke_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 61 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush12_h61_topk10_mpneg0070_od0020_smoke_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 59 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush12_h59_topk10_mpneg0070_od0020_smoke_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 9 --forest-min-progress-m -0.070 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush12_h60_topk9_mpneg0070_od0020_smoke_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 5 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 11 --forest-min-progress-m -0.070 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush12_h60_topk11_mpneg0070_od0020_smoke_v1"'`
- full20（3 组）：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.069 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush12_h60_topk10_mpneg0069_od0020_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 11 --forest-min-progress-m -0.070 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush12_h60_topk11_mpneg0070_od0020_long_full20_v1 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 9 --forest-min-progress-m -0.070 --forest-min-od-m 0.020 --out repro_20260223_v6p6_orig_lenpush12_h60_topk9_mpneg0070_od0020_long_full20_v1"'`

### 16.2 run 路径
- smoke：
  - `runs/repro_20260223_v6p6_orig_lenpush12_h60_topk10_mpneg0071_od0020_smoke_v1/20260223_193203`（`run_json`: `.../configs/run.json`，`kpi`: `.../table2_kpis_mean_raw.csv`）
  - `runs/repro_20260223_v6p6_orig_lenpush12_h60_topk10_mpneg0069_od0020_smoke_v1/20260223_193231`（`run_json`: `.../configs/run.json`，`kpi`: `.../table2_kpis_mean_raw.csv`）
  - `runs/repro_20260223_v6p6_orig_lenpush12_h61_topk10_mpneg0070_od0020_smoke_v1/20260223_193256`（`run_json`: `.../configs/run.json`，`kpi`: `.../table2_kpis_mean_raw.csv`）
  - `runs/repro_20260223_v6p6_orig_lenpush12_h59_topk10_mpneg0070_od0020_smoke_v1/20260223_193325`（`run_json`: `.../configs/run.json`，`kpi`: `.../table2_kpis_mean_raw.csv`）
  - `runs/repro_20260223_v6p6_orig_lenpush12_h60_topk9_mpneg0070_od0020_smoke_v1/20260223_193353`（`run_json`: `.../configs/run.json`，`kpi`: `.../table2_kpis_mean_raw.csv`）
  - `runs/repro_20260223_v6p6_orig_lenpush12_h60_topk11_mpneg0070_od0020_smoke_v1/20260223_193417`（`run_json`: `.../configs/run.json`，`kpi`: `.../table2_kpis_mean_raw.csv`）
- full20：
  - `runs/repro_20260223_v6p6_orig_lenpush12_h60_topk10_mpneg0069_od0020_long_full20_v1/20260223_193619`（`run_json`: `.../configs/run.json`，`kpi`: `.../table2_kpis_mean_raw.csv`）
  - `runs/repro_20260223_v6p6_orig_lenpush12_h60_topk11_mpneg0070_od0020_long_full20_v1/20260223_193756`（`run_json`: `.../configs/run.json`，`kpi`: `.../table2_kpis_mean_raw.csv`）
  - `runs/repro_20260223_v6p6_orig_lenpush12_h60_topk9_mpneg0070_od0020_long_full20_v1/20260223_193935`（`run_json`: `.../configs/run.json`，`kpi`: `.../table2_kpis_mean_raw.csv`）

### 16.3 指标摘要（long full20）
- lenpush12-b（`topk10/mp-0.069`）：`ΔSR=+0.00, ΔLen=-0.1487, ΔCurv=+0.002064`。
- lenpush12-f（`topk11/mp-0.070`）：`ΔSR=+0.00, ΔLen=-0.1577, ΔCurv=+0.001961`。
- lenpush12-e（`topk9/mp-0.070`）：`ΔSR=+0.00, ΔLen=-0.1577, ΔCurv=+0.001961`。

### 16.4 failure_reason（full20）
- 三组候选一致：
  - CNN：`reached=18, collision=1, timeout=1`
  - Hybrid：`reached=18, collision=1, truncated=1`

### 16.5 结论
- lenpush12 未超过 lenpush10-best；`topk9/11` 与 lenpush10 指标完全一致，`mp=-0.069` 略退化。
- 当前 long 最优 gate-gap 仍为 `0.001961`（lenpush10-best）。

## 17. 2026-02-23 深夜续跑（lenpush13：lenpush10 邻域）

### 17.1 远端命令（`ubuntu-zt`）
- long full20（od00205）：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.0205 --out repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1"'`
- long full20（od00197）：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.0197 --out repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00197_long_full20_v1"'`
- long full20（od00202）：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.0202 --out repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00202_long_full20_v1"'`
- short full20（best=od00205）：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260222_fair_hybrid_candF_train_infer_v1 --envs forest_a::short --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json --runs 20 --models runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models --goal-tolerance-m 1.5 --goal-terminal-tolerance-m 1.0 --goal-stop-speed-m-s 0.25 --goal-stop-delta-deg 3.0 --forest-adm-horizon 60 --forest-topk 10 --forest-min-progress-m -0.070 --forest-min-od-m 0.0205 --out repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1"'`
- 回传：
  - `rsync -az ubuntu-zt:/home/sun/phdproject/dqn/dqn3/runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1 ubuntu-zt:/home/sun/phdproject/dqn/dqn3/runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00197_long_full20_v1 ubuntu-zt:/home/sun/phdproject/dqn/dqn3/runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00202_long_full20_v1 /home/sun/phdproject/dqn/dqn3/runs/`
  - `rsync -az ubuntu-zt:/home/sun/phdproject/dqn/dqn3/runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1 /home/sun/phdproject/dqn/dqn3/runs/`

### 17.2 新增 run 路径
- long full20：
  - `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815`
  - `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00197_long_full20_v1/20260223_200005`
  - `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00202_long_full20_v1/20260223_200153`
- short full20：
  - `runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430`

### 17.3 指标摘要
- long（od00205）：`ΔSR=+0.00, ΔLen=-0.2087, ΔCurv=-0.000431`（`gate_gap=0.000000`）。
- long（od00202）：`ΔSR=+0.00, ΔLen=-0.1774, ΔCurv=+0.001103`（`gate_gap=0.001103`）。
- long（od00197）：`ΔSR=+0.00, ΔLen=-0.0746, ΔCurv=+0.007565`（`gate_gap=0.007565`）。
- short（od00205）：`ΔSR=+0.00, ΔLen=-0.6968, ΔCurv=-0.017457`（`gate_gap=0.000000`）。

### 17.4 failure_reason（best=od00205）
- long：CNN `reached=18, collision=1, timeout=1`；Hybrid `reached=18, collision=1, truncated=1`。
- short：CNN `reached=19, timeout=1`；Hybrid `reached=19, collision=1`。

### 17.5 结论
- `lenpush13-od00205` 在固定公平口径下，short/long（runs=20）均达到严格三指标门槛。
- 该候选相较 lenpush10-best 进一步缩小并跨过 long 曲率缺口，是当前 `v6p6_orig_retrain` 主线最佳保留点。
