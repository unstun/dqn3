# 工作区清理清单（2026-02-21）

## 1) 目标
- 把当前“看不清的改动”整理成可执行分组，不删除已有实验资产，不改算法行为。

## 2) 当前盘点（清理前）
- 已跟踪改动（tracked modified）：9 个。
- 未跟踪文件（untracked）：73 个。
- 结构分布：
  - 核心代码改动：5 个文件。
  - 核心文档改动：4 个文件。
  - 实验新增：`configs/repro_*` 67 个 + `configs/v6p3.json` 1 个 + `docs/versions/v6p3/*` 4 个。
  - 本地草稿：`.sisyphus/*` 1 个。

## 3) 保留分组（建议）

### A. 核心代码（建议保留，优先单独提交）
- `forest_vehicle_dqn/agents.py`
- `forest_vehicle_dqn/networks.py`
- `forest_vehicle_dqn/cli/train.py`
- `forest_vehicle_dqn/cli/infer.py`
- `forest_vehicle_dqn/env.py`

### B. 核心文档（建议保留，但与代码分开提交）
- `AGENTS.md`
- `README.md`
- `README.zh-CN.md`
- `docs/versions/README.md`

### C. 实验资产（建议保留，不要删）
- `configs/repro_20260219_*.json`
- `configs/repro_20260220_*.json`
- `configs/repro_20260221_*.json`
- `configs/v6p3.json`
- `docs/versions/v6p3/`

### D. 本地草稿（建议本地忽略，不进入仓库）
- `.sisyphus/`

## 4) 当前最关键问题（已处理）
- 门槛口径已统一为 `SR/Len/Curv`（`AGENTS.md`、`README.md`、`README.zh-CN.md` 已对齐）。
- `docs/versions/v6p3/RESULTS.md` 中 iter0~iter5 明确标注为“历史 Time 口径，仅回放”，iter14 起按 `SR/Len/Curv` 统一执行。

## 5) 推荐的提交切分（本轮执行）
- 第 1 批：核心代码 5 文件（只含算法实现）。
- 第 2 批：顶层文档 4 文件（README/AGENTS/索引）。
- 第 3 批：实验配置与 v6p3 留档（批量实验证据）。

## 6) 安全原则（本轮已执行）
- 不删除任何 `runs/`、`configs/repro_*`、`docs/versions/v6p3/*`。
- 不改算法逻辑，只做“可读性与可管理性”清理。

## 7) 配置状态标注（仅标注，不删除）

### 标注规则
- `[KEEP-MAIN]`：当前主配置/主入口，后续实验继续沿用。
- `[KEEP-REPRO]`：对照复现或固定样本配置，保留用于回放与审计。
- `[DROP-RESULT]`：已有记录显示未通过最终门槛，仅作历史留档，不作为下一轮候选。
- `[HOLD-HISTORY]`：早期探索配置，先保留，后续可再决定是否归档到冷存储。

### 本次标注（按模式）
- `[KEEP-MAIN]` `configs/v6p3.json`
- `[KEEP-REPRO]` `configs/repro_20260219_v6p3_cnn_ddqn_vs_hybrid_astar_mpc.json`
- `[KEEP-REPRO]` `configs/repro_20260219_cnn_ddqn_vs_hybrid_astar_mpc_rlfav_pairs_v1.json`
- `[KEEP-REPRO]` `configs/repro_20260219_forest_a_pairs_short20_rlfav_v1.json`
- `[KEEP-REPRO]` `configs/repro_20260219_forest_a_pairs_long20_rlfav_v1.json`
- `[DROP-RESULT]` `configs/repro_20260221_goal_terminal_tolerance_module_v1.json`（终点判定模块拆分复评，short/long 成功率降至 `0.2`）
- `[HOLD-HISTORY]` `configs/repro_20260219_hardcore_cnn_ddqn_smoke_*.json`
- `[DROP-RESULT]` `configs/repro_20260220_*.json`（对应 iter6+ 单变量链路，文档结论均为 drop）
- `[DROP-RESULT]` `configs/repro_20260221_*.json`（对应 iter41+ 与后续 infer-only 复评，文档结论均为 drop）

> 说明：`DROP-RESULT` 仅代表“当前实验结论不进入下一轮候选”，不执行删除。
