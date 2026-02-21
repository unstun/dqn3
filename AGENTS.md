# dqn/AGENTS.md（Ubuntu 24.04 + ros2py310）

> **作用域**：本文件适用于 `/home/sun/phdproject/dqn/dqn/**`。仓库通用说明见 `../AGENTS.md`。若冲突，以本文件为准。
> **Scope**: applies to `/home/sun/phdproject/dqn/dqn/**`. Repo-wide notes: `../AGENTS.md`. If conflict, this file wins.

## 0. 总原则（必须遵守）/ Core rules (must follow)

1) **先计划后动手 / Plan before action**

   - 写/改任何 文件前：必须先输出 3–7 步「实施计划」+「将改动的文件清单」+「风险点」+「验证方式」。
   - 输出计划后：默认等待你明确确认（例如“开始/实现/按计划执行”）。如你在当次任务中明确允许“自检后直接开始”，则在完成约定自检并通过后开始实际修改。
   - 未进入实施前，仅允许做非侵入式探索（读文件、搜索、运行不改代码的检查/测试）。
   - Before changing any *repo-tracked* file: output a 3–7 step plan + files-to-change list + risks + verification.
   - After the plan: wait for explicit user confirmation by default. If the user explicitly allows “start after self-check” for that task, begin once the agreed self-check passes.
   - Before implementation, exploration-only is allowed.
2) **小步提交 & 可回滚 / Small, reversible changes**

   - 每次改动尽量小、单一目的；避免“顺手重构/顺手格式化全仓库”。
   - 涉及大量文件/大范围行为变化：拆成多个可独立 review 的步骤。
   - Keep each change small and single-purpose; avoid opportunistic refactors or repo-wide formatting.
   - Split large changes into independently reviewable steps.
3) **最小高置信变更 / Minimal high-confidence change**

   - 修 bug：优先 “加失败测试 → 修复 → 全绿”。
   - 重构：必须保证行为不变（见 DoD），并说明如何验证。
   - Bugfix: prefer “failing test → fix → green”.
   - Refactor: preserve behavior; state how to verify it.
4) **默认不引入新依赖 / No new deps by default**

   - 未经明确说明，不新增依赖/不升级大版本。确需新增：先解释理由、替代方案、影响面。
   - Do not add dependencies or major upgrades unless explicitly approved; justify necessity and alternatives.
5) **称呼约定 / Addressing convention**

   - 每次回复默认以“`帅哥，`”开头（除非你明确要求不需要）。
   - Start responses with “`帅哥，`” by default unless the user asks otherwise.

5.1) **沟通口吻 & 标识符释义 / Communication tone & identifier glossing**

   - 默认用“研究生汇报”口吻：先说清楚我对问题的理解/假设与不确定性，再给可执行的步骤与验证方式；避免营销式/口号式表达。
   - 文本中首次出现不直观标识符（函数/类/变量/参数/CLI 选项/文件名等）时，在其后用括号补一句短解释（不超过 1 句）；重复出现可省略。
   - 示例：`epsilon`（ε-greedy 的探索率/随机动作概率）、`gamma`（折扣因子）、`rollout_agent(...)`（用当前策略在环境里采样轨迹/回合）、`--runs 20`（评测重复次数）。
   - Default to a "grad student report" tone: state understanding/assumptions/uncertainties first, then actionable steps + verification; avoid marketing/slogan-style wording.
   - On first mention of a non-obvious identifier (function/class/variable/arg/CLI flag/path, etc.), add a short parenthetical gloss (≤1 sentence); omit on repeats.
   - Examples: `epsilon` (epsilon-greedy exploration rate / random-action probability), `gamma` (discount factor), `rollout_agent(...)` (sample trajectories/episodes in the env with the current policy), `--runs 20` (number of evaluation repeats).
6) **可复现性（config）/ Reproducibility (configs)**

   - 默认规则：每次完成任何**代码改动**（含重构/性能优化/数值变更）后，都要新增一份“可复现 config”，保证你本人可复现（你可在当次任务中明确豁免）。纯文档改动默认不强制。
   - 推荐做法：在 `configs/` 新增 `repro_YYYYMMDD_<topic>.json`，并在其中记录：
     - 复现实验/自检命令（推荐 `conda run -n ros2py310 ...`）
     - 关键超参/seed、输入数据/地图、评估指标口径
     - 变更点摘要（可用 `_meta` 字段，避免被严格解析为 CLI 参数）
   - Default: after any **code change** (including refactors/perf tweaks/numerical changes), add a new reproducibility config (can be waived per-task by the user). Docs-only changes are optional.
   - Prefer `configs/repro_YYYYMMDD_<topic>.json` and record commands/hyperparams/metrics + a `_meta` summary.
7) **环境约束 / Environment**

   - 环境默认为 Ubuntu 24.04；Python 默认使用 conda env：`ros2py310`。
   - Default environment: Ubuntu 24.04; Python via conda env `ros2py310`.
8) **仓库研究目标 / Research north-star**

   - 最终目标：创新一个改进的深度强化学习运动规划方法，并与多类 baseline 对比（普通强化学习、以及传统算法+MPC）。
   - 当前思路：使用 CNN 表征（或 CNN+其他结构），并在 DDQN 上做可验证、可复现的改进；后续可变，但必须有实验支撑。
   - Goal: propose an improved deep-RL path-planning method and compare against multiple baselines (standard RL, classical planners, and classical+MPC).
   - Current direction: CNN representations + verifiable DDQN improvements; must be supported by reproducible experiments.
9) **学术定义合规（硬约束）/ Academic-definition compliance (hard requirement)**

   - 任何算法名/术语（如 DQN/DDQN/Double Q-learning、CNN 架构、Hybrid A*/RRT*、MPC 等）必须满足其学术/原论文定义；禁止“只改风格但不符合定义”的实现。
   - 若对定义/标准模糊：优先下载/整理对应论文 PDF 或官方实现仓库作为参考，并在说明中引用；建议放入 `paper/`（或记录可追溯链接/出处）。 github仓库可以单独建立文件夹
   - Any claimed algorithm/term must match the academic definition; do not label something “DDQN” unless it is DDQN.
   - If unclear: retrieve the paper / reference implementation and cite it; prefer storing PDFs under `paper/`.
10) **规则可追加 / Rules may evolve**

- 以上规则可随时追加；新增规则以最新说明为准。
- Rules can be extended; the newest rules take precedence.

11) **README 同步（训练/推理命令）/ README sync (train/infer commands)**

- 每次涉及代码或配置行为的改动后，默认同步更新 `README.md` 与 `README.zh-CN.md` 中“最新训练/推理命令”（含对应 profile 名）。
- 若命令未变化，也应明确检查并保持中英文两份 README 一致，避免漂移。
- After any code/config behavior change, update the "latest train/infer commands" in both `README.md` and `README.zh-CN.md` (including profile names).
- If commands are unchanged, still verify and keep both READMEs aligned to avoid drift.

12) **时间优先验证流程 / Time-first validation pipeline**

- 深度强化学习迭代默认采用两阶段流程：`self-check -> smoke -> full runs=20`。
- 未经明确说明，每轮先完成 smoke（短训练+短评测）再决定是否进入 full 评测，避免直接长时全量实验。
- 推荐 smoke 命令使用 `conda run -n ros2py310 ...`，并限制在可快速回路内完成。
- Use a two-stage loop by default: `self-check -> smoke -> full runs=20`; do not jump to long full evaluations unless smoke indicates clear progress.

13) **最终研究门槛（硬约束）/ Final research gate (hard requirement)**

- 最终结论必须在 `short/long` 双套件、各 `runs=20` 条件下汇报。
- 对标 `Hybrid A*-MPC` 时，`CNN-DDQN` 至少满足：
  - `success_rate(CNN-DDQN) >= success_rate(Hybrid A*-MPC)`
  - `avg_path_length(CNN-DDQN) < avg_path_length(Hybrid A*-MPC)`
  - `avg_curvature_1_m(CNN-DDQN) < avg_curvature_1_m(Hybrid A*-MPC)`
- 若任一套件未满足上述三条，视为未通过最终门槛。
- Final claims require short/long suites with `runs=20` each, and the above three inequalities against `Hybrid A*-MPC`.

14) **推理期策略口径（命名必须一致）/ Inference policy regimes (naming must match implementation)**

- 本仓库允许在**推理阶段**使用 `admissible-action masking` / 安全过滤 / `top-k` 重选 / `stop override` / replacement / fallback / planner(如 A*/MPC) takeover 等混合策略，以提升成功率与安全性。
- 但必须显式区分并正确命名（论文/文档/版本留档必须与实现一致）：
  - `strict-argmax`（等价于旧口径 strict no-fallback）：推理阶段必须使用纯 `argmax(Q)` 直接出动作；允许计算 mask 仅用于统计/诊断，但不得影响最终动作。
  - `shielded` / `masked` / `hybrid`：推理期允许上述干预（masking/top-k/override/replacement/fallback/takeover 等）；此时不得宣称 `strict-argmax` / strict no-fallback。
- 训练期仍可使用合法数据筛选/课程/辅助损失；若推理期启用干预，必须在 config 与版本四件套中写清楚具体策略与开关。

- This repo allows inference-time hybrid policies (e.g., admissible-action masking / safety filtering / top-k retry / stop override / replacement / fallback / planner takeover) to improve safety and success rate.
- You MUST name the regime honestly and keep docs/papers/archives consistent with the implementation:
  - `strict-argmax` (same as the legacy "strict no-fallback" label): inference must be pure `argmax(Q)`; masks may be computed for logging/diagnostics only, but must NOT affect the executed action.
  - `shielded` / `masked` / `hybrid`: inference-time interventions are enabled; you must NOT claim `strict-argmax` / strict no-fallback in this case.

15) **版本命名与留档（硬约束）/ Versioning & logging (hard requirement)**

- 版本命名统一采用 `vxpx`：**大改动**执行 `v+1`；**小改动**执行 `p+1`。
- 每个版本必须使用独立文件夹：`docs/versions/<version>/`。
- 每版至少包含：`README.md`（版本总结）、`CHANGES.md`（具体改动）、`RESULTS.md`（结果对比）、`runs/README.md`（对应 run 路径与口径）。
- 每个版本必须写 MD 留档（方法、详细的修改的地方、参数、命令、结果、结论、下一步）。
- 推荐在新一轮开始前先读取上一版本留档，防止重复试验与口径漂移。

15.1) **版本更新前 GitHub 快照（硬约束）/ GitHub snapshot before version bump (hard requirement)**

- 适用范围：任何准备发布新版本（`vxpx`）的代码/配置改动，在**进入实施**之前。
- 开始实施前必须确保 `git status`（工作区状态）为 clean；若不 clean，先 `git add/commit`（提交本地改动形成可回退点）或 `git stash`（临时存放改动）处理到 clean。
- 必须执行 `git push`（推送当前分支到远端 `origin`）并确认成功后，才允许开始改代码/改配置/创建新版本目录。
- 推荐：同时打快照 tag（`git tag -a <version>-pre -m "pre-change snapshot"`）并 `git push --tags`（推送标签），便于一键回退。
- 若 `git push`/`git push --tags` 失败：立即停止实施，先排查 SSH/权限/网络/远端分支保护等问题，确保远端有可回退快照。

16) **版本归档标准（执行细则，硬约束）/ Archive standard (operational, hard requirement)**

- 适用范围：`v1` 起全部版本（含历史整理与后续新增）。
- 目录结构必须是：`docs/versions/<version>/`；禁止仅保留单文件 `docs/versions/<version>.md` 作为正式留档。
- 每个版本目录必须包含且仅少不了以下四件套：
  - `README.md`：版本目标、方法摘要、关键命令、代表 run、结论、下一步。
  - `CHANGES.md`：相对上一版的代码/配置改动明细（推荐 `old -> new` 口径）与受影响文件清单。
  - `RESULTS.md`：`table2_kpis_mean_raw.csv` 来源路径、short/long 指标、基线对比、门槛检查、failure_reason 分布。
  - `runs/README.md`：代表 run 的 `run_dir/run_json/kpi` 路径，以及该版本可追溯 run 列表。
- 归档入口统一为仓库根目录 `README.md` 中“版本总索引（v1 → ...）”；`docs/versions/README.md` 作为子目录镜像索引同步维护。
- 指标与路径必须可追溯到真实文件；禁止编造历史结果。无法确认的数据必须写 `N/A` 并注明原因。
- `docs/versions/README.md` 必须同步更新（版本号、目录路径、short/long 最佳 SR、baseline、状态）。
- 历史版本整理时，允许保持算法不变，仅做文档结构与口径标准化；不得借机改写实验结论。
- 归档语言要求：`docs/versions/**` 下版本留档四件套默认必须使用中文撰写（含 `README.md`、`CHANGES.md`、`RESULTS.md`、`runs/README.md`）。
- 仅当你明确要求时，才允许对应版本留档使用英文或中英双语。
- 为保证可执行与可复现，命令行、文件路径、参数名、代码标识符可保留英文原文，不要求翻译。
- 每次运行完都要求归档：任何一次运行（含 `self-check`、`smoke`、`full`、训练命令、推理命令）结束后，必须在同一工作轮次内更新对应版本留档。
- 最小归档内容：在对应 `docs/versions/<version>/` 四件套中至少记录本次运行命令、`run_dir`、`run_json`、`kpi` 路径、short/long 关键指标与 `failure_reason` 分布（若该次运行产出该字段）。
- 运行失败也必须归档：若结果缺失，必须写 `N/A` 并注明失败原因（如报错中断、超时、人工终止）。

17) **v9+ 追加流程（硬约束）/ v9+ append workflow (hard requirement)**

- 新版本（`v9` 及后续 `vxpx`）创建时，必须在同一轮提交内同时完成三处更新：
  1. 新建 `docs/versions/<version>/` 四件套。
  2. 更新根目录 `README.md` 的“版本总索引”。
  3. 更新 `docs/versions/README.md` 镜像索引。
- 版本索引必须显式记录：版本号、目录、主 config、关键 run、short/long 最佳 SR、基线 SR、状态。
- `config ↔ runs` 映射必须锁定到真实路径；若该版本仅有 baseline-only（`--skip-rl`）输出，必须在 `RESULTS.md` 与 `runs/README.md` 明确标注，并将 RL 指标写为 `N/A`。
- 若不存在独立 config（仅有 `--profile ... --out ...` 变体运行），必须在版本留档说明“继承 profile + argv 覆盖”并引用对应 `run.json`。

18) **SSH 远端实验强制流程（ubuntu-zzh，硬约束）/ SSH-first experiment flow (ubuntu-zzh, hard requirement)**

- 所有实验（`self-check`、`smoke`、`full`、训练、推理）必须先通过 SSH 在 `ubuntu-zzh` 执行；不允许把本地直跑结果作为正式结论。
- 若本机未配置 `Host ubuntu-zzh`，允许在命令中显式添加 `-o HostName=<IP> -o User=<user> -o IdentityFile=<key>` 做临时覆盖，但逻辑上仍按 `ubuntu-zzh` 通道执行。
- 每次远端运行完成后，必须把 `runs/<out>/` 同步回本仓库，再更新 `README.md` 与 `AGENTS.md`（至少记录命令、`run_dir`、`run_json`、`kpi` 路径和关键指标）。
- 最近一次已同步示例（2026-02-20）：
  - smoke: `runs/v6p3_smoke_ssh_ubuntu_zzh_20260219/train_20260220_110242`
  - full: `runs/v6p3_full_ssh_ubuntu_zzh_20260219/train_20260220_110939`
  - iter2（dueling）:
    - train run_dir: `runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501`
    - infer run_dir: `runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449`
    - train run_json: `runs/hardcore_smoke_v6p3_temporal_dueling_v1/train_20260220_125501/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_temporal_dueling_v1_eval/20260220_130449/table2_kpis_mean_raw.csv`
    - short/long 关键指标：short `ΔSR=-0.200, ΔLen=-0.1107, ΔTime=+1.9875`；long `ΔSR=-0.400, ΔLen=+13.5322, ΔTime=+19.5300`
  - iter3（aux_admissibility_lambda=0.1）:
    - train run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124`
    - infer run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928`
    - train run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_temporal_auxadm_v1/train_20260220_131124/infer/20260220_131928/table2_kpis_mean_raw.csv`
    - short/long 关键指标：short `ΔSR=-0.200, ΔLen=+5.4263, ΔTime=+3.5500`；long `ΔSR=+0.000, ΔLen=+17.4513, ΔTime=+12.0300`
  - iter4（继承 iter3 profile + argv 覆盖 `forest_reward_k_t=0.20`）:
    - train run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246`
    - infer run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012`
    - train run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1/train_20260220_132246/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_temporal_auxadm_kt020_v1_eval/20260220_133012/table2_kpis_mean_raw.csv`
    - short/long 关键指标：short `ΔSR=-0.400, ΔLen=+3.1446, ΔTime=+2.4667`；long `ΔSR=+0.000, ΔLen=+21.4181, ΔTime=+11.7500`
  - iter5（单变量：`cnn_control_lstm=false -> true`）:
    - train run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835`
    - infer run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643`
    - train run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1/train_20260220_140835/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_temporal_auxadm_lstm_v1_eval/20260220_141643/table2_kpis_mean_raw.csv`
    - short/long 关键指标：short `ΔSR=-0.200, ΔLen=+6.8288, ΔTime=+6.9750`；long `ΔSR=+0.000, ΔLen=+28.1549, ΔTime=+16.4400`
  - iter6（固定 `goal_tolerance_m=1.0` 复评 `kdelta17`）:
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p2p1 --models runs/hardcore_smoke_v6p2p1_kdelta17_v1/train_20260220_153753/models --out hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1"'`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1/20260220_171858`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1/20260220_171858/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kdelta17_v1_eval_gtol1/20260220_171858/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=+0.2733, ΔTime=+2.4900, ΔCurv=+0.085693`；mid `ΔSR=-0.400, ΔLen=-0.9139, ΔTime=+0.2633, ΔCurv=+0.046367`；long `ΔSR=+0.000, ΔLen=+0.9742, ΔTime=+1.3700, ΔCurv=+0.100965`
  - iter7（固定 `goal_tolerance_m=1.0` 复评 `kjerkdot002`）:
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p2p1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_v1/train_20260220_154501/models --out hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1"'`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1/20260220_172434`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1/20260220_172434/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_gtol1/20260220_172434/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=-1.2912, ΔTime=-0.2000, ΔCurv=-0.001931`；mid `ΔSR=+0.000, ΔLen=+1.6558, ΔTime=+2.0600, ΔCurv=+0.044993`；long `ΔSR=+0.000, ΔLen=+0.8634, ΔTime=+1.0700, ΔCurv=+0.069156`
  - iter8（单变量：`demo_lambda: 8.0 -> 10.0`）:
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile v6p2p1 --demo-lambda 10.0 --out hardcore_smoke_v6p2p1_demolambda10_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile v6p2p1 --models runs/hardcore_smoke_v6p2p1_demolambda10_v1/train_20260220_172633/models --out hardcore_smoke_v6p2p1_demolambda10_v1_eval"'`
    - train run_dir: `runs/hardcore_smoke_v6p2p1_demolambda10_v1/train_20260220_172633`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_demolambda10_v1_eval/20260220_173314`
    - train run_json: `runs/hardcore_smoke_v6p2p1_demolambda10_v1/train_20260220_172633/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_demolambda10_v1_eval/20260220_173314/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_demolambda10_v1_eval/20260220_173314/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=+14.2185, ΔTime=+17.3000, ΔCurv=+0.058761`；mid `ΔSR=-0.400, ΔLen=+0.4817, ΔTime=+0.7800, ΔCurv=+0.037373`；long `ΔSR=-0.200, ΔLen=+4.2839, ΔTime=+7.4800, ΔCurv=+0.147371`
  - iter9（单变量：`per_boost_stuck: 0.0 -> 0.25`）:
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_perstuck025_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_perstuck025_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/models"'`
    - train run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923`
    - infer run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/infer/20260220_175801`
    - train run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/infer/20260220_175801/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_temporal_auxadm_perstuck025_v1/train_20260220_174923/infer/20260220_175801/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.400, ΔLen=+7.6033, ΔTime=+5.2500, ΔCurv=+0.113559`；mid `ΔSR=-0.600, ΔLen=+9.6855, ΔTime=+6.8050, ΔCurv=+0.113894`；long `ΔSR=-0.200, ΔLen=+21.9580, ΔTime=+12.5425, ΔCurv=+0.178721`
  - iter10（单变量：`forest_reward_k_kappa: 0.20 -> 0.35`）:
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_kkappa035_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_kkappa035_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/models"'`
    - train run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240`
    - infer run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/infer/20260220_183021`
    - train run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/infer/20260220_183021/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_temporal_auxadm_kkappa035_v1/train_20260220_182240/infer/20260220_183021/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=+8.1029, ΔTime=+7.6375, ΔCurv=+0.197484`；mid `ΔSR=+0.000, ΔLen=+16.5516, ΔTime=+12.4000, ΔCurv=+0.192980`；long `ΔSR=-0.400, ΔLen=+26.4317, ΔTime=+20.4133, ΔCurv=+0.209274`
  - iter11（单变量：`forest_expert_exploration: false -> true`）:
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/models"'`
    - train run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652`
    - infer run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/infer/20260220_184328`
    - train run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/infer/20260220_184328/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_v1/train_20260220_183652/infer/20260220_184328/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.600, ΔLen=+8.5769, ΔTime=+4.0250, ΔCurv=+0.013541`；mid `ΔSR=-0.600, ΔLen=+14.8181, ΔTime=+11.5300, ΔCurv=+0.066527`；long `ΔSR=-0.400, ΔLen=+24.1104, ΔTime=+18.9467, ΔCurv=+0.148825`
  - iter12（单变量：`forest_expert_prob_start: 0.70 -> 0.90`）:
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/models"'`
    - train run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708`
    - infer run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/infer/20260220_185348`
    - train run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/infer/20260220_185348/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_v1/train_20260220_184708/infer/20260220_185348/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=+9.4504, ΔTime=+6.6300, ΔCurv=+0.098877`；mid `ΔSR=+0.000, ΔLen=+17.0660, ΔTime=+14.1200, ΔCurv=+0.192016`；long `ΔSR=-0.400, ΔLen=+22.7286, ΔTime=+24.0633, ΔCurv=+0.228503`
  - iter13（单变量：`forest_demo_pretrain_early_stop_sr: 0.50 -> 0.95`）:
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1 --models runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/models"'`
    - train run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726`
    - infer run_dir: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/infer/20260220_190359`
    - train run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/infer/20260220_190359/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_temporal_auxadm_expertmix_pstart090_pretrain95_v1/train_20260220_185726/infer/20260220_190359/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=+2.9500, ΔTime=+7.7300, ΔCurv=+0.283662`；mid `ΔSR=-0.200, ΔLen=+14.2731, ΔTime=+22.7300, ΔCurv=+0.471229`；long `ΔSR=-0.800, ΔLen=+32.3369, ΔTime=+21.1300, ΔCurv=+0.217925`
  - iter14（以 iter7 为锚点单变量：`forest_reward_k_delta: 1.5 -> 1.6`）:
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756/models"'`
    - train run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339`
    - train run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1/train_20260220_191756/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta16_v1_eval/20260220_192339/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=-1.0105, ΔTime=-0.6375, ΔCurv=+0.050395`；mid `ΔSR=+0.000, ΔLen=+0.0473, ΔTime=+0.2200, ΔCurv=+0.058223`；long `ΔSR=-0.200, ΔLen=+1.8267, ΔTime=+1.5925, ΔCurv=+0.099700`
  - iter15（以 iter7 为锚点单变量，仅推理：`forest_min_progress_m: 0.01 -> 0.0`）:
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_infer_kjerkdot002_minprog0_v1"'`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0/20260220_194319/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=-1.2912, ΔTime=-0.2000, ΔCurv=-0.001931`；mid `ΔSR=+0.000, ΔLen=+1.6601, ΔTime=+2.1100, ΔCurv=+0.049692`；long `ΔSR=-0.200, ΔLen=+0.5252, ΔTime=+0.8300, ΔCurv=+0.063114`
  - iter16（以 iter7 为锚点单变量：`per_beta_steps: 0 -> 18000`）:
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta18000_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/models"'`
    - train run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639`
    - train run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1/train_20260220_195042/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta18000_v1_eval/20260220_195639/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=-1.1226, ΔTime=-0.6875, ΔCurv=+0.034446`；mid `ΔSR=-0.200, ΔLen=+1.3755, ΔTime=+4.0300, ΔCurv=+0.069245`；long `ΔSR=+0.000, ΔLen=+1.7113, ΔTime=+5.4100, ΔCurv=+0.096009`
  - iter17（以 iter7 为锚点单变量：`per_eps_demo: 3.0 -> 2.0`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/models"'`
    - train run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525`
    - train run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1/train_20260220_200901/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perepsdemo2_v1_eval/20260220_201525/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=-1.0835, ΔTime=-0.6625, ΔCurv=+0.022110`；mid `ΔSR=-0.200, ΔLen=+0.3474, ΔTime=+0.4675, ΔCurv=+0.042381`；long `ΔSR=-0.400, ΔLen=+3.4743, ΔTime=+7.3800, ΔCurv=+0.123238`
  - iter18（以 iter7 为锚点单变量：`per_alpha: 0.4 -> 0.3`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_peralpha030_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/models"'`
    - train run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046`
    - train run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1/train_20260220_202359/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_peralpha030_v1_eval/20260220_203046/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=+2.2200, ΔTime=+8.1300, ΔCurv=+0.163429`；mid `ΔSR=-0.200, ΔLen=+3.1837, ΔTime=+6.6050, ΔCurv=+0.112781`；long `ΔSR=+0.000, ΔLen=+2.0088, ΔTime=+1.7900, ΔCurv=+0.140018`
  - iter19（以 iter7 为锚点单变量：`demo_lambda: 8.0 -> 6.0`）:
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_demolambda6_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/models --out hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval"'`
    - train run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847`
    - train run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1/train_20260220_205159/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_demolambda6_v1_eval/20260220_205847/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.400, ΔLen=-2.1082, ΔTime=-1.0833, ΔCurv=-0.033810`；mid `ΔSR=-0.200, ΔLen=-0.1574, ΔTime=+2.0050, ΔCurv=+0.053324`；long `ΔSR=-0.400, ΔLen=+0.8991, ΔTime=+2.3133, ΔCurv=+0.064787`
  - iter20（以 iter7 为锚点单变量：`n_step: 0 -> 3`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_nstep3_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/models --out hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval"'`
    - train run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918`
    - train run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1/train_20260220_211229/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_nstep3_v1_eval/20260220_211918/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=+3.4283, ΔTime=+4.6250, ΔCurv=+0.094259`；mid `ΔSR=-0.400, ΔLen=+1.8184, ΔTime=+3.7633, ΔCurv=+0.072498`；long `ΔSR=-0.800, ΔLen=+2.9520, ΔTime=+3.8800, ΔCurv=+0.082539`
  - iter21（以 iter7 为锚点单变量：`per_beta_steps: 0 -> 9000`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta9000_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_perbeta9000_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539/models --out hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval"'`
    - train run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152`
    - train run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1/train_20260220_214539/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_perbeta9000_v1_eval/20260220_215152/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.400, ΔLen=-2.3091, ΔTime=-1.1833, ΔCurv=+0.011402`；mid `ΔSR=-0.200, ΔLen=+2.4022, ΔTime=+10.0050, ΔCurv=+0.068140`；long `ΔSR=-0.600, ΔLen=+2.7409, ΔTime=+1.9800, ΔCurv=+0.127167`
  - iter22（以 iter7 为锚点单变量，仅推理：`forest_min_progress_m: 0.01 -> 0.005`）:
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_infer_kjerkdot002_minprog0005_v1"'`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_v1_eval_minprog0005/20260220_222008/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=-1.2912, ΔTime=-0.2000, ΔCurv=-0.001931`；mid `ΔSR=+0.000, ΔLen=+1.6660, ΔTime=+2.0900, ΔCurv=+0.049762`；long `ΔSR=-0.200, ΔLen=+0.6902, ΔTime=+0.8800, ΔCurv=+0.064975`
  - iter23（以 `repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_v1` 为锚点单变量，仅推理：`goal_stop_delta_deg: 3.0 -> 5.0`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1"'`
    - infer run_dir: `runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417`
    - infer run_json: `runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/configs/run.json`
    - kpi: `runs/repro_20260220_v6p2p1_infer_minprog_neg002_goaltol20_h40_stop5_v1/20260220_223417/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=-2.1582, ΔTime=-1.0375, ΔCurv=-0.017899`；mid `ΔSR=+0.000, ΔLen=-0.6153, ΔTime=+0.6300, ΔCurv=+0.070544`；long `ΔSR=+0.000, ΔLen=-0.5872, ΔTime=+0.0800, ΔCurv=+0.007390`
    - 备注：与父 profile（`...goaltol20_h40_v1`）结果完全一致，`goal_stop_delta_deg` 放宽未带来可观测变化。
  - iter24（以 iter7 为锚点单变量：`forest_reward_k_delta: 1.5 -> 1.4`）:
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --forest-reward-k-delta 1.4 --out hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p2p1_kjerkdot002_kdelta16_v1 --models runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/models --out hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval"'`
    - train run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403`
    - infer run_dir: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009`
    - train run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1/train_20260220_225403/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p2p1_kjerkdot002_kdelta14_v1_eval/20260220_230009/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-1.0569, ΔTime=-0.3900, ΔCurv=+0.016018`；mid `ΔSR=-0.200, ΔLen=+0.3507, ΔTime=+0.2300, ΔCurv=+0.021342`；long `ΔSR=-0.200, ΔLen=-0.1226, ΔTime=+0.5800, ΔCurv=+0.044549`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=4, timeout=1`；long `reached=4, timeout=1`
    - 结论：未通过门槛，drop。
  - iter25（以 `repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed020_v1` 为锚点单变量，仅推理：`goal_stop_speed_m_s: 0.20 -> 0.25`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1"'`
    - infer run_dir: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615`
    - infer run_json: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/configs/run.json`
    - kpi: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_v1/20260220_233615/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6342, ΔTime=-1.3300, ΔCurv=+0.020555`；mid `ΔSR=+0.000, ΔLen=-1.1599, ΔTime=+0.3000, ΔCurv=+0.067915`；long `ΔSR=+0.000, ΔLen=-1.0481, ΔTime=-0.1100, ΔCurv=+0.008201`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter26（以 iter25 为锚点单变量，仅推理：`infer.forest_min_od_m: 0.02 -> 0.0005`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1"'`
    - infer run_dir: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014`
    - infer run_json: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/configs/run.json`
    - kpi: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod0005_v1/20260221_000014/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.5793, ΔTime=-1.2700, ΔCurv=+0.024839`；mid `ΔSR=-0.200, ΔLen=+0.2332, ΔTime=+6.6550, ΔCurv=+0.082897`；long `ΔSR=-0.200, ΔLen=-0.7387, ΔTime=+0.2475, ΔCurv=+0.023740`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=4, timeout=1`；long `reached=4, collision=1`
    - 结论：未通过门槛，drop。
  - iter27（以 iter25 为锚点单变量，仅推理：`infer.goal_tolerance_m: 2.5 -> 3.0`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1"'`
    - infer run_dir: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946`
    - infer run_json: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/configs/run.json`
    - kpi: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol30_h40_stopspeed025_v1/20260221_002946/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=-3.6040, ΔTime=-1.7750, ΔCurv=+0.016947`；mid `ΔSR=+0.000, ΔLen=-1.6124, ΔTime=+0.0500, ΔCurv=+0.068318`；long `ΔSR=+0.000, ΔLen=-1.3131, ΔTime=-0.2700, ΔCurv=+0.008261`
    - failure_reason（CNN-DDQN）：short `reached=4, collision=1`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter28（以 iter25 为锚点单变量，仅推理：`infer.goal_stop_delta_deg: 3.0 -> 2.0`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1"'`
    - infer run_dir: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850`
    - infer run_json: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/configs/run.json`
    - kpi: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_stop2_v1/20260221_004850/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.7318, ΔTime=-1.6000, ΔCurv=+0.020961`；mid `ΔSR=+0.000, ΔLen=-1.1599, ΔTime=+0.3000, ΔCurv=+0.067915`；long `ΔSR=+0.000, ΔLen=-1.0481, ΔTime=-0.1100, ΔCurv=+0.008201`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter29（以 iter25 为锚点单变量，仅推理：`infer.goal_stop_speed_m_s: 0.25 -> 0.30`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1"'`
    - infer run_dir: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249`
    - infer run_json: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/configs/run.json`
    - kpi: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed030_v1/20260221_011249/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6339, ΔTime=-1.3300, ΔCurv=+0.020621`；mid `ΔSR=+0.000, ΔLen=-1.1533, ΔTime=+0.3300, ΔCurv=+0.067999`；long `ΔSR=+0.000, ΔLen=-1.0513, ΔTime=-0.1200, ΔCurv=+0.008256`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter30（以 iter25 为锚点单变量，仅推理：`infer.forest_min_od_m: 0.02 -> 0.001`）:
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113`
    - infer run_json: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/configs/run.json`
    - kpi: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod001_v1/20260221_014113/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.5793, ΔTime=-1.2700, ΔCurv=+0.024839`；mid `ΔSR=-0.200, ΔLen=+0.2149, ΔTime=+6.6425, ΔCurv=+0.082388`；long `ΔSR=+0.000, ΔLen=+0.4192, ΔTime=+1.7200, ΔCurv=+0.026110`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=4, timeout=1`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter31（以 iter25 为锚点单变量，仅推理：`infer.forest_min_od_m: 0.02 -> 0.005`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959`
    - infer run_json: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/configs/run.json`
    - kpi: `runs/repro_20260220_v6p2p1_infer_minprog_neg005_goaltol25_h40_stopspeed025_minod005_v1/20260221_015959/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.5793, ΔTime=-1.2700, ΔCurv=+0.024839`；mid `ΔSR=+0.000, ΔLen=-0.1306, ΔTime=+5.7500, ΔCurv=+0.107921`；long `ΔSR=+0.000, ΔLen=-0.5369, ΔTime=+0.9900, ΔCurv=+0.045249`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter32（以 iter25 为锚点单变量，仅推理：`infer.forest_min_progress_m: -0.05 -> -0.03`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255`
    - infer run_json: `runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/configs/run.json`
    - kpi: `runs/repro_20260220_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_v1/20260221_021255/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6208, ΔTime=-1.3300, ΔCurv=+0.019560`；mid `ΔSR=+0.000, ΔLen=-1.1017, ΔTime=+0.3300, ΔCurv=+0.069576`；long `ΔSR=+0.000, ΔLen=-0.9498, ΔTime=-0.1200, ΔCurv=+0.007490`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter33（以 iter32 为锚点单变量，仅推理：`infer.forest_min_od_m: 0.02 -> 0.03`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559`
    - infer run_json: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/configs/run.json`
    - kpi: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod003_v1/20260221_023559/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6040, ΔTime=-1.3200, ΔCurv=+0.018609`；mid `ΔSR=+0.000, ΔLen=-0.7769, ΔTime=+0.9700, ΔCurv=+0.100912`；long `ΔSR=-0.200, ΔLen=-0.8771, ΔTime=-0.1650, ΔCurv=+0.012065`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=4, timeout=1`
    - 结论：未通过门槛，drop。
  - iter34（以 iter32 为锚点单变量，仅推理：`infer.forest_min_od_m: 0.02 -> 0.025`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158`
    - infer run_json: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/configs/run.json`
    - kpi: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0025_v1/20260221_030158/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6208, ΔTime=-1.3300, ΔCurv=+0.019560`；mid `ΔSR=+0.000, ΔLen=-0.9845, ΔTime=+0.7100, ΔCurv=+0.071521`；long `ΔSR=-0.200, ΔLen=-0.5702, ΔTime=-0.0025, ΔCurv=+0.016168`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=4, collision=1`
    - 结论：未通过门槛，drop。
  - iter35（以 iter34 为锚点单变量，仅推理：`infer.forest_min_od_m: 0.025 -> 0.019`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857`
    - infer run_json: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/configs/run.json`
    - kpi: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0019_v1/20260221_032857/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6133, ΔTime=-1.3200, ΔCurv=+0.018468`；mid `ΔSR=+0.000, ΔLen=-0.9376, ΔTime=+0.9800, ΔCurv=+0.068749`；long `ΔSR=+0.000, ΔLen=-0.3637, ΔTime=+0.2000, ΔCurv=+0.017812`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter36（以 iter35 为锚点单变量，仅推理：`infer.forest_min_od_m: 0.019 -> 0.021`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837`
    - infer run_json: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/configs/run.json`
    - kpi: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed025_minod0021_v1/20260221_034837/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6208, ΔTime=-1.3300, ΔCurv=+0.019560`；mid `ΔSR=+0.000, ΔLen=-1.1377, ΔTime=+0.1100, ΔCurv=+0.057419`；long `ΔSR=+0.000, ΔLen=-0.9498, ΔTime=-0.1200, ΔCurv=+0.007490`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter37（以 iter36 为锚点单变量，仅推理：`infer.goal_stop_speed_m_s: 0.25 -> 0.30`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658`
    - infer run_json: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/configs/run.json`
    - kpi: `runs/repro_20260221_v6p2p1_infer_minprog_neg003_goaltol25_h40_stopspeed030_minod0021_v1/20260221_085658/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6186, ΔTime=-1.3200, ΔCurv=+0.019617`；mid `ΔSR=+0.000, ΔLen=-1.1350, ΔTime=+0.1200, ΔCurv=+0.057460`；long `ΔSR=+0.000, ΔLen=-0.9509, ΔTime=-0.1200, ΔCurv=+0.007576`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter38（以 iter36 为锚点单变量，仅推理：`infer.forest_min_progress_m: -0.03 -> -0.02`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702`
    - infer run_json: `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/configs/run.json`
    - kpi: `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol25_h40_stopspeed025_minod0021_v1/20260221_093702/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6208, ΔTime=-1.3300, ΔCurv=+0.019560`；mid `ΔSR=+0.000, ΔLen=-1.0987, ΔTime=+0.1500, ΔCurv=+0.054722`；long `ΔSR=+0.000, ΔLen=-0.9498, ΔTime=-0.1200, ΔCurv=+0.007490`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter39（以 iter38 为锚点单变量，仅推理：`infer.goal_tolerance_m: 2.5 -> 1.0`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912`
    - infer run_json: `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/configs/run.json`
    - kpi: `runs/repro_20260221_v6p2p1_infer_minprog_neg002_goaltol10_h40_stopspeed025_minod0021_v1/20260221_095912/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-0.5911, ΔTime=+0.5700, ΔCurv=+0.054146`；mid `ΔSR=+0.000, ΔLen=+0.2831, ΔTime=+0.9900, ΔCurv=+0.052398`；long `ΔSR=+0.000, ΔLen=+0.1027, ΔTime=+0.7300, ΔCurv=+0.016759`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter40（以 iter38 为锚点单变量，仅推理：`infer.forest_min_progress_m: -0.02 -> -0.04`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613`
    - infer run_json: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/configs/run.json`
    - kpi: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_v1/20260221_102613/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6220, ΔTime=-1.3300, ΔCurv=+0.019594`；mid `ΔSR=+0.000, ΔLen=-1.1718, ΔTime=+0.0900, ΔCurv=+0.057609`；long `ΔSR=+0.000, ΔLen=-1.1054, ΔTime=-0.1400, ΔCurv=+0.008304`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop。
  - iter41（单模块：启用 `Munchausen-DQN`，train+infer）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260220_hardcore_cnn_ddqn_smoke_v6p3_munchausen_v1 --models runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/models --out hardcore_smoke_v6p3_munchausen_v1_eval"'`
    - train run_dir: `runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656`
    - infer run_dir: `runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252`
    - train run_json: `runs/hardcore_smoke_v6p3_munchausen_v1/train_20260221_115656/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_munchausen_v1_eval/20260221_120252/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-0.8100, ΔTime=-0.2200, ΔCurv=-0.024898`；mid `ΔSR=-0.200, ΔLen=+1.9877, ΔTime=+3.5425, ΔCurv=+0.020388`；long `ΔSR=-0.400, ΔLen=+3.5508, ΔTime=+4.0100, ΔCurv=+0.029146`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=4, timeout=1`；long `reached=3, timeout=2`
    - 结论：未通过门槛，drop。
  - iter42（单模块：`cnn-ddqn -> cnn-pddqn`，保留 `Munchausen-DQN`，train+infer）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote train command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --profile repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_hardcore_cnn_pddqn_smoke_v6p3_munchausen_v1 --models runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/models --out hardcore_smoke_v6p3_pddqn_munchausen_v1_eval"'`
    - train run_dir: `runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911`
    - infer run_dir: `runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523`
    - train run_json: `runs/hardcore_smoke_v6p3_pddqn_munchausen_v1/train_20260221_131911/configs/run.json`
    - infer run_json: `runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/configs/run.json`
    - kpi: `runs/hardcore_smoke_v6p3_pddqn_munchausen_v1_eval/20260221_132523/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=-0.200, ΔLen=+0.1707, ΔTime=+1.4125, ΔCurv=+0.099053`；mid `ΔSR=-0.200, ΔLen=+2.6254, ΔTime=+3.2050, ΔCurv=+0.088106`；long `ΔSR=-0.600, ΔLen=+6.8958, ΔTime=+6.7600, ΔCurv=+0.117315`
    - failure_reason（CNN-DDQN）：short `reached=4, collision=1`；mid `reached=4, collision=1`；long `reached=2, timeout=3`
    - 结论：未通过门槛，drop。
  - iter43（以 iter40 为锚点单变量，仅推理：`infer.goal_stop_delta_deg: 3.0 -> 4.0`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548`
    - infer run_json: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/configs/run.json`
    - kpi: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h40_stopspeed025_minod0021_stop4_v1/20260221_153548/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.6220, ΔTime=-1.3300, ΔCurv=+0.019594`；mid `ΔSR=+0.000, ΔLen=-1.1718, ΔTime=+0.0900, ΔCurv=+0.057609`；long `ΔSR=+0.000, ΔLen=-1.1048, ΔTime=-0.1300, ΔCurv=+0.008361`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=5`
    - 结论：未通过门槛，drop（相较 iter40 几乎无变化，`goal_stop_delta_deg` 放宽未带来可观测增益）。
  - iter44（以 iter40 为锚点单变量，仅推理：`infer.forest_adm_horizon: 40 -> 35`）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1 --models runs/v6p2p1/train_20260218_193400/models"'`
    - infer run_dir: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151`
    - infer run_json: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/configs/run.json`
    - kpi: `runs/repro_20260221_v6p2p1_infer_minprog_neg004_goaltol25_h35_stopspeed025_minod0021_v1/20260221_162151/table2_kpis_mean_raw.csv`
    - short/mid/long 关键指标：short `ΔSR=+0.000, ΔLen=-2.3777, ΔTime=-0.7600, ΔCurv=+0.044134`；mid `ΔSR=+0.000, ΔLen=-0.8283, ΔTime=+0.7100, ΔCurv=+0.074414`；long `ΔSR=-0.200, ΔLen=-0.8253, ΔTime=-0.1650, ΔCurv=+0.017628`
    - failure_reason（CNN-DDQN）：short `reached=5`；mid `reached=5`；long `reached=4, collision=1`
    - 结论：未通过门槛，drop（long 成功率下降，mid 时间与三套件曲率回退，无可保留增益）。
  - iter45（单模块：终点判定拆分 `goal_terminal_tolerance_m`，仅推理）:
    - remote self-check command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python train.py --self-check && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --self-check"'`
    - remote infer command: `ssh ubuntu-zzh 'bash -lc "cd /home/sun/phdproject/dqn/dqn3 && /home/sun/miniconda3/bin/conda run -n ros2py310 python infer.py --profile repro_20260221_goal_terminal_tolerance_module_v1 --models runs/v6p3_smoke_ssh_ubuntu_zzh_20260219/train_20260220_110242/models"'`
    - infer run_dir: `runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720`
    - infer run_json: `runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/configs/run.json`
    - kpi: `runs/repro_20260221_goal_terminal_tolerance_module_v1/20260221_183720/table2_kpis_mean_raw.csv`
    - short/long 关键指标：short `ΔSR=-0.800, ΔLen=-3.8650, ΔTime=-2.1700, ΔCurv=-0.068477`；long `ΔSR=-0.800, ΔLen=+22.1077, ΔTime=+18.9200, ΔCurv=+0.145456`
    - failure_reason（CNN-DDQN）：short `reached=1, timeout=4`；long `reached=1, timeout=4`
    - 结论：未通过门槛，drop（short/long 成功率降至 `0.2`，long 长度/时间/曲率显著退化）。
  - iter6/iter7/iter8/iter9/iter10/iter11/iter12/iter13/iter14/iter15/iter16/iter17/iter18/iter19/iter20/iter21/iter22/iter23/iter24/iter25/iter26/iter27/iter28/iter29/iter30/iter31/iter32/iter33/iter34/iter35/iter36/iter37/iter38/iter39/iter40/iter41/iter42/iter43/iter44/iter45 结论：均未通过门槛（成功率/路径长度/曲率三项不同时满足），全部 drop。

## 默认环境 / Default environment

- OS: Ubuntu 24.04
- Conda env: `ros2py310`
- 命令风格 / Command style: 优先 / prefer `conda run -n ros2py310 ...`
- CUDA 使用约定 / CUDA preference:
  - 训练与推理默认优先使用 `--device cuda`（当 CUDA 可用时）；仅在 CUDA 不可用、显存不足或复现实验明确要求 CPU 时使用 `--device cpu`。
  - Training/inference should prefer `--device cuda` by default when CUDA is available; use `--device cpu` only when CUDA is unavailable, out-of-memory, or explicitly required for reproducibility.
- 安装/快速开始/成功判定：优先参考 `../AGENTS.md`（避免重复维护）。
  Install/quickstart/success definition: refer to `../AGENTS.md`.

## 最小自检 / Minimal self-check

```bash
conda run -n ros2py310 python train.py --self-check
conda run -n ros2py310 python infer.py --self-check
```

## DoD / 验收标准（最小）

- 文档层面 / Docs
  - `AGENTS.md` 结构清晰、无明显歧义；与 `../AGENTS.md` 不冲突（重复信息尽量引用上层）。
  - 引用的关键路径存在：`train.py`、`infer.py`、`configs/`、`paper/`。
- 过程层面 / Process
  - 后续任何实现改动均遵守：先计划后动手、小步变更、默认不引入依赖、学术定义合规、可复现性约束（除非你明确豁免）。
  - 默认执行两阶段验证（smoke 优先），最终结论使用 short/long + runs=20 的硬门槛口径。
