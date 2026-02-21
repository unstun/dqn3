# v6p3 runs 追溯

## 1. 本轮命令
- self-check（已执行并通过）：
  - `conda run -n ros2py310 python train.py --profile v6p3 --self-check`
  - `conda run -n ros2py310 python infer.py --profile v6p3 --self-check`
- smoke（已执行）：
  - `conda run -n ros2py310 python train.py --profile v6p3 --episodes 120 --out v6p3_smoke120`
  - `conda run -n ros2py310 python infer.py --profile v6p3 --models runs/v6p3_smoke120/train_20260219_041557/models --runs 3 --out v6p3_smoke120`
- full（待执行）：
  - `conda run -n ros2py310 python train.py --profile v6p3 --episodes 300 --out v6p3_full300`
  - `conda run -n ros2py310 python infer.py --profile v6p3 --models v6p3_full300 --runs 20 --out v6p3_full300`

## 2. run 路径登记
- train `run_dir`：`runs/v6p3_smoke120/train_20260219_041557`
- infer `run_dir`：`runs/v6p3_smoke120/train_20260219_041557/infer/20260219_043629`
- train `run.json`：`runs/v6p3_smoke120/train_20260219_041557/configs/run.json`
- infer `run.json`：`runs/v6p3_smoke120/train_20260219_041557/infer/20260219_043629/configs/run.json`
- KPI（均值）：`runs/v6p3_smoke120/train_20260219_041557/infer/20260219_043629/table2_kpis_mean_raw.csv`
- KPI（逐回合）：`runs/v6p3_smoke120/train_20260219_041557/infer/20260219_043629/table2_kpis_raw.csv`
- 训练元信息：`runs/v6p3_smoke120/train_20260219_041557/configs/train_meta_forest_a.json`

## 3. 结果登记
- self-check：
  - `train.py --profile v6p3 --self-check`：通过（CUDA 设备可用）
  - `infer.py --profile v6p3 --self-check`：通过（CUDA 架构校验通过）
- smoke（short/mid/long 合并）：
  - `CNN-DDQN`：`success_rate=0.778`（`reached=7, collision=2`）
  - `Hybrid A*-MPC`：`success_rate=1.000`（`reached=9`）
- 分套件关键 SR：
  - short：`CNN-DDQN=1.000, Hybrid A*-MPC=1.000`
  - mid：`CNN-DDQN=0.333, Hybrid A*-MPC=1.000`
  - long：`CNN-DDQN=1.000, Hybrid A*-MPC=1.000`
- full：
  - `N/A`（待运行）

## 4. 备注
- 本版本只保留 `cnn-ddqn` 与 `Hybrid A*-MPC` 对比口径。
- 每次执行 train/infer 后，必须同步回填本文件与 `RESULTS.md`。
- 训练阶段 `training_eval.xlsx` 因环境缺少 `openpyxl` 未写出，但 `training_eval.csv` 已正常生成。

## 5. 2026-02-20 SSH-first 硬核时序续跑

### 5.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- iter0（profile 原始参数）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1 --models runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810/models"'`
- iter1（单变量：`forest_reward_k_jerk_delta_dot 0.08 -> 0.04`）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1 --models runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744/models"'`

### 5.2 已同步本地 run 路径
- iter0 train：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810`
- iter0 infer：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810/infer/20260220_114613`
- iter1 train：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744`
- iter1 infer：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744/infer/20260220_115546`

### 5.3 KPI 与门槛结果（short/long）
- iter0 KPI：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810/infer/20260220_114613/table2_kpis_mean_raw.csv`
  - short：`ΔSR=-0.333, ΔLen=+4.4328, ΔTime=+1.8833`（❌/❌/❌）
  - long：`ΔSR=-0.333, ΔLen=+16.5331, ΔTime=+11.9583`（❌/❌/❌）
- iter1 KPI：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744/infer/20260220_115546/table2_kpis_mean_raw.csv`
  - short：`ΔSR=-0.667, ΔLen=+20.2909, ΔTime=+12.1833`（❌/❌/❌）
  - long：`ΔSR=-0.333, ΔLen=+26.3401, ΔTime=+15.9833`（❌/❌/❌）

## 6. 2026-02-20 SSH-first 单模块 smoke（runs=5，short/mid/long）

### 6.1 远端命令（`ubuntu-zzh`）
- iter2（dueling）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_dueling_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_dueling_v1 --models runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501/models"'`
- iter3（aux-admissibility）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/models"'`
- iter4（继承 iter3 profile + argv 覆盖 `forest_reward_k_t`）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1 --forest-reward-k-t 0.20 --out hardcore_smoke_v6p3_temporal_auxadm_kt020_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246/models --out hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval"'`
- iter5（单变量：`cnn_control_lstm false -> true`）：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_lstm_v1"'`
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_lstm_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835/models --out hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval"'`

### 6.2 已同步本地 run 路径
- iter2：
  - train：`runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501`
  - infer：`runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449`
  - train run.json：`runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501/configs/run.json`
  - infer run.json：`runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449/configs/run.json`
  - kpi：`runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449/table2_kpis_mean_raw.csv`
- iter3：
  - train：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124`
  - infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928`
  - train run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/configs/run.json`
  - infer run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928/configs/run.json`
  - kpi：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928/table2_kpis_mean_raw.csv`
- iter4：
  - train：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246`
  - infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012`
  - train run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246/configs/run.json`
  - infer run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012/configs/run.json`
  - kpi：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012/table2_kpis_mean_raw.csv`
- iter5：
  - train：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835`
  - infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643`
  - train run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835/configs/run.json`
  - infer run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643/configs/run.json`
  - kpi：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643/table2_kpis_mean_raw.csv`

### 6.3 结果登记（keep/drop）
- iter2-dueling：`drop`
  - short：`ΔSR=-0.200, ΔLen=-0.1107, ΔTime=+1.9875`
  - mid：`ΔSR=-0.600, ΔLen=+11.0572, ΔTime=+10.7050`
  - long：`ΔSR=-0.400, ΔLen=+13.5322, ΔTime=+19.5300`
  - failure_reason：short `reached=4, timeout=1`；mid `reached=2, timeout=3`；long `reached=3, timeout=2`
- iter3-auxadm：`drop`
  - short：`ΔSR=-0.200, ΔLen=+5.4263, ΔTime=+3.5500`
  - mid：`ΔSR=+0.000, ΔLen=+9.5675, ΔTime=+6.9900`
  - long：`ΔSR=+0.000, ΔLen=+17.4513, ΔTime=+12.0300`
  - failure_reason：short `reached=4, collision=1`；mid `reached=5`；long `reached=5`
- iter4-kt020：`drop`
  - short：`ΔSR=-0.400, ΔLen=+3.1446, ΔTime=+2.4667`
  - mid：`ΔSR=-0.200, ΔLen=+12.1114, ΔTime=+7.5925`
  - long：`ΔSR=+0.000, ΔLen=+21.4181, ΔTime=+11.7500`
  - failure_reason：short `reached=3, collision=1, timeout=1`；mid `reached=4, timeout=1`；long `reached=5`
- iter5-lstm：`drop`
  - short：`ΔSR=-0.200, ΔLen=+6.8288, ΔTime=+6.9750`
  - mid：`ΔSR=-0.600, ΔLen=+23.7504, ΔTime=+11.9300`
  - long：`ΔSR=+0.000, ΔLen=+28.1549, ΔTime=+16.4400`
  - failure_reason：short `reached=4, collision=1`；mid `reached=2, collision=1, timeout=2`；long `reached=5`

## 7. 2026-02-20 SSH-first 单变量 iter14（runs=5，short/mid/long）

### 7.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756/models"'`

### 7.2 已同步本地 run 路径
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/table2_kpis_mean_raw.csv`

### 7.3 结果登记（keep/drop）
- iter14-kdelta16：`drop`
  - short：`ΔSR=-0.200, ΔLen=-1.0105, ΔTime=-0.6375, ΔCurv=+0.050395`
  - mid：`ΔSR=+0.000, ΔLen=+0.0473, ΔTime=+0.2200, ΔCurv=+0.058223`
  - long：`ΔSR=-0.200, ΔLen=+1.8267, ΔTime=+1.5925, ΔCurv=+0.099700`
  - failure_reason（CNN-DDQN）：short `reached=4, timeout=1`；mid `reached=5`；long `reached=4, timeout=1`

## 8. 2026-02-20 SSH-first 单变量 iter15（infer-only，runs=5，short/mid/long）

### 8.1 远端命令（`ubuntu-zzh`）
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_infer_kjerkdot002_minprog0_v1"'`

### 8.2 已同步本地 run 路径
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/table2_kpis_mean_raw.csv`

### 8.3 结果登记（keep/drop）
- iter15-minprog0：`drop`
  - short：`ΔSR=-0.200, ΔLen=-1.2912, ΔTime=-0.2000, ΔCurv=-0.001931`
  - mid：`ΔSR=+0.000, ΔLen=+1.6601, ΔTime=+2.1100, ΔCurv=+0.049692`
  - long：`ΔSR=-0.200, ΔLen=+0.5252, ΔTime=+0.8300, ΔCurv=+0.063114`
  - failure_reason（CNN-DDQN）：short `reached=4, collision=1`；mid `reached=5`；long `reached=4, timeout=1`

## 9. 2026-02-20 SSH-first 单变量 iter16（train+infer，runs=5，short/mid/long）

### 9.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/models"'`

### 9.2 已同步本地 run 路径
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/table2_kpis_mean_raw.csv`

### 9.3 结果登记（keep/drop）
- iter16-perbeta18000：`drop`
  - short：`ΔSR=-0.200, ΔLen=-1.1226, ΔTime=-0.6875, ΔCurv=+0.034446`
  - mid：`ΔSR=-0.200, ΔLen=+1.3755, ΔTime=+4.0300, ΔCurv=+0.069245`
  - long：`ΔSR=+0.000, ΔLen=+1.7113, ΔTime=+5.4100, ΔCurv=+0.096009`
  - failure_reason（CNN-DDQN）：short `reached=4, collision=1`；mid `reached=4, collision=1`；long `reached=5`

## 10. 2026-02-20 SSH-first 单变量 iter17（train+infer，runs=5，short/mid/long）

### 10.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/models"'`

### 10.2 已同步本地 run 路径
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/table2_kpis_mean_raw.csv`

### 10.3 结果登记（keep/drop）
- iter17-perepsdemo2：`drop`
  - short：`ΔSR=-0.200, ΔLen=-1.0835, ΔTime=-0.6625, ΔCurv=+0.022110`
  - mid：`ΔSR=-0.200, ΔLen=+0.3474, ΔTime=+0.4675, ΔCurv=+0.042381`
  - long：`ΔSR=-0.400, ΔLen=+3.4743, ΔTime=+7.3800, ΔCurv=+0.123238`
  - failure_reason（CNN-DDQN）：short `reached=4, timeout=1`；mid `reached=4, timeout=1`；long `reached=3, timeout=2`

## 11. 2026-02-20 SSH-first 单变量 iter18（train+infer，runs=5，short/mid/long）

### 11.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/models"'`

### 11.2 已同步本地 run 路径
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/table2_kpis_mean_raw.csv`

### 11.3 结果登记（keep/drop）
- iter18-peralpha030：`drop`
  - short：`ΔSR=+0.000, ΔLen=+2.2200, ΔTime=+8.1300, ΔCurv=+0.163429`
  - mid：`ΔSR=-0.200, ΔLen=+3.1837, ΔTime=+6.6050, ΔCurv=+0.112781`
  - long：`ΔSR=+0.000, ΔLen=+2.0088, ΔTime=+1.7900, ΔCurv=+0.140018`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=4, collision=1`；long `reached=5`

## 12. 2026-02-20 SSH-first 单变量 iter19（train+infer，runs=5，short/mid/long）

### 12.1 远端命令（`ubuntu-zzh`）
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/models --out hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval"'`

### 12.2 已同步本地 run 路径
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/table2_kpis_mean_raw.csv`

### 12.3 结果登记（keep/drop）
- iter19-demolambda6：`drop`
  - short：`ΔSR=-0.400, ΔLen=-2.1082, ΔTime=-1.0833, ΔCurv=-0.033810`
  - mid：`ΔSR=-0.200, ΔLen=-0.1574, ΔTime=+2.0050, ΔCurv=+0.053324`
  - long：`ΔSR=-0.400, ΔLen=+0.8991, ΔTime=+2.3133, ΔCurv=+0.064787`
  - failure_reason（CNN-DDQN）：short `reached=3, timeout=2`；mid `reached=4, timeout=1`；long `reached=3, timeout=2`

## 13. 2026-02-20 SSH-first 单变量 iter20（train+infer，runs=5，short/mid/long）

### 13.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/models --out hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval"'`

### 13.2 已同步本地 run 路径
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/table2_kpis_mean_raw.csv`

### 13.3 结果登记（keep/drop）
- iter20-nstep3：`drop`
  - short：`ΔSR=-0.200, ΔLen=+3.4283, ΔTime=+4.6250, ΔCurv=+0.094259`
  - mid：`ΔSR=-0.400, ΔLen=+1.8184, ΔTime=+3.7633, ΔCurv=+0.072498`
  - long：`ΔSR=-0.800, ΔLen=+2.9520, ΔTime=+3.8800, ΔCurv=+0.082539`
  - failure_reason（CNN-DDQN）：short `reached=4, timeout=1`；mid `reached=3, timeout=2`；long `reached=1, timeout=4`

## 14. 2026-02-20 SSH-first 单变量 iter21（train+infer，runs=5，short/mid/long）

### 14.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta9000_v1"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta9000_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539/models --out hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval"'`

### 14.2 已同步本地 run 路径
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/table2_kpis_mean_raw.csv`

### 14.3 结果登记（keep/drop）
- iter21-perbeta9000：`drop`
  - short：`ΔSR=-0.400, ΔLen=-2.3091, ΔTime=-1.1833, ΔCurv=+0.011402`
  - mid：`ΔSR=-0.200, ΔLen=+2.4022, ΔTime=+10.0050, ΔCurv=+0.068140`
  - long：`ΔSR=-0.600, ΔLen=+2.7409, ΔTime=+1.9800, ΔCurv=+0.127167`
  - failure_reason（CNN-DDQN）：short `reached=3, timeout=2`；mid `reached=4, timeout=1`；long `reached=2, timeout=3`

## 15. 2026-02-20 SSH-first 单变量 iter22（infer-only，runs=5，short/mid/long）

### 15.1 远端命令（`ubuntu-zzh`）
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_infer_kjerkdot002_minprog0005_v1"'`

### 15.2 已同步本地 run 路径
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/table2_kpis_mean_raw.csv`

### 15.3 结果登记（keep/drop）
- iter22-minprog0005：`drop`
  - short：`ΔSR=-0.200, ΔLen=-1.2912, ΔTime=-0.2000, ΔCurv=-0.001931`
  - mid：`ΔSR=+0.000, ΔLen=+1.6660, ΔTime=+2.0900, ΔCurv=+0.049762`
  - long：`ΔSR=-0.200, ΔLen=+0.6902, ΔTime=+0.8800, ΔCurv=+0.064975`
  - failure_reason（CNN-DDQN）：short `reached=4, collision=1`；mid `reached=5`；long `reached=4, timeout=1`

## 16. 2026-02-20 SSH-first 单变量 iter23（infer-only，runs=5，short/mid/long）

### 16.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1"'`

### 16.2 已同步本地 run 路径
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/table2_kpis_mean_raw.csv`

### 16.3 结果登记（keep/drop）
- iter23-stop5：`drop`
  - short：`ΔSR=-0.200, ΔLen=-2.1582, ΔTime=-1.0375, ΔCurv=-0.017899`
  - mid：`ΔSR=+0.000, ΔLen=-0.6153, ΔTime=+0.6300, ΔCurv=+0.070544`
  - long：`ΔSR=+0.000, ΔLen=-0.5872, ΔTime=+0.0800, ΔCurv=+0.007390`
  - failure_reason（CNN-DDQN）：short `reached=4, timeout=1`；mid `reached=5`；long `reached=5`
  - 对照结论：与父 profile `repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_v1` 结果完全一致。

## 17. 2026-02-20 SSH-first 单变量 iter24（train+infer，runs=5，short/mid/long）

### 17.1 远端命令（`ubuntu-zzh`）
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --forest-reward-k-delta 1.4 --out hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/models --out hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval"'`

### 17.2 已同步本地 run 路径
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/table2_kpis_mean_raw.csv`

### 17.3 结果登记（keep/drop）
- iter24-kdelta14：`drop`
  - short：`ΔSR=+0.000, ΔLen=-1.0569, ΔTime=-0.3900, ΔCurv=+0.016018`
  - mid：`ΔSR=-0.200, ΔLen=+0.3507, ΔTime=+0.2300, ΔCurv=+0.021342`
  - long：`ΔSR=-0.200, ΔLen=-0.1226, ΔTime=+0.5800, ΔCurv=+0.044549`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=4, timeout=1`；long `reached=4, timeout=1`
  - 对照结论：仅 short 的 SR/长度/时间改善，三套件曲率仍劣于 Hybrid，且 mid/long 成功率未达标。

## 18. 2026-02-20 SSH-first 单变量 iter25（infer-only，runs=5，short/mid/long）

### 18.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1"'`

### 18.2 已同步本地 run 路径
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/table2_kpis_mean_raw.csv`

### 18.3 结果登记（keep/drop）
- iter25-stopspeed025：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6342, ΔTime=-1.3300, ΔCurv=+0.020555`
  - mid：`ΔSR=+0.000, ΔLen=-1.1599, ΔTime=+0.3000, ΔCurv=+0.067915`
  - long：`ΔSR=+0.000, ΔLen=-1.0481, ΔTime=-0.1100, ΔCurv=+0.008201`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：SR 与路径长度三套件全部优于或追平 Hybrid，但曲率三套件仍劣于 Hybrid，且 mid 的 `path_time_s` 仍慢 `+0.3000s`。

## 19. 2026-02-21 SSH-first 单变量 iter26（infer-only，runs=5，short/mid/long）

### 19.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1"'`

### 19.2 已同步本地 run 路径
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/table2_kpis_mean_raw.csv`

### 19.3 结果登记（keep/drop）
- iter26-minod0005：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.5793, ΔTime=-1.2700, ΔCurv=+0.024839`
  - mid：`ΔSR=-0.200, ΔLen=+0.2332, ΔTime=+6.6550, ΔCurv=+0.082897`
  - long：`ΔSR=-0.200, ΔLen=-0.7387, ΔTime=+0.2475, ΔCurv=+0.023740`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=4, timeout=1`；long `reached=4, collision=1`
  - 对照结论：相较 iter25，short 三项优势缩小且曲率退化，mid/long 成功率下滑，未通过门槛。

## 20. 2026-02-21 SSH-first 单变量 iter27（infer-only，runs=5，short/mid/long）

### 20.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1"'`

### 20.2 已同步本地 run 路径
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/table2_kpis_mean_raw.csv`

### 20.3 结果登记（keep/drop）
- iter27-goaltol30：`drop`
  - short：`ΔSR=-0.200, ΔLen=-3.6040, ΔTime=-1.7750, ΔCurv=+0.016947`
  - mid：`ΔSR=+0.000, ΔLen=-1.6124, ΔTime=+0.0500, ΔCurv=+0.068318`
  - long：`ΔSR=+0.000, ΔLen=-1.3131, ΔTime=-0.2700, ΔCurv=+0.008261`
  - failure_reason（CNN-DDQN）：short `reached=4, collision=1`；mid `reached=5`；long `reached=5`
  - 对照结论：相比 iter25，mid/long 的长度与时间改善，但 short 成功率下降且三套件曲率仍劣于 Hybrid，未通过门槛。

## 21. 2026-02-21 SSH-first 单变量 iter28（infer-only，runs=5，short/mid/long）

### 21.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1"'`

### 21.2 已同步本地 run 路径
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/table2_kpis_mean_raw.csv`

### 21.3 结果登记（keep/drop）
- iter28-stop2：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.7318, ΔTime=-1.6000, ΔCurv=+0.020961`
  - mid：`ΔSR=+0.000, ΔLen=-1.1599, ΔTime=+0.3000, ΔCurv=+0.067915`
  - long：`ΔSR=+0.000, ΔLen=-1.0481, ΔTime=-0.1100, ΔCurv=+0.008201`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：相比 iter25，short 的长度/时间小幅改善，但 short 曲率更差，且三套件曲率仍劣于 Hybrid，未通过门槛。

## 22. 2026-02-21 SSH-first 单变量 iter29（infer-only，runs=5，short/mid/long）

### 22.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1"'`

### 22.2 已同步本地 run 路径
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/table2_kpis_mean_raw.csv`

### 22.3 结果登记（keep/drop）
- iter29-stopspeed030：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6339, ΔTime=-1.3300, ΔCurv=+0.020621`
  - mid：`ΔSR=+0.000, ΔLen=-1.1533, ΔTime=+0.3300, ΔCurv=+0.067999`
  - long：`ΔSR=+0.000, ΔLen=-1.0513, ΔTime=-0.1200, ΔCurv=+0.008256`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：相比 iter25/iter28，short 与 long 的长度/时间变化很小，mid 时间仍慢于 Hybrid，且三套件曲率仍劣于 Hybrid，未通过门槛。

## 23. 2026-02-21 SSH-first 单变量 iter30（infer-only，runs=5，short/mid/long）

### 23.1 远端命令（`ubuntu-zzh`）
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 23.2 已同步本地 run 路径
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/table2_kpis_mean_raw.csv`

### 23.3 结果登记（keep/drop）
- iter30-minod001：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.5793, ΔTime=-1.2700, ΔCurv=+0.024839`
  - mid：`ΔSR=-0.200, ΔLen=+0.2149, ΔTime=+6.6425, ΔCurv=+0.082388`
  - long：`ΔSR=+0.000, ΔLen=+0.4192, ΔTime=+1.7200, ΔCurv=+0.026110`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=4, timeout=1`；long `reached=5`
  - 对照结论：short 仍优于 Hybrid，但 mid 成功率下降且 mid/long 长度、时间、曲率均退化，未通过门槛。

## 24. 2026-02-21 SSH-first 单变量 iter31（infer-only，runs=5，short/mid/long）

### 24.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 24.2 已同步本地 run 路径
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/table2_kpis_mean_raw.csv`

### 24.3 结果登记（keep/drop）
- iter31-minod005：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.5793, ΔTime=-1.2700, ΔCurv=+0.024839`
  - mid：`ΔSR=+0.000, ΔLen=-0.1306, ΔTime=+5.7500, ΔCurv=+0.107921`
  - long：`ΔSR=+0.000, ΔLen=-0.5369, ΔTime=+0.9900, ΔCurv=+0.045249`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：mid 成功率恢复且 mid/long 长度转负，但 mid/long 时间明显慢于 Hybrid，三套件曲率仍劣于 Hybrid，未通过门槛。

## 25. 2026-02-21 SSH-first 单变量 iter32（infer-only，runs=5，short/mid/long）

### 25.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 25.2 已同步本地 run 路径
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/configs/run.json`
- kpi：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/table2_kpis_mean_raw.csv`

### 25.3 结果登记（keep/drop）
- iter32-minprogneg003：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6208, ΔTime=-1.3300, ΔCurv=+0.019560`
  - mid：`ΔSR=+0.000, ΔLen=-1.1017, ΔTime=+0.3300, ΔCurv=+0.069576`
  - long：`ΔSR=+0.000, ΔLen=-0.9498, ΔTime=-0.1200, ΔCurv=+0.007490`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：三套件 SR 均与 Hybrid 持平且长度保持优势，但 mid 时间仍慢，且三套件曲率仍劣于 Hybrid，未通过门槛。

## 26. 2026-02-21 SSH-first 单变量 iter33（infer-only，runs=5，short/mid/long）

### 26.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 26.2 已同步本地 run 路径
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/table2_kpis_mean_raw.csv`

### 26.3 结果登记（keep/drop）
- iter33-minod003：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6040, ΔTime=-1.3200, ΔCurv=+0.018609`
  - mid：`ΔSR=+0.000, ΔLen=-0.7769, ΔTime=+0.9700, ΔCurv=+0.100912`
  - long：`ΔSR=-0.200, ΔLen=-0.8771, ΔTime=-0.1650, ΔCurv=+0.012065`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=4, timeout=1`
  - 对照结论：short 仍具长度/时间优势，但 mid 指标回退且 long 成功率下降，仍未满足三条门槛。

## 27. 2026-02-21 SSH-first 单变量 iter34（infer-only，runs=5，short/mid/long）

### 27.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 27.2 已同步本地 run 路径
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/table2_kpis_mean_raw.csv`

### 27.3 结果登记（keep/drop）
- iter34-minod0025：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6208, ΔTime=-1.3300, ΔCurv=+0.019560`
  - mid：`ΔSR=+0.000, ΔLen=-0.9845, ΔTime=+0.7100, ΔCurv=+0.071521`
  - long：`ΔSR=-0.200, ΔLen=-0.5702, ΔTime=-0.0025, ΔCurv=+0.016168`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=4, collision=1`
  - 对照结论：相比 iter33，mid 侧回升但 long 成功率仍降为 `0.8`，且三套件曲率仍高于 Hybrid，未通过门槛。

## 28. 2026-02-21 SSH-first 单变量 iter35（infer-only，runs=5，short/mid/long）

### 28.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 28.2 已同步本地 run 路径
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/table2_kpis_mean_raw.csv`

### 28.3 结果登记（keep/drop）
- iter35-minod0019：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6133, ΔTime=-1.3200, ΔCurv=+0.018468`
  - mid：`ΔSR=+0.000, ΔLen=-0.9376, ΔTime=+0.9800, ΔCurv=+0.068749`
  - long：`ΔSR=+0.000, ΔLen=-0.3637, ΔTime=+0.2000, ΔCurv=+0.017812`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：相比 iter34 恢复了 long 成功率，但 mid/long 时间回退，且三套件曲率仍高于 Hybrid，未通过门槛。

## 29. 2026-02-21 SSH-first 单变量 iter36（infer-only，runs=5，short/mid/long）

### 29.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 29.2 已同步本地 run 路径
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/table2_kpis_mean_raw.csv`

### 29.3 结果登记（keep/drop）
- iter36-minod0021：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6208, ΔTime=-1.3300, ΔCurv=+0.019560`
  - mid：`ΔSR=+0.000, ΔLen=-1.1377, ΔTime=+0.1100, ΔCurv=+0.057419`
  - long：`ΔSR=+0.000, ΔLen=-0.9498, ΔTime=-0.1200, ΔCurv=+0.007490`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：相比 iter35，mid/long 时间有回升，但三套件曲率仍高于 Hybrid，且 mid 时间仍慢于 Hybrid，未通过门槛。

## 30. 2026-02-21 SSH-first 单变量 iter37（infer-only，runs=5，short/mid/long）

### 30.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 30.2 已同步本地 run 路径
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/table2_kpis_mean_raw.csv`

### 30.3 结果登记（keep/drop）
- iter37-stopspeed030-minod0021：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6186, ΔTime=-1.3200, ΔCurv=+0.019617`
  - mid：`ΔSR=+0.000, ΔLen=-1.1350, ΔTime=+0.1200, ΔCurv=+0.057460`
  - long：`ΔSR=+0.000, ΔLen=-0.9509, ΔTime=-0.1200, ΔCurv=+0.007576`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：相比 iter36 仅有轻微浮动（short/long 长度变化 < 0.003），但 mid 时间仍慢于 Hybrid，且三套件曲率仍高于 Hybrid，未通过门槛。

## 31. 2026-02-21 SSH-first 单变量 iter38（infer-only，runs=5，short/mid/long）

### 31.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 31.2 已同步本地 run 路径
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/table2_kpis_mean_raw.csv`

### 31.3 结果登记（keep/drop）
- iter38-minprogneg002-minod0021：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6208, ΔTime=-1.3300, ΔCurv=+0.019560`
  - mid：`ΔSR=+0.000, ΔLen=-1.0987, ΔTime=+0.1500, ΔCurv=+0.054722`
  - long：`ΔSR=+0.000, ΔLen=-0.9498, ΔTime=-0.1200, ΔCurv=+0.007490`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：相比 iter37，mid 曲率略降但 mid 时间回升，且三套件曲率仍高于 Hybrid，未通过门槛。

## 32. 2026-02-21 SSH-first 单变量 iter39（infer-only，runs=5，short/mid/long）

### 32.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 32.2 已同步本地 run 路径
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/table2_kpis_mean_raw.csv`

### 32.3 结果登记（keep/drop）
- iter39-goaltol10-minprogneg002-minod0021：`drop`
  - short：`ΔSR=+0.000, ΔLen=-0.5911, ΔTime=+0.5700, ΔCurv=+0.054146`
  - mid：`ΔSR=+0.000, ΔLen=+0.2831, ΔTime=+0.9900, ΔCurv=+0.052398`
  - long：`ΔSR=+0.000, ΔLen=+0.1027, ΔTime=+0.7300, ΔCurv=+0.016759`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：相比 iter38（`goal_tolerance_m=2.5`），iter39（`goal_tolerance_m=1.0`）在 `ΔSR` 不变的前提下，`ΔLen` 与 `ΔTime` 全面回退，曲率仍全部高于 Hybrid，未通过门槛。

## 33. 2026-02-21 SSH-first 单变量 iter40（infer-only，runs=5，short/mid/long）

### 33.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 33.2 已同步本地 run 路径
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/table2_kpis_mean_raw.csv`

### 33.3 结果登记（keep/drop）
- iter40-minprogneg004-minod0021：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6220, ΔTime=-1.3300, ΔCurv=+0.019594`
  - mid：`ΔSR=+0.000, ΔLen=-1.1718, ΔTime=+0.0900, ΔCurv=+0.057609`
  - long：`ΔSR=+0.000, ΔLen=-1.1054, ΔTime=-0.1400, ΔCurv=+0.008304`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：相比 iter38（`min_progress=-0.02`），iter40（`min_progress=-0.04`）在长度/时间上有改善（尤其 mid `ΔTime +0.1500 -> +0.0900`），但三套件曲率仍全部高于 Hybrid，未通过门槛。

## 34. 2026-02-21 SSH-first 单模块 iter41（Munchausen，train+infer，runs=5，short/mid/long）

### 34.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1 --models runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/models --out hardcore_smoke_v6p3_munchausen_v1_eval"'`

### 34.2 已同步本地 run 路径
- train：`runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656`
- infer：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252`
- train run.json：`runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/table2_kpis_mean_raw.csv`

### 34.3 结果登记（keep/drop）
- iter41-munchausen-v1：`drop`
  - short：`ΔSR=+0.000, ΔLen=-0.8100, ΔTime=-0.2200, ΔCurv=-0.024898`
  - mid：`ΔSR=-0.200, ΔLen=+1.9877, ΔTime=+3.5425, ΔCurv=+0.020388`
  - long：`ΔSR=-0.400, ΔLen=+3.5508, ΔTime=+4.0100, ΔCurv=+0.029146`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=4, timeout=1`；long `reached=3, timeout=2`
  - 对照结论：short 三项与曲率均优于 Hybrid，但 mid/long 的成功率、长度、时间、曲率均退化，未通过门槛。

## 35. 2026-02-21 SSH-first 单模块 iter42（cnn-pddqn 替换，train+infer，runs=5，short/mid/long）

### 35.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- train：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1 --models runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/models --out hardcore_smoke_v6p3_pddqn_munchausen_v1_eval"'`

### 35.2 已同步本地 run 路径
- train：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911`
- infer：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523`
- train run.json：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/configs/run.json`
- kpi：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/table2_kpis_mean_raw.csv`

### 35.3 结果登记（keep/drop）
- iter42-cnn-pddqn-munchausen-v1：`drop`
  - short：`ΔSR=-0.200, ΔLen=+0.1707, ΔTime=+1.4125, ΔCurv=+0.099053`
  - mid：`ΔSR=-0.200, ΔLen=+2.6254, ΔTime=+3.2050, ΔCurv=+0.088106`
  - long：`ΔSR=-0.600, ΔLen=+6.8958, ΔTime=+6.7600, ΔCurv=+0.117315`
  - failure_reason（CNN-PDDQN）：short `reached=4, collision=1`；mid `reached=4, collision=1`；long `reached=2, timeout=3`
  - 对照结论：替换为 `cnn-pddqn` 后 short/mid/long 三套件 `ΔSR` 全部为负，且长度/时间/曲率全面劣于 Hybrid，未通过门槛。

## 36. 2026-02-21 SSH-first 单变量 iter43（infer-only，runs=5，short/mid/long）

### 36.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 36.2 已同步本地 run 路径
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/table2_kpis_mean_raw.csv`

### 36.3 结果登记（keep/drop）
- iter43-stop4：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.6220, ΔTime=-1.3300, ΔCurv=+0.019594`
  - mid：`ΔSR=+0.000, ΔLen=-1.1718, ΔTime=+0.0900, ΔCurv=+0.057609`
  - long：`ΔSR=+0.000, ΔLen=-1.1048, ΔTime=-0.1300, ΔCurv=+0.008361`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
  - 对照结论：相比 iter40（`goal_stop_delta_deg=3.0`），iter43（`goal_stop_delta_deg=4.0`）仅有 long 侧极小数值浮动，无可观测增益，未通过门槛。

## 37. 2026-02-21 SSH-first 单变量 iter44（infer-only，runs=5，short/mid/long）

### 37.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`

### 37.2 已同步本地 run 路径
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/configs/run.json`
- kpi：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/table2_kpis_mean_raw.csv`

### 37.3 结果登记（keep/drop）
- iter44-h35：`drop`
  - short：`ΔSR=+0.000, ΔLen=-2.3777, ΔTime=-0.7600, ΔCurv=+0.044134`
  - mid：`ΔSR=+0.000, ΔLen=-0.8283, ΔTime=+0.7100, ΔCurv=+0.074414`
  - long：`ΔSR=-0.200, ΔLen=-0.8253, ΔTime=-0.1650, ΔCurv=+0.017628`
  - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=4, collision=1`
  - 对照结论：相比 iter40（`forest_adm_horizon=40`），iter44（`forest_adm_horizon=35`）short/mid/long 曲率均回退，mid 时间回退到 `+0.7100`，long 成功率下降到 `0.8`，未通过门槛。

## 38. 2026-02-21 SSH-first 单模块 iter45（终点判定拆分，infer-only，runs=5，short/long）

### 38.1 远端命令（`ubuntu-zzh`）
- self-check：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- infer：
  - `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_goal_terminal_tolerance_module_v1 --models runs/v6p3_smoke_ssh_ubuntu_zzh_20260219/train_20260220_110242/models"'`

### 38.2 已同步本地 run 路径
- infer：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720`
- infer run.json：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/configs/run.json`
- kpi：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/table2_kpis_mean_raw.csv`

### 38.3 结果登记（keep/drop）
- iter45-goal-terminal-split：`drop`
  - short：`ΔSR=-0.800, ΔLen=-3.8650, ΔTime=-2.1700, ΔCurv=-0.068477`
  - long：`ΔSR=-0.800, ΔLen=+22.1077, ΔTime=+18.9200, ΔCurv=+0.145456`
  - failure_reason（CNN-DDQN）：short `reached=1, timeout=4`；long `reached=1, timeout=4`
  - 对照结论：拆分终点判定后 short/long 成功率都降到 `0.2`；long 的长度、时间、曲率均明显劣于 Hybrid，未通过门槛。
