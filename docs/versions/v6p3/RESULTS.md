# v6p3 结果

## 数据来源
- 主配置：`configs/v6p3.json`
- 复现配置：`configs/repro_20260219_v6p3_cnn_ddqn_vs_hybrid_astar_mpc.json`
- 训练 run：`runs/v6p3_smoke120/train_20260219_041557`
- 推理 run：`runs/v6p3_smoke120/train_20260219_041557/infer/20260219_043629`
- KPI 文件：
  - 均值：`runs/v6p3_smoke120/train_20260219_041557/infer/20260219_043629/table2_kpis_mean_raw.csv`
  - 逐回合：`runs/v6p3_smoke120/train_20260219_041557/infer/20260219_043629/table2_kpis_raw.csv`

## 一、本轮执行结论
- 已完成 smoke：`120` 轮训练 + `short/mid/long` 各 `runs=3` 推理。
- `CNN-DDQN`：`short=1.000`，`mid=0.333`，`long=1.000`。
- `Hybrid A*-MPC`：`short/mid/long` 均为 `1.000`。
- `mid` 套件中 `CNN-DDQN` 失败类型为 `collision`（2/3），是当前主要回退点。
- `v6p3` 的唯一 RL 算法为 `CNN-DDQN`，唯一对比基线为 `Hybrid A*-MPC`。

## 二、指标总表（smoke: short/mid/long, runs=3）
| 套件 | 算法 | success_rate | avg_path_length | path_time_s | planning_time_s | argmax_inadmissible_rate | failure_reason |
|---|---|---:|---:|---:|---:|---:|---|
| short | CNN-DDQN | 1.000 | 17.4834 | 12.5167 | 0.58282 | 0.208 | reached=3 |
| short | Hybrid A*-MPC | 1.000 | 17.0342 | 10.2667 | 1.46233 | N/A | reached=3 |
| mid | CNN-DDQN | 0.333 | 24.5929 | 16.5500 | 1.27164 | 0.346 | reached=1, collision=2 |
| mid | Hybrid A*-MPC | 1.000 | 24.0814 | 13.3333 | 0.39626 | N/A | reached=3 |
| long | CNN-DDQN | 1.000 | 50.1763 | 34.2333 | 1.19457 | 0.256 | reached=3 |
| long | Hybrid A*-MPC | 1.000 | 43.0107 | 22.8167 | 3.92923 | N/A | reached=3 |

## 三、failure_reason 汇总
- `CNN-DDQN`：`reached=7, collision=2`
- `Hybrid A*-MPC`：`reached=9`

## 四、门槛检查（short/long + runs=20）
- `N/A`（本轮为 smoke，非最终 `runs=20` 口径）

## 五、待补动作
1. 运行 full：`300` 轮训练 + `short/long` 至少 `runs=20`。
2. 对 `mid` 失败样本做 trace 复盘，确认 `collision` 触发机制与动作模式。

## 六、2026-02-20 SSH-first 硬核时序 smoke（short/long，runs=3）

### 6.1 数据来源（全部远端 `ubuntu-zzh` 执行，后同步本地）
- profile：`configs/repro_20260219_hardcore_cnn_ddqn_smoke_v6p3_temporal_v1.json`
- 迭代0（原始参数）
  - train：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810`
  - infer：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810/infer/20260220_114613`
  - kpi：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_113810/infer/20260220_114613/table2_kpis_mean_raw.csv`
- 迭代1（单变量：`forest_reward_k_jerk_delta_dot 0.08 -> 0.04`）
  - train：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744`
  - infer：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744/infer/20260220_115546`
  - kpi：`runs/hardcore_smoke_v6p3_temporal_v1/train_20260220_114744/infer/20260220_115546/table2_kpis_mean_raw.csv`

### 6.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`，历史 Time 口径，仅作回放）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | 门槛检查（SR>= / Len< / Time<，历史口径） |
|---|---|---:|---:|---:|---|
| iter0 | short | -0.333 | +4.4328 | +1.8833 | ❌ / ❌ / ❌ |
| iter0 | long | -0.333 | +16.5331 | +11.9583 | ❌ / ❌ / ❌ |
| iter1 | short | -0.667 | +20.2909 | +12.1833 | ❌ / ❌ / ❌ |
| iter1 | long | -0.333 | +26.3401 | +15.9833 | ❌ / ❌ / ❌ |

### 6.3 failure_reason 分布（推理日志）
- iter0：
  - short：`reached=2, collision=1`
  - long：`reached=2, timeout=1`
- iter1：
  - short：`reached=1, collision=1, timeout=1`
  - long：`reached=2, timeout=1`

### 6.4 结论
- 两轮 short/long 的三条门槛（历史 Time 口径）均未通过。
- 单变量降低 `forest_reward_k_jerk_delta_dot`（0.08 -> 0.04）后，short/long 的路径长度与时间均显著恶化。

## 七、2026-02-20 SSH-first 单模块 smoke（runs=5，short/mid/long）

### 7.1 数据来源
- iter2（dueling）：
  - train：`runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501`
  - infer：`runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449`
  - train run.json：`runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501/configs/run.json`
  - infer run.json：`runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449/configs/run.json`
  - kpi：`runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449/table2_kpis_mean_raw.csv`
- iter3（aux-admissibility）：
  - train：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124`
  - infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928`
  - train run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/configs/run.json`
  - infer run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928/configs/run.json`
  - kpi：`runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928/table2_kpis_mean_raw.csv`
- iter4（profile 继承 + `--forest-reward-k-t 0.20` 覆盖）：
  - train：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246`
  - infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012`
  - train run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246/configs/run.json`
  - infer run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012/configs/run.json`
  - kpi：`runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012/table2_kpis_mean_raw.csv`
- iter5（`cnn_control_lstm=false -> true`）：
  - train：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835`
  - infer：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643`
  - train run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835/configs/run.json`
  - infer run.json：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643/configs/run.json`
  - kpi：`runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643/table2_kpis_mean_raw.csv`

### 7.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`，历史 Time 口径，仅作回放）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | 门槛检查（SR>= / Len< / Time<，历史口径） |
|---|---|---:|---:|---:|---|
| iter2-dueling | short | -0.200 | -0.1107 | +1.9875 | ❌ / ✅ / ❌ |
| iter2-dueling | mid | -0.600 | +11.0572 | +10.7050 | ❌ / ❌ / ❌ |
| iter2-dueling | long | -0.400 | +13.5322 | +19.5300 | ❌ / ❌ / ❌ |
| iter3-auxadm | short | -0.200 | +5.4263 | +3.5500 | ❌ / ❌ / ❌ |
| iter3-auxadm | mid | +0.000 | +9.5675 | +6.9900 | ✅ / ❌ / ❌ |
| iter3-auxadm | long | +0.000 | +17.4513 | +12.0300 | ✅ / ❌ / ❌ |
| iter4-kt020 | short | -0.400 | +3.1446 | +2.4667 | ❌ / ❌ / ❌ |
| iter4-kt020 | mid | -0.200 | +12.1114 | +7.5925 | ❌ / ❌ / ❌ |
| iter4-kt020 | long | +0.000 | +21.4181 | +11.7500 | ✅ / ❌ / ❌ |
| iter5-lstm | short | -0.200 | +6.8288 | +6.9750 | ❌ / ❌ / ❌ |
| iter5-lstm | mid | -0.600 | +23.7504 | +11.9300 | ❌ / ❌ / ❌ |
| iter5-lstm | long | +0.000 | +28.1549 | +16.4400 | ✅ / ❌ / ❌ |

### 7.3 failure_reason 分布（runs=5）
- iter2-dueling：
  - short：`reached=4, timeout=1`
  - mid：`reached=2, timeout=3`
  - long：`reached=3, timeout=2`
- iter3-auxadm：
  - short：`reached=4, collision=1`
  - mid：`reached=5`
  - long：`reached=5`
- iter4-kt020：
  - short：`reached=3, collision=1, timeout=1`
  - mid：`reached=4, timeout=1`
  - long：`reached=5`
- iter5-lstm：
  - short：`reached=4, collision=1`
  - mid：`reached=2, collision=1, timeout=2`
  - long：`reached=5`

### 7.4 小结
- 四轮单变量都未通过 short/mid/long 的三条门槛（历史 Time 口径）。
- iter3（auxadm）在 mid/long 的 SR 达到与 Hybrid 持平，但长度/时间/曲率显著劣化。
- iter4（提高 `forest_reward_k_t`）未修复上述问题，反而在 short/mid 的 SR 进一步下降。
- iter5（开启 `cnn_control_lstm`）同样未改善门槛表现，mid 退化最明显（`ΔSR=-0.600`）。

> 口径说明：自第八节（iter14）起，门槛检查统一按 `SR>= / Len< / Curv<` 执行；`Δpath_time_s` 保留为诊断指标，不再作为最终门槛第三项。

## 八、2026-02-20 SSH-first 单变量 iter14（runs=5，short/mid/long）

### 8.1 数据来源
- profile：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1.json`
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/table2_kpis_raw.csv`

### 8.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter14-kdelta16 | short | -0.200 | -1.0105 | -0.6375 | +0.050395 | ❌ / ✅ / ❌ |
| iter14-kdelta16 | mid | +0.000 | +0.0473 | +0.2200 | +0.058223 | ✅ / ❌ / ❌ |
| iter14-kdelta16 | long | -0.200 | +1.8267 | +1.5925 | +0.099700 | ❌ / ❌ / ❌ |

### 8.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=4, timeout=1`
  - mid：`reached=5`
  - long：`reached=4, timeout=1`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 8.4 结论
- iter14 未通过门槛，判定 `drop`。
- 相对 iter7（`kjerkdot002`，总通过项 `4/9`），iter14 总通过项降为 `2/9`，主要退化在 long 的 `success_rate/length/curvature`。

## 九、2026-02-20 SSH-first 单变量 iter15（infer-only，runs=5，short/mid/long）

### 9.1 数据来源
- profile：`configs/repro_20260220_hardcore_infer_kjerkdot002_minprog0_v1.json`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_infer_kjerkdot002_minprog0_v1"'`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/table2_kpis_raw.csv`

### 9.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter15-minprog0 | short | -0.200 | -1.2912 | -0.2000 | -0.001931 | ❌ / ✅ / ✅ |
| iter15-minprog0 | mid | +0.000 | +1.6601 | +2.1100 | +0.049692 | ✅ / ❌ / ❌ |
| iter15-minprog0 | long | -0.200 | +0.5252 | +0.8300 | +0.063114 | ❌ / ❌ / ❌ |

### 9.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=4, collision=1`
  - mid：`reached=5`
  - long：`reached=4, timeout=1`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 9.4 结论
- iter15 未通过门槛，判定 `drop`。
- 相对 iter7，short 的 `length/time/curvature` 有改善，但 mid 与 long 仍在 `length/curvature` 上明显落后，且 long `success_rate` 仍低于 Hybrid。

## 十、2026-02-20 SSH-first 单变量 iter16（train+infer，runs=5，short/mid/long）

### 10.1 数据来源
- profile：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote train command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/models"'`
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/table2_kpis_raw.csv`

### 10.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter16-perbeta18000 | short | -0.200 | -1.1226 | -0.6875 | +0.034446 | ❌ / ✅ / ❌ |
| iter16-perbeta18000 | mid | -0.200 | +1.3755 | +4.0300 | +0.069245 | ❌ / ❌ / ❌ |
| iter16-perbeta18000 | long | +0.000 | +1.7113 | +5.4100 | +0.096009 | ✅ / ❌ / ❌ |

### 10.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=4, collision=1`
  - mid：`reached=4, collision=1`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 10.4 结论
- iter16 未通过门槛，判定 `drop`。
- 相比 iter7，short 的长度/时间改善，但 mid 成功率下降且 mid/long 的长度、时间、曲率均劣于 Hybrid。

## 十一、2026-02-20 SSH-first 单变量 iter17（train+infer，runs=5，short/mid/long）

### 11.1 数据来源
- profile：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote train command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/models"'`
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/table2_kpis_raw.csv`

### 11.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter17-perepsdemo2 | short | -0.200 | -1.0835 | -0.6625 | +0.022110 | ❌ / ✅ / ❌ |
| iter17-perepsdemo2 | mid | -0.200 | +0.3474 | +0.4675 | +0.042381 | ❌ / ❌ / ❌ |
| iter17-perepsdemo2 | long | -0.400 | +3.4743 | +7.3800 | +0.123238 | ❌ / ❌ / ❌ |

### 11.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=4, timeout=1`
  - mid：`reached=4, timeout=1`
  - long：`reached=3, timeout=2`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 11.4 结论
- iter17 未通过门槛，判定 `drop`。
- short 的长度/时间有改善，但曲率仍劣于 Hybrid；mid/long 在成功率、长度、时间、曲率上均劣于 Hybrid。

## 十二、2026-02-20 SSH-first 单变量 iter18（train+infer，runs=5，short/mid/long）

### 12.1 数据来源
- profile：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote train command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/models"'`
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/table2_kpis_raw.csv`

### 12.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter18-peralpha030 | short | +0.000 | +2.2200 | +8.1300 | +0.163429 | ✅ / ❌ / ❌ |
| iter18-peralpha030 | mid | -0.200 | +3.1837 | +6.6050 | +0.112781 | ❌ / ❌ / ❌ |
| iter18-peralpha030 | long | +0.000 | +2.0088 | +1.7900 | +0.140018 | ✅ / ❌ / ❌ |

### 12.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=4, collision=1`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 12.4 结论
- iter18 未通过门槛，判定 `drop`。
- short/long 成功率回到与 Hybrid 持平，但长度、时间、曲率均劣于 Hybrid；mid 成功率仍低于 Hybrid。

## 十三、2026-02-20 SSH-first 单变量 iter19（train+infer，runs=5，short/mid/long）

### 13.1 数据来源
- profile：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1.json`
- remote train command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/models --out hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval"'`
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/table2_kpis_raw.csv`

### 13.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter19-demolambda6 | short | -0.400 | -2.1082 | -1.0833 | -0.033810 | ❌ / ✅ / ✅ |
| iter19-demolambda6 | mid | -0.200 | -0.1574 | +2.0050 | +0.053324 | ❌ / ✅ / ❌ |
| iter19-demolambda6 | long | -0.400 | +0.8991 | +2.3133 | +0.064787 | ❌ / ❌ / ❌ |

### 13.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=3, timeout=2`
  - mid：`reached=4, timeout=1`
  - long：`reached=3, timeout=2`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 13.4 结论
- iter19 未通过门槛，判定 `drop`。
- 虽然 short 的长度/时间/曲率改善，但三套件成功率都低于 Hybrid，且 long 的长度/时间/曲率退化。

## 十四、2026-02-20 SSH-first 单变量 iter20（train+infer，runs=5，short/mid/long）

### 14.1 数据来源
- profile：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote train command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/models --out hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval"'`
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/table2_kpis_raw.csv`

### 14.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter20-nstep3 | short | -0.200 | +3.4283 | +4.6250 | +0.094259 | ❌ / ❌ / ❌ |
| iter20-nstep3 | mid | -0.400 | +1.8184 | +3.7633 | +0.072498 | ❌ / ❌ / ❌ |
| iter20-nstep3 | long | -0.800 | +2.9520 | +3.8800 | +0.082539 | ❌ / ❌ / ❌ |

### 14.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=4, timeout=1`
  - mid：`reached=3, timeout=2`
  - long：`reached=1, timeout=4`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 14.4 结论
- iter20 未通过门槛，判定 `drop`。
- `n_step=3` 在 short/mid/long 三套件均显著退化（`pass_count=0/12`）。

## 十五、2026-02-20 SSH-first 单变量 iter21（train+infer，runs=5，short/mid/long）

### 15.1 数据来源
- profile：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta9000_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote train command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta9000_v1"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta9000_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539/models --out hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval"'`
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/table2_kpis_raw.csv`

### 15.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter21-perbeta9000 | short | -0.400 | -2.3091 | -1.1833 | +0.011402 | ❌ / ✅ / ❌ |
| iter21-perbeta9000 | mid | -0.200 | +2.4022 | +10.0050 | +0.068140 | ❌ / ❌ / ❌ |
| iter21-perbeta9000 | long | -0.600 | +2.7409 | +1.9800 | +0.127167 | ❌ / ❌ / ❌ |

### 15.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=3, timeout=2`
  - mid：`reached=4, timeout=1`
  - long：`reached=2, timeout=3`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 15.4 结论
- iter21 未通过门槛，判定 `drop`。
- 相比 iter16（`per_beta_steps=18000`），iter21 的 short/mid/long 成功率进一步下滑，且 mid/long 的长度与曲率继续退化。

## 十六、2026-02-20 SSH-first 单变量 iter22（infer-only，runs=5，short/mid/long）

### 16.1 数据来源
- profile：`configs/repro_20260220_hardcore_infer_kjerkdot002_minprog0005_v1.json`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_infer_kjerkdot002_minprog0005_v1"'`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/table2_kpis_raw.csv`

### 16.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter22-minprog0005 | short | -0.200 | -1.2912 | -0.2000 | -0.001931 | ❌ / ✅ / ✅ |
| iter22-minprog0005 | mid | +0.000 | +1.6660 | +2.0900 | +0.049762 | ✅ / ❌ / ❌ |
| iter22-minprog0005 | long | -0.200 | +0.6902 | +0.8800 | +0.064975 | ❌ / ❌ / ❌ |

### 16.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=4, collision=1`
  - mid：`reached=5`
  - long：`reached=4, timeout=1`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 16.4 结论
- iter22 未通过门槛，判定 `drop`。
- 相比 iter15（`min_progress=0.0`），iter22 在 short 指标完全一致，mid 仅时间微降（`-0.02s`）但长度/曲率微升，long 的长度/时间/曲率均小幅退化。

## 十七、2026-02-20 SSH-first 单变量 iter23（infer-only，runs=5，short/mid/long）

### 17.1 数据来源
- profile：`configs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1"'`
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/configs/run.json`
- kpi（均值）：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/table2_kpis_raw.csv`

### 17.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter23-stop5 | short | -0.200 | -2.1582 | -1.0375 | -0.017899 | ❌ / ✅ / ✅ |
| iter23-stop5 | mid | +0.000 | -0.6153 | +0.6300 | +0.070544 | ✅ / ✅ / ❌ |
| iter23-stop5 | long | +0.000 | -0.5872 | +0.0800 | +0.007390 | ✅ / ✅ / ❌ |

### 17.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=4, timeout=1`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 17.4 结论
- iter23 未通过门槛，判定 `drop`。
- 相比父 profile（`repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_v1`），iter23 的 short/mid/long 指标与 failure_reason 完全一致，`goal_stop_delta_deg` 放宽未带来可观测增益。

## 十八、2026-02-20 SSH-first 单变量 iter24（train+infer，runs=5，short/mid/long）

### 18.1 数据来源
- profile：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta14_v1.json`
- remote train command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --forest-reward-k-delta 1.4 --out hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/models --out hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval"'`
- train：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403`
- infer：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009`
- train run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/table2_kpis_raw.csv`

### 18.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter24-kdelta14 | short | +0.000 | -1.0569 | -0.3900 | +0.016018 | ✅ / ✅ / ❌ |
| iter24-kdelta14 | mid | -0.200 | +0.3507 | +0.2300 | +0.021342 | ❌ / ❌ / ❌ |
| iter24-kdelta14 | long | -0.200 | -0.1226 | +0.5800 | +0.044549 | ❌ / ✅ / ❌ |

### 18.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=4, timeout=1`
  - long：`reached=4, timeout=1`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 18.4 结论
- iter24 未通过门槛，判定 `drop`。
- 相比 iter14（`kdelta=1.6`），iter24 在 short 的 SR/长度/时间与 long 的长度有所改善，但三套件曲率均劣于 Hybrid，且 mid/long 成功率仍不达标。

## 十九、2026-02-20 SSH-first 单变量 iter25（infer-only，runs=5，short/mid/long）

### 19.1 数据来源
- profile：`configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1"'`
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/configs/run.json`
- kpi（均值）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/table2_kpis_raw.csv`

### 19.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter25-stopspeed025 | short | +0.000 | -2.6342 | -1.3300 | +0.020555 | ✅ / ✅ / ❌ |
| iter25-stopspeed025 | mid | +0.000 | -1.1599 | +0.3000 | +0.067915 | ✅ / ✅ / ❌ |
| iter25-stopspeed025 | long | +0.000 | -1.0481 | -0.1100 | +0.008201 | ✅ / ✅ / ❌ |

### 19.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 19.4 结论
- iter25 未通过门槛，判定 `drop`。
- 相比 iter24，iter25 在 short/mid/long 的 SR 全部追平 Hybrid，且长度全部更短；但三套件曲率仍劣于 Hybrid，且 mid 的 `path_time_s` 仍慢 `+0.3000s`。

## 二十、2026-02-21 SSH-first 单变量 iter26（infer-only，runs=5，short/mid/long）

### 20.1 数据来源
- profile：`configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1"'`
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/configs/run.json`
- kpi（均值）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/table2_kpis_raw.csv`

### 20.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter26-minod0005 | short | +0.000 | -2.5793 | -1.2700 | +0.024839 | ✅ / ✅ / ❌ |
| iter26-minod0005 | mid | -0.200 | +0.2332 | +6.6550 | +0.082897 | ❌ / ❌ / ❌ |
| iter26-minod0005 | long | -0.200 | -0.7387 | +0.2475 | +0.023740 | ❌ / ✅ / ❌ |

### 20.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=4, timeout=1`
  - long：`reached=4, collision=1`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 20.4 结论
- iter26 未通过门槛，判定 `drop`。
- 相比 iter25，iter26 在 short 的长度/时间优势仍在，但 short 曲率从 `+0.020555` 恶化到 `+0.024839`，mid/long 成功率各下降 `-0.200`，且 mid 的 `path_time_s` 恶化到 `+6.6550s`。

## 二十一、2026-02-21 SSH-first 单变量 iter27（infer-only，runs=5，short/mid/long）

### 21.1 数据来源
- profile：`configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1"'`
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/configs/run.json`
- kpi（均值）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/table2_kpis_raw.csv`

### 21.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter27-goaltol30 | short | -0.200 | -3.6040 | -1.7750 | +0.016947 | ❌ / ✅ / ❌ |
| iter27-goaltol30 | mid | +0.000 | -1.6124 | +0.0500 | +0.068318 | ✅ / ✅ / ❌ |
| iter27-goaltol30 | long | +0.000 | -1.3131 | -0.2700 | +0.008261 | ✅ / ✅ / ❌ |

### 21.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=4, collision=1`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 21.4 结论
- iter27 未通过门槛，判定 `drop`。
- 相比 iter25，iter27 在 mid/long 的长度与时间进一步下降，但 short 成功率下降 `-0.200`，且三套件曲率仍全部高于 Hybrid（`ΔCurv>0`），不满足门槛。

## 二十二、2026-02-21 SSH-first 单变量 iter28（infer-only，runs=5，short/mid/long）

### 22.1 数据来源
- profile：`configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1"'`
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/configs/run.json`
- kpi（均值）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/table2_kpis_raw.csv`

### 22.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter28-stop2 | short | +0.000 | -2.7318 | -1.6000 | +0.020961 | ✅ / ✅ / ❌ |
| iter28-stop2 | mid | +0.000 | -1.1599 | +0.3000 | +0.067915 | ✅ / ✅ / ❌ |
| iter28-stop2 | long | +0.000 | -1.0481 | -0.1100 | +0.008201 | ✅ / ✅ / ❌ |

### 22.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 22.4 结论
- iter28 未通过门槛，判定 `drop`。
- 相比 iter25，iter28 仅在 short 的长度/时间继续小幅改善（`ΔLen -2.7318`、`ΔTime -1.6000`），但 short 曲率从 `+0.020555` 恶化到 `+0.020961`，mid/long 指标与 iter25 基本一致，三套件曲率仍全部高于 Hybrid（`ΔCurv>0`）。

## 二十三、2026-02-21 SSH-first 单变量 iter29（infer-only，runs=5，short/mid/long）

### 23.1 数据来源
- profile：`configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1"'`
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/configs/run.json`
- kpi（均值）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/table2_kpis_raw.csv`

### 23.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter29-stopspeed030 | short | +0.000 | -2.6339 | -1.3300 | +0.020621 | ✅ / ✅ / ❌ |
| iter29-stopspeed030 | mid | +0.000 | -1.1533 | +0.3300 | +0.067999 | ✅ / ✅ / ❌ |
| iter29-stopspeed030 | long | +0.000 | -1.0513 | -0.1200 | +0.008256 | ✅ / ✅ / ❌ |

### 23.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 23.4 结论
- iter29 未通过门槛，判定 `drop`。
- 相比 iter25 与 iter28，iter29 在 short/long 的长度与时间变化均很小，mid 的 `path_time_s` 仍为正差值（`+0.3300s`），且三套件曲率继续全部高于 Hybrid（`ΔCurv>0`）。

## 二十四、2026-02-21 SSH-first 单变量 iter30（infer-only，runs=5，short/mid/long）

### 24.1 数据来源
- profile：`configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1.json`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/configs/run.json`
- kpi（均值）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/table2_kpis_raw.csv`

### 24.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter30-minod001 | short | +0.000 | -2.5793 | -1.2700 | +0.024839 | ✅ / ✅ / ❌ |
| iter30-minod001 | mid | -0.200 | +0.2149 | +6.6425 | +0.082388 | ❌ / ❌ / ❌ |
| iter30-minod001 | long | +0.000 | +0.4192 | +1.7200 | +0.026110 | ✅ / ❌ / ❌ |

### 24.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=4, timeout=1`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 24.4 结论
- iter30 未通过门槛，判定 `drop`。
- 相比 iter25/iter29，iter30 仅保持 short 的长度与时间优势；mid 成功率下降且 mid/long 的长度、时间、曲率均退化，三套件依然存在 `ΔCurv>0`。

## 二十五、2026-02-21 SSH-first 单变量 iter31（infer-only，runs=5，short/mid/long）

### 25.1 数据来源
- profile：`configs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/configs/run.json`
- kpi（均值）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/table2_kpis_raw.csv`

### 25.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter31-minod005 | short | +0.000 | -2.5793 | -1.2700 | +0.024839 | ✅ / ✅ / ❌ |
| iter31-minod005 | mid | +0.000 | -0.1306 | +5.7500 | +0.107921 | ✅ / ✅ / ❌ |
| iter31-minod005 | long | +0.000 | -0.5369 | +0.9900 | +0.045249 | ✅ / ✅ / ❌ |

### 25.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 25.4 结论
- iter31 未通过门槛，判定 `drop`。
- 相比 iter30，iter31 将 mid 成功率恢复到 `1.0` 并使 mid/long 路径长度转负，但 `path_time_s` 在 mid/long 仍显著为正，且三套件曲率继续高于 Hybrid（`ΔCurv>0`）。

## 二十六、2026-02-21 SSH-first 单变量 iter32（infer-only，runs=5，short/mid/long）

### 26.1 数据来源
- profile：`configs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255`
- infer run.json：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/configs/run.json`
- kpi（均值）：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/table2_kpis_raw.csv`

### 26.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter32-minprogneg003 | short | +0.000 | -2.6208 | -1.3300 | +0.019560 | ✅ / ✅ / ❌ |
| iter32-minprogneg003 | mid | +0.000 | -1.1017 | +0.3300 | +0.069576 | ✅ / ✅ / ❌ |
| iter32-minprogneg003 | long | +0.000 | -0.9498 | -0.1200 | +0.007490 | ✅ / ✅ / ❌ |

### 26.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 26.4 结论
- iter32 未通过门槛，判定 `drop`。
- 相比 iter25，iter32 保持了三套件 `SR=1.0` 且长度差值均为负，但 mid 的 `path_time_s` 仍为正差值（`+0.3300s`），并且 short/mid/long 的曲率均继续高于 Hybrid（`ΔCurv>0`）。

## 二十七、2026-02-21 SSH-first 单变量 iter33（infer-only，runs=5，short/mid/long）

### 27.1 数据来源
- profile：`configs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/configs/run.json`
- kpi（均值）：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/table2_kpis_raw.csv`

### 27.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter33-minod003 | short | +0.000 | -2.6040 | -1.3200 | +0.018609 | ✅ / ✅ / ❌ |
| iter33-minod003 | mid | +0.000 | -0.7769 | +0.9700 | +0.100912 | ✅ / ✅ / ❌ |
| iter33-minod003 | long | -0.200 | -0.8771 | -0.1650 | +0.012065 | ❌ / ✅ / ❌ |

### 27.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=4, timeout=1`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 27.4 结论
- iter33 未通过门槛，判定 `drop`。
- 相比 iter32，iter33 仅在 short 曲率有轻微改善（`+0.019560 -> +0.018609`），但 mid 的 `length/time/curvature` 同时回退，且 long 成功率从 `1.0` 降至 `0.8`。

## 二十八、2026-02-21 SSH-first 单变量 iter34（infer-only，runs=5，short/mid/long）

### 28.1 数据来源
- profile：`configs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/configs/run.json`
- kpi（均值）：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/table2_kpis_raw.csv`

### 28.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter34-minod0025 | short | +0.000 | -2.6208 | -1.3300 | +0.019560 | ✅ / ✅ / ❌ |
| iter34-minod0025 | mid | +0.000 | -0.9845 | +0.7100 | +0.071521 | ✅ / ✅ / ❌ |
| iter34-minod0025 | long | -0.200 | -0.5702 | -0.0025 | +0.016168 | ❌ / ✅ / ❌ |

### 28.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=4, collision=1`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 28.4 结论
- iter34 未通过门槛，判定 `drop`。
- 相比 iter33，iter34 的 mid 时间与曲率有回升（`ΔTime +0.9700 -> +0.7100`，`ΔCurv +0.100912 -> +0.071521`），但 long 成功率仍为 `0.8` 且三套件曲率仍高于 Hybrid（`ΔCurv>0`）。

## 二十九、2026-02-21 SSH-first 单变量 iter35（infer-only，runs=5，short/mid/long）

### 29.1 数据来源
- profile：`configs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/configs/run.json`
- kpi（均值）：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/table2_kpis_raw.csv`

### 29.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter35-minod0019 | short | +0.000 | -2.6133 | -1.3200 | +0.018468 | ✅ / ✅ / ❌ |
| iter35-minod0019 | mid | +0.000 | -0.9376 | +0.9800 | +0.068749 | ✅ / ✅ / ❌ |
| iter35-minod0019 | long | +0.000 | -0.3637 | +0.2000 | +0.017812 | ✅ / ✅ / ❌ |

### 29.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 29.4 结论
- iter35 未通过门槛，判定 `drop`。
- 相比 iter34，iter35 恢复了 long 成功率（`0.8 -> 1.0`），但 mid/long 的时间指标回退（`ΔTime long -0.0025 -> +0.2000`），且三套件曲率仍高于 Hybrid（`ΔCurv>0`）。

## 三十、2026-02-21 SSH-first 单变量 iter36（infer-only，runs=5，short/mid/long）

### 30.1 数据来源
- profile：`configs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/configs/run.json`
- kpi（均值）：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/table2_kpis_raw.csv`

### 30.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter36-minod0021 | short | +0.000 | -2.6208 | -1.3300 | +0.019560 | ✅ / ✅ / ❌ |
| iter36-minod0021 | mid | +0.000 | -1.1377 | +0.1100 | +0.057419 | ✅ / ✅ / ❌ |
| iter36-minod0021 | long | +0.000 | -0.9498 | -0.1200 | +0.007490 | ✅ / ✅ / ❌ |

### 30.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 30.4 结论
- iter36 未通过门槛，判定 `drop`。
- 相比 iter35，iter36 的 mid/long 时间回升（`ΔTime mid +0.9800 -> +0.1100`，`ΔTime long +0.2000 -> -0.1200`），但三套件曲率仍高于 Hybrid（`ΔCurv>0`），且 mid 时间仍慢于 Hybrid。

## 三十一、2026-02-21 SSH-first 单变量 iter37（infer-only，runs=5，short/mid/long）

### 31.1 数据来源
- profile：`configs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/configs/run.json`
- kpi（均值）：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/table2_kpis_raw.csv`

### 31.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter37-stopspeed030-minod0021 | short | +0.000 | -2.6186 | -1.3200 | +0.019617 | ✅ / ✅ / ❌ |
| iter37-stopspeed030-minod0021 | mid | +0.000 | -1.1350 | +0.1200 | +0.057460 | ✅ / ✅ / ❌ |
| iter37-stopspeed030-minod0021 | long | +0.000 | -0.9509 | -0.1200 | +0.007576 | ✅ / ✅ / ❌ |

### 31.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 31.4 结论
- iter37 未通过门槛，判定 `drop`。
- 相比 iter36，iter37 的 short/long 指标仅有微小波动（`ΔLen short -2.6208 -> -2.6186`，`ΔLen long -0.9498 -> -0.9509`），但 mid 时间仍慢于 Hybrid（`ΔTime=+0.1200`），且三套件曲率仍高于 Hybrid（`ΔCurv>0`）。

## 三十二、2026-02-21 SSH-first 单变量 iter38（infer-only，runs=5，short/mid/long）

### 32.1 数据来源
- profile：`configs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/configs/run.json`
- kpi（均值）：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/table2_kpis_raw.csv`

### 32.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter38-minprogneg002-minod0021 | short | +0.000 | -2.6208 | -1.3300 | +0.019560 | ✅ / ✅ / ❌ |
| iter38-minprogneg002-minod0021 | mid | +0.000 | -1.0987 | +0.1500 | +0.054722 | ✅ / ✅ / ❌ |
| iter38-minprogneg002-minod0021 | long | +0.000 | -0.9498 | -0.1200 | +0.007490 | ✅ / ✅ / ❌ |

### 32.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 32.4 结论
- iter38 未通过门槛，判定 `drop`。
- 相比 iter37，iter38 的 mid 曲率略降（`ΔCurv +0.057460 -> +0.054722`），但 mid 时间回升（`ΔTime +0.1200 -> +0.1500`），且三套件曲率仍高于 Hybrid（`ΔCurv>0`）。

## 三十三、2026-02-21 SSH-first 单变量 iter39（infer-only，runs=5，short/mid/long）

### 33.1 数据来源
- profile：`configs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/configs/run.json`
- kpi（均值）：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/table2_kpis_raw.csv`

### 33.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter39-goaltol10-minprogneg002-minod0021 | short | +0.000 | -0.5911 | +0.5700 | +0.054146 | ✅ / ✅ / ❌ |
| iter39-goaltol10-minprogneg002-minod0021 | mid | +0.000 | +0.2831 | +0.9900 | +0.052398 | ✅ / ❌ / ❌ |
| iter39-goaltol10-minprogneg002-minod0021 | long | +0.000 | +0.1027 | +0.7300 | +0.016759 | ✅ / ❌ / ❌ |

### 33.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 33.4 结论
- iter39 未通过门槛，判定 `drop`。
- 相比 iter38（`goal_tolerance_m=2.5`），iter39（`goal_tolerance_m=1.0`）在三套件 `ΔSR` 保持 `+0.000`，但 `ΔLen` 与 `ΔTime` 全面回退（short `-2.6208 -> -0.5911`、mid `-1.0987 -> +0.2831`、long `-0.9498 -> +0.1027`；short `-1.3300 -> +0.5700`、mid `+0.1500 -> +0.9900`、long `-0.1200 -> +0.7300`），曲率仍全部高于 Hybrid。

## 三十四、2026-02-21 SSH-first 单变量 iter40（infer-only，runs=5，short/mid/long）

### 34.1 数据来源
- profile：`configs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/configs/run.json`
- kpi（均值）：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/table2_kpis_raw.csv`

### 34.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter40-minprogneg004-minod0021 | short | +0.000 | -2.6220 | -1.3300 | +0.019594 | ✅ / ✅ / ❌ |
| iter40-minprogneg004-minod0021 | mid | +0.000 | -1.1718 | +0.0900 | +0.057609 | ✅ / ✅ / ❌ |
| iter40-minprogneg004-minod0021 | long | +0.000 | -1.1054 | -0.1400 | +0.008304 | ✅ / ✅ / ❌ |

### 34.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 34.4 结论
- iter40 未通过门槛，判定 `drop`。
- 相比 iter38（`forest_min_progress_m=-0.02`），iter40（`forest_min_progress_m=-0.04`）在三套件 `ΔSR` 保持 `+0.000`，且 `ΔLen/ΔTime` 整体更优（mid `ΔTime +0.1500 -> +0.0900`、long `ΔTime -0.1200 -> -0.1400`），但三套件 `ΔCurv` 全部回升且仍为正值（short `+0.019560 -> +0.019594`、mid `+0.054722 -> +0.057609`、long `+0.007490 -> +0.008304`），因此仍不满足门槛。

## 三十五、2026-02-21 SSH-first 单模块 iter41（Munchausen，train+infer，runs=5，short/mid/long）

### 35.1 数据来源
- profile：`configs/repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote train command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1 --models runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/models --out hardcore_smoke_v6p3_munchausen_v1_eval"'`
- train：`runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656`
- infer：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252`
- train run.json：`runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/table2_kpis_raw.csv`

### 35.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter41-munchausen-v1 | short | +0.000 | -0.8100 | -0.2200 | -0.024898 | ✅ / ✅ / ✅ |
| iter41-munchausen-v1 | mid | -0.200 | +1.9877 | +3.5425 | +0.020388 | ❌ / ❌ / ❌ |
| iter41-munchausen-v1 | long | -0.400 | +3.5508 | +4.0100 | +0.029146 | ❌ / ❌ / ❌ |

### 35.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=4, timeout=1`
  - long：`reached=3, timeout=2`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 35.4 结论
- iter41 未通过门槛，判定 `drop`。
- short 三项与曲率均优于 Hybrid（`ΔSR=0, ΔLen<0, ΔTime<0, ΔCurv<0`），但 mid/long 出现成功率下降，且长度、时间、曲率全面回退（mid `ΔSR=-0.200`、long `ΔSR=-0.400`），不满足门槛。

## 三十六、2026-02-21 SSH-first 单模块 iter42（cnn-pddqn 替换，train+infer，runs=5，short/mid/long）

### 36.1 数据来源
- profile：`configs/repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote train command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1 --models runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/models --out hardcore_smoke_v6p3_pddqn_munchausen_v1_eval"'`
- train：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911`
- infer：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523`
- train run.json：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/configs/run.json`
- infer run.json：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/configs/run.json`
- kpi（均值）：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/table2_kpis_raw.csv`

### 36.2 指标对比（`CNN-PDDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter42-cnn-pddqn-munchausen-v1 | short | -0.200 | +0.1707 | +1.4125 | +0.099053 | ❌ / ❌ / ❌ |
| iter42-cnn-pddqn-munchausen-v1 | mid | -0.200 | +2.6254 | +3.2050 | +0.088106 | ❌ / ❌ / ❌ |
| iter42-cnn-pddqn-munchausen-v1 | long | -0.600 | +6.8958 | +6.7600 | +0.117315 | ❌ / ❌ / ❌ |

### 36.3 failure_reason 分布（runs=5）
- `CNN-PDDQN`：
  - short：`reached=4, collision=1`
  - mid：`reached=4, collision=1`
  - long：`reached=2, timeout=3`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 36.4 结论
- iter42 未通过门槛，判定 `drop`。
- 相比 iter41（Munchausen + `cnn-ddqn`），将算法替换为 `cnn-pddqn` 后 short/mid/long 三套件均出现成功率下滑（`ΔSR<0`），且长度、时间、曲率全面回退，未通过门槛。

## 三十七、2026-02-21 SSH-first 单变量 iter43（infer-only，runs=5，short/mid/long）

### 37.1 数据来源
- profile：`configs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/configs/run.json`
- kpi（均值）：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/table2_kpis_raw.csv`

### 37.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter43-stop4 | short | +0.000 | -2.6220 | -1.3300 | +0.019594 | ✅ / ✅ / ❌ |
| iter43-stop4 | mid | +0.000 | -1.1718 | +0.0900 | +0.057609 | ✅ / ✅ / ❌ |
| iter43-stop4 | long | +0.000 | -1.1048 | -0.1300 | +0.008361 | ✅ / ✅ / ❌ |

### 37.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 37.4 结论
- iter43 未通过门槛，判定 `drop`。
- 相比 iter40（`goal_stop_delta_deg=3.0`），iter43（`goal_stop_delta_deg=4.0`）在 short/mid 指标完全一致，long 仅有微小数值波动（`ΔLen -1.1054 -> -1.1048`、`ΔTime -0.1400 -> -0.1300`、`ΔCurv +0.008304 -> +0.008361`），未带来可观测增益。

## 三十八、2026-02-21 SSH-first 单变量 iter44（infer-only，runs=5，short/mid/long）

### 38.1 数据来源
- profile：`configs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
- infer：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151`
- infer run.json：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/configs/run.json`
- kpi（均值）：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/table2_kpis_raw.csv`

### 38.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter44-h35 | short | +0.000 | -2.3777 | -0.7600 | +0.044134 | ✅ / ✅ / ❌ |
| iter44-h35 | mid | +0.000 | -0.8283 | +0.7100 | +0.074414 | ✅ / ✅ / ❌ |
| iter44-h35 | long | -0.200 | -0.8253 | -0.1650 | +0.017628 | ❌ / ✅ / ❌ |

### 38.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=4, collision=1`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - mid：`reached=5`
  - long：`reached=5`

### 38.4 结论
- iter44 未通过门槛，判定 `drop`。
- 相比 iter40（`forest_adm_horizon=40`），iter44（`forest_adm_horizon=35`）在 short/mid/long 三套件均出现曲率回退，mid 时间回退到 `+0.7100`，且 long 成功率下降到 `0.8`，无可保留增益。

## 三十九、2026-02-21 SSH-first 单模块 iter45（终点判定拆分，infer-only，runs=5，short/long）

### 39.1 数据来源
- profile：`configs/repro_20260221_goal_terminal_tolerance_module_v1.json`
- remote self-check command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
- remote infer command：`ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_goal_terminal_tolerance_module_v1 --models runs/v6p3_smoke_ssh_ubuntu_zzh_20260219/train_20260220_110242/models"'`
- infer：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720`
- infer run.json：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/configs/run.json`
- kpi（均值）：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/table2_kpis_mean_raw.csv`
- kpi（逐回合）：`runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/table2_kpis_raw.csv`

### 39.2 指标对比（`CNN-DDQN - Hybrid A*-MPC`）
| 迭代 | 套件 | Δsuccess_rate | Δavg_path_length | Δpath_time_s | Δavg_curvature_1_m | 门槛检查（SR>= / Len< / Curv<） |
|---|---|---:|---:|---:|---:|---|
| iter45-goal-terminal-split | short | -0.800 | -3.8650 | -2.1700 | -0.068477 | ❌ / ✅ / ✅ |
| iter45-goal-terminal-split | long | -0.800 | +22.1077 | +18.9200 | +0.145456 | ❌ / ❌ / ❌ |

### 39.3 failure_reason 分布（runs=5）
- `CNN-DDQN`：
  - short：`reached=1, timeout=4`
  - long：`reached=1, timeout=4`
- `Hybrid A*-MPC`：
  - short：`reached=5`
  - long：`reached=5`

### 39.4 结论
- iter45 未通过门槛，判定 `drop`。
- 终点判定拆分后（`goal_tolerance_m=1.0`，`goal_terminal_tolerance_m=0.5`），short/long 成功率均从 `1.0` 下降到 `0.2`；long 的长度、时间、曲率均显著劣于 Hybrid，无可保留增益。
