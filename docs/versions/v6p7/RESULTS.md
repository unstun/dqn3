# v6p7 结果

## 数据来源
- 配置：`configs/repro_20260224_v6p7_lenpush13_h60_topk10_mpneg007_od00205_v1.json`
- 模型：`runs/repro_20260223_v6p6_orig_retrain_v1/train_20260223_161857/models`
- short KPI：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_short_full20_v1/20260223_200430/table2_kpis_mean_raw.csv`
- long KPI：`runs/repro_20260223_v6p6_orig_lenpush13_h60_topk10_mpneg007_od00205_long_full20_v1/20260223_195815/table2_kpis_mean_raw.csv`

## 指标总表（runs=20）

| 套件 | 算法 | success_rate | avg_path_length | avg_curvature_1_m |
|---|---|---:|---:|---:|
| short | CNN-DDQN | 0.95 | 14.8545 | 0.094378 |
| short | Hybrid A*-MPC | 0.95 | 15.5513 | 0.111835 |
| long | CNN-DDQN | 0.90 | 32.5772 | 0.072983 |
| long | Hybrid A*-MPC | 0.90 | 32.7859 | 0.073414 |

## 门槛检查（short/long）

### short
- `success_rate(CNN) >= success_rate(Hybrid)`：`0.95 >= 0.95` ✅
- `avg_path_length(CNN) < avg_path_length(Hybrid)`：`14.8545 < 15.5513` ✅
- `avg_curvature_1_m(CNN) < avg_curvature_1_m(Hybrid)`：`0.094378 < 0.111835` ✅

### long
- `success_rate(CNN) >= success_rate(Hybrid)`：`0.90 >= 0.90` ✅
- `avg_path_length(CNN) < avg_path_length(Hybrid)`：`32.5772 < 32.7859` ✅
- `avg_curvature_1_m(CNN) < avg_curvature_1_m(Hybrid)`：`0.072983 < 0.073414` ✅

## 相对 v6p6 初始基线（candF）变化（CNN）

| 套件 | 指标 | v6p6 初始基线 | v6p7 最佳候选 | 变化（new-old） |
|---|---|---:|---:|---:|
| short | success_rate | 1.0000 | 0.9500 | -0.0500 |
| short | avg_path_length | 15.1981 | 14.8545 | -0.3436 |
| short | avg_curvature_1_m | 0.098347 | 0.094378 | -0.003969 |
| long | success_rate | 0.9000 | 0.9000 | +0.0000 |
| long | avg_path_length | 33.1435 | 32.5772 | -0.5663 |
| long | avg_curvature_1_m | 0.103369 | 0.072983 | -0.030386 |

## 结论
- `v6p7` 归档了当前最佳候选 `lenpush13-od00205`，在 short/long 两套件上均满足严格三指标门槛。
- 相比 `v6p6` 初始基线，主要收益体现在路径长度与曲率双下降，尤其 long 曲率从 `0.103369` 降到 `0.072983`。
