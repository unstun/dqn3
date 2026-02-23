# v6p7 runs 追溯

## 1. 归档对象
- 候选：`lenpush13-od00205`
- 模型：`runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`

## 2. 远端执行命令（SSH-first）
- long full20：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1 --envs forest_a::long --rand-pairs-json configs/repro_20260210_forest_a_pairs_long20_v1.json --runs 20"'`
- short full20：
  - `ssh ubuntu-zt 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1 --envs forest_a::short --rand-pairs-json configs/repro_20260210_forest_a_pairs_short20_v1.json --runs 20"'`

## 3. run 路径
- long run_dir：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815`
- long run_json：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815/configs/run.json`
- long KPI：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815/table2_kpis_mean_raw.csv`

- short run_dir：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430`
- short run_json：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430/configs/run.json`
- short KPI：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430/table2_kpis_mean_raw.csv`

## 4. 结果摘要
- long：`dSR=+0.00, dLen=-0.2087, dCurv=-0.000431`，`gate_gap=0.0`
- short：`dSR=+0.00, dLen=-0.6968, dCurv=-0.017457`，`gate_gap=0.0`

## 5. failure_reason（best）
- long：CNN `reached=18, collision=1, timeout=1`；Hybrid `reached=18, collision=1, truncated=1`
- short：CNN `reached=19, timeout=1`；Hybrid `reached=19, collision=1`
