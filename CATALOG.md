# AI 模型评测源全网调研目录（截至 2026-12-20 Asia/Shanghai）

本目录汇总了两轮全网调研核验结果：
- **第一部分**：核心主流评测榜（已优先接入本仓库自动采集）
- **第二部分**：扩展细分领域评测榜、国内榜、多模态/安全/行业榜与 RSS 动态源

---

## 第一部分：核心主流评测榜（第一轮）

| 类别 | 名称 | 链接 | 状态 | 抓取方式 |
|---|---|---|---|---|
| 综合 | LMArena（Text / WebDev / Agent / Vision / Search / T2I / T2V） | https://arena.ai/leaderboard | 活跃 | HF 数据集 `lmarena-ai/leaderboard-dataset`（parquet） |
| 综合 | Artificial Analysis Intelligence Index | https://artificialanalysis.ai/leaderboards/models | 活跃 | 可选 Data API (`AA_API_KEY`) + SSR HTML 表格 |
| 综合 | LiveBench 2.0 | https://livebench.ai/ | 活跃 | 静态 CSV（自动从前端 JS 探测最新期目录） |
| 综合 | Vals Index | https://www.vals.ai/benchmarks/vals_index | 活跃 | SSR HTML 表格 |
| 综合 | Scale SEAL | https://labs.scale.com/leaderboard | 活跃 | SSR HTML |
| 代码/Agent | Terminal-Bench 4.1 | https://www.tbench.ai/ | 活跃 | Harbor Hub 无鉴权 POST JSON (`leaderboard-read`) |
| 代码/Agent | SWE-bench Live | https://swe-bench-live.github.io/ | 活跃 | 静态 JSONL (`reports-0605.jsonl`) |
| 代码/Agent | OSWorld 2.0 | https://osworld-v2.xlang.ai/ | 活跃 | 静态 JSON (`official-results.json`) |
| 代码/Agent | GAIA | https://huggingface.co/spaces/gaia-benchmark/leaderboard | 活跃 | HF 数据集 `gaia-benchmark/results_public`（parquet） |
| 推理/数学 | Epoch AI Benchmarks (ECI / FrontierMath / GPQA / HLE / SimpleQA / Fiction.liveBench) | https://epoch.ai/benchmarks | 活跃 | `https://epoch.ai/data/benchmark_data.zip`（95 个 CSV，CC-BY） |
| 推理/数学 | ARC Prize (ARC-AGI-1/2/3) | https://arcprize.org/leaderboard | 活跃 | SSR HTML 表格 |
| 推理/数学 | MathArena | https://matharena.ai/models | 活跃 | SSR HTML 表格 |
| 推理/数学 | SimpleBench | https://simple-bench.com/ | 活跃 | 静态 JS (`leaderboard-data.js`) |
| 幻觉/搜索 | Vectara Hallucination Leaderboard | https://huggingface.co/spaces/vectara/leaderboard | 活跃 | HF 数据集 `vectara/results`（parquet） |
| 中文 | SuperCLUE 中文总榜 | https://www.superclueai.com/ | 活跃 | 月度静态 `.xlsx` |

---
# AI 模型评测源扩展清单（第二轮，截至 2026-12-20 Asia/Shanghai）

说明
- 这一轮是在上一轮清单之外补的新源。上一轮已经列过的（LMArena、Artificial Analysis 模型/图像/视频/语音榜、LiveBench、Vals Index、Scale SEAL、HELM、HF Open LLM、LLM Stats、Vellum、Terminal-Bench、SWE-bench 系列、LiveCodeBench、Aider、BFCL、OSWorld、GAIA、HAL、τ-bench、WebDev Arena、ARC Prize、Epoch、FrontierMath、HLE、MathArena、SimpleBench、GPQA、Vectara、BrowseComp、SimpleQA、Fiction.liveBench、Context Arena、RULER、OpenVLM、MMMU、SuperCLUE、OpenCompass 司南、FlagEval、C-Eval、METR、UK AISI、Apollo、MLCommons AILuminate 等）这里不再重复算新发现。
- 每条都实际请求过页面或数据接口。状态按页面上能看到的日期或数据更新时间判断：活跃 = 近 1–2 个月有更新；放缓 = 大约 2–5 个月前；停更 = 更早。
- “Actions 可抓取性”指在 GitHub Actions 里用普通 HTTP 请求能不能拿到。403/429/reCAPTCHA 都注明了。
- 参考底库：SAILResearch/awesome-ai-leaderboard（GitHub，2026-12-19 有更新，收了约 580 个榜单链接），我把它里面的链接全部请求了一遍，再按页面日期筛出还在更新的。

---

## 1. 中文与国内评测

| 名称 | URL | 评什么 | 状态 | Actions 可抓取性 |
|---|---|---|---|---|
| 中国信通院“方升”大模型基准测试 | 官方站 https://www.caict.ac.cn/ 返回 412；12 月结果见 https://www.ithome.com/1/039/458.htm 、https://www.ncsti.gov.cn/kjdt/kjrd/202612/t20261210_268691.html | 面向全球大模型和智能体的常态化测评：复杂学科推理、代码、智能体综合能力与可靠性、Token 服务性能 | 活跃（2026-12-09 发布 12 月结果） | 官方站 curl 412；没找到公开的榜单数据文件，只能跟新闻稿。鲸智社区 https://aihub.caict.ac.cn/ 能打开（200），但首页没看到方升榜单 |
| MedBench（上海 AI Lab / OpenCompass） | https://medbench.opencompass.org.cn/leaderboard | 医疗大模型：LLM、多模态、医疗智能体三张榜 | 活跃（当前期次“2026年6月-至今”，v5） | 页面是 JS 渲染；公开 JSON 接口可直接用：\`/api/v1/base/evaluation/ranking\` 返回 llm/vlm/agent 前十，\`/api/v1/base/evaluation/period/list?genre=0\` 返回期次 |
| 非线智能 ReLE 中文大模型评测 | https://github.com/jeinlee1991/chinese-llm-benchmark | 374 个中外模型的中文综合、多模态、法律等分项榜 | 活跃（README 最近更新 2026-12-15，提交 v5.13.9） | GitHub Markdown，好抓 |
| LAC-Bench（清华智能法治研究院，智谱支持） | https://lac-bench.org.cn/leaderboard.html | 面向中国法律实务的 Agent 评测，1,129 道测试题，按诉讼/非诉/法学研究给 CSR | 活跃（榜上有 Claude Fable 5.2、GPT-6.3 Astra、Qwen 4 Max 等 12 月前后的模型） | 静态 HTML 表格，好抓 |
| CorePact 法律大模型公开评测 | https://www.corepact.ai/ | 中英法律评测：LegalBench、CUAD、BarExam、LawBench、LexEval、法考 | 放缓（训练状态显示更新于 2026-08-04；榜上最新是 GPT-5.6、Claude Opus 5 这一代） | 静态 HTML，好抓 |
| 酥悠沫大模型评测 月榜 | https://suyoumo.github.io/llm-leaderboard/monthly/ | 个人维护的月度 Top 50，全球与国产模型，分综合/Code/General | 活跃（2026-12-17 更新） | 静态页面，好抓 |
| 大模型榜单镜像 | https://lmarena.yuzhonghai.cloud/ | 镜像第三方公开榜，按综合/代码/Agent/推理/多模态/视频/机器人分类 | 放缓（数据截至 2026-12-14，周更） | 静态页面 |
| AICoder 编程模型排行榜 | https://aicoder.com/zh/leaderboard | 聚合 8 个官方编程基准的镜像 | 活跃（页面标 2026 年 12 月） | 静态页面 |
| 猫目 模型排行榜 | https://maomu.com/rank/models/reasoning | 转载 BenchLM 的推理等分类分 | 活跃（2026-12-19） | 静态页面 |
| ModelSage 大模型排行榜 | https://modelsage.cn/leaderboards | 聚合 AA 5 张榜、Arena 29 个榜单，另有国产模型榜 | 活跃（2026-12-20） | 静态页面 |
| 实测 AI 中文能力榜 | https://shice.ai/leaderboards/chinese | 按 LMArena 文本榜·中文排名，附价格 | 活跃（数据日期 2026-12-18） | 静态页面 |
| 郭震 AI 闭源/开源综合排名 | https://zglg.work/ai/benchmarks/closed | LMArena + Epoch ECI + AA 三者等权 | 活跃（2026-12-20 每日更新） | 静态页面 |
| 88Z.ai | https://www.88z.ai/en/rankings/reasoning | 聚合 LiveBench、LMArena math、SuperCLUE 数学推理 | 活跃（2026-12-20） | 静态页面 |
| LLMEval（复旦 NLP） | https://llmeval.com/leaderboard | 中文学科类综合评测 LLMEval-Fair 等 | 停更（榜首还是 Doubao-1.5-Thinking-Pro、DeepSeek-R1 这一代） | 静态页面，但不建议接入 |
| xbench | https://xbench.org | DeepSearch、ScienceQA 等 Agent 评测 | 放缓/停更（数据仓库 xbench-ai/xbench-evals 最后提交 2026-01-11） | 页面 JS 渲染，\`/api/...\` 返回的是页面本身，不建议接入 |
| 大模型修仙榜 | https://top.ajw.cn/ | 聚合 AA、Epoch、Terminal-Bench 的中文排名 | 放缓（前端里的更新时间是 2026-07） | JS 渲染 |
| CLiB（coldruner/Chinese-LLM-Benchmark） | https://github.com/coldruner/Chinese-LLM-Benchmark | 早期中文大模型评测榜 | 停更（最后更新 2025-01-29） | 不建议接入 |

## 2. 领域榜：医疗、法律、金融、科学、专业工作

| 名称 | URL | 评什么 | 状态 | Actions 可抓取性 |
|---|---|---|---|---|
| Vals Legal Index | https://www.vals.ai/benchmarks/legal_index | 按收入加权的法律工作综合指数 | 活跃（Updated 12/17/2026） | 静态 HTML |
| Vals Legal Research Bench v2 | https://www.vals.ai/benchmarks/legal_research | 美国法律检索 Agent | 活跃（12/17/2026） | 静态 HTML |
| Vals Finance Index | https://www.vals.ai/benchmarks/finance_index | 金融工作综合指数 | 活跃（12/17/2026） | 静态 HTML |
| Vals Finance Agent v2 | https://www.vals.ai/benchmarks/fabv2-1 | 金融分析 Agent | 活跃（12/17/2026） | 静态 HTML；HF 官方榜 API 也有（vals-ai/finance_agent，16 条） |
| Vals Science Index | https://www.vals.ai/benchmarks/science_index | Agent 科研综合指数 | 活跃（12/12/2026） | 静态 HTML |
| Vals RSI Index | https://www.vals.ai/benchmarks/rsi_index | 模型做 LLM 研发（递归自我改进）的能力 | 活跃（12/17/2026） | 静态 HTML |
| Vals Harvey Legal Agent Benchmark | https://vals.ai/benchmarks/hlab | Harvey 法律 Agent 任务 | 活跃（12/17/2026） | 静态 HTML |
| Vals Tax Agent Bench | https://www.vals.ai/benchmarks/tax_agent_bench | 美国企业税务研究 Agent | 活跃（12/17/2026） | 静态 HTML |
| Vals CUA-bench Work | https://www.vals.ai/benchmarks/cua_work | 电脑操作 Agent 在专业桌面软件上的任务 | 活跃（12/2/2026） | 静态 HTML |
| Vals Web Search Index | https://www.vals.ai/benchmarks/web_search | 法律/金融检索中原生搜索与独立搜索工具对比 | 放缓（11/17/2026） | 静态 HTML |
| Vals Router Index | https://www.vals.ai/benchmarks/vals_router_index | 模型路由与单模型对比 | 活跃（12/9/2026） | 静态 HTML |
| Legora BAR（Benchmark for Agentic Reasoning） | https://legora.com/bar/dec26 | 在 Legora 里做真实法律任务，比质量、成本、速度、引文 | 活跃（2026 年 12 月结果，22 个模型） | 静态 HTML |
| Harvey Legal Agent Benchmark 2.0 | https://www.harvey.ai/blog/introducing-legal-agent-benchmark-2-0 | 长程法律工作（诉讼、交易、法务、监管） | 活跃（2026-12-17 发布） | 博客页；Kaggle Benchmarks 上也有 Harvey LAB 榜 |
| Fireworks Specialized Intelligence Index · Finance | https://fireworks.ai/specialized-intelligence-index/finance | 84 个模型在 20 个金融基准上的汇总 | 活跃（Last updated Dec 17, 2026） | HTML（页面约 4 MB） |
| MiniMax Finance Last Exam | https://github.com/MiniMax-AI/Finance-Last-Exam | 金融从业者共建的长程金融工作流评测 | 活跃（仓库 2026-12-18 有提交；博客 2026-12-05） | GitHub |
| Medmarks（MedARC × Sophont） | https://medmarks.ai/ | 开放医学基准，按模型间胜率排名 | 放缓（models.json 里最新日期 2026-10-29） | 可直接下 \`https://medmarks.ai/leaderboard_data.csv\`、\`models.json\` |
| Clinical Benchmarks | https://clinicalbenchmarks.ai/ | 汇总 14 个临床基准的指数，158 个模型 | 活跃（页面检索摘要标 2026-12-18） | 可直接下 \`https://clinicalbenchmarks.ai/data/index.csv\` |
| Alpha Bazaar AI 选股联赛 | https://www.alphabazaar.ai/league | 27 个模型每个工作日做一次模拟交易，比收益 | 活跃 | 页面可访问（Next.js） |
| ForecastBench | https://www.forecastbench.org/leaderboards/ | 预测未来事件的能力（Brier 指数） | 活跃（forecastbench-datasets 仓库 2026-12-20 发布当日数据） | 榜单数据嵌在 \`/assets/js/leaderboard_tournament_full.js\`；GitHub 仓库有 CSV |
| AA HealthBench Professional / Harvey LAB-AA / ATLAS-Finance-AA / CritPt v2 / FrontierPhysics / Terminal-Bench-Science | https://artificialanalysis.ai/evaluations （各子页如 /evaluations/healthbench） | AA 自己跑的医疗、法律、金融、物理科研、科学终端任务 | 活跃 | AA 页面 HTML 表格（与上一轮 AA 模型榜同一站点的子榜） |
| JobBench | https://job-bench.github.io/ | 35 个职业里专家希望交给 AI 的工作 | 活跃（Kaggle 上 4 天前更新；首页显示当前第一 Claude Opus 5.5） | 首页静态；\`/leaderboard\` 路径 404 |
| SMB Bench（ORO AI） | https://oroagents.com/benchmarks/smb-bench | 模拟小企业批发采购 90 天，看利润 | 活跃（Updated 17 December 2026） | 静态 HTML |
| BIRD-bench / LiveSQLBench | https://bird-bench.github.io | Text-to-SQL | 活跃（Updated November 9, 2026） | 静态 HTML |
| Scale 子榜：PRBench（金融与法律专业推理）、AI4Sci-Bench、DrugDiscoveryBench、Remote Labor Index、Cooperation Bench、PSI-Bench、HiL-Bench、MCP Atlas | https://labs.scale.com/leaderboard | Scale 专家私有题集 | 活跃 | 总入口 curl 403，网页抓取能读到；属于上一轮已列的 Scale SEAL 下面的子榜 |

## 3. 多语言与区域语言

| 名称 | URL | 评什么 | 状态 | Actions 可抓取性 |
|---|---|---|---|---|
| SEA-HELM（AI Singapore） | https://leaderboard.sea-lion.ai/ | 东南亚语言综合评测 | 活跃（last updated Nov 24, 2026） | 静态 HTML |
| EuroEval | https://euroeval.com/leaderboards/ | 30 多种欧洲语言 | 放缓（榜单仓库最后提交 2026-04-20） | 页面提示需要 JS；CSV 在 GitHub：EuroEval/leaderboards |
| LILT AURORA | https://lilt.com/blog/aurora-multilingual-ai-leaderboard | 非英语的 Agent 编程、客服、多轮任务 | 活跃（介绍文章） | 返回的是压缩内容，需要解压；偏发布文章 |
| PeerBench 德语指数 | https://dach.peerbench.ai/ | 德语能力 | 放缓（Updated 2026-10-16） | 静态 HTML |
| AIB 韩语榜 | https://www.aib.vote/models/ranking/korean | 汇总 Arena Korean、KMMLU-Pro 等 16 个韩语评测 | 活跃（最终更新 2026-12-19） | curl 403，网页抓取能读到 |
| Icelandic LLM Leaderboard | https://huggingface.co/spaces/mideind/icelandic-llm-leaderboard | 冰岛语 | 活跃（Space 2026-12-16 更新） | HF Space |
| QIMMA 阿拉伯语榜 | https://huggingface.co/blog/tiiuae/qimma-arabic-leaderboard | 阿拉伯语 | 放缓（2026-10 更新） | 博客页 |
| AA Global-MMLU-Lite | https://artificialanalysis.ai/evaluations/global-mmlu-lite | 多语言知识与推理 | — | AA HTML |

## 4. Agent、代码、电脑操作、浏览器

| 名称 | URL | 评什么 | 状态 | Actions 可抓取性 |
|---|---|---|---|---|
| Kaggle Benchmarks（含 Game Arena） | https://www.kaggle.com/benchmarks | Kaggle 托管的几十个榜：OSWorld 2.1、YC-Bench、SWE-bench Pro V2、MCP-Atlas、HealthBench Professional、Harvey LAB、τ³-Banking、SkillsBench、PostTrainBench、ShellBench 等 | 活跃（多个榜 2–5 天前更新） | curl 返回 reCAPTCHA “Checking your browser”；网页抓取能读到。Actions 里大概率被拦 |
| Hugging Face 官方 Benchmark 榜 | https://huggingface.co/datasets?benchmark=benchmark:official ；API \`https://huggingface.co/api/datasets/{id}/leaderboard\` | 70 个官方基准数据集，各自带排行：WildClawBench、Agents' Last Exam、APEX-Agents、Toolathlon、ParseBench、LEXam、RedlineBench、DeepSWE、Terminal-Bench 各版本等 | 活跃 | API 返回 JSON，很稳。第三方汇总页 https://quantid-huggingface-official-benchmark-leaderboards.static.hf.space/b/index.html （2026-12-20 读取） |
| SWE-rebench | https://swe-rebench.com/ | 持续更新、防污染的软件工程 Agent 评测 | 活跃（2026-12-15） | 静态 HTML（8 MB） |
| SWE-Milestone（原 evo-claw.com） | https://swe-milestone.com/ | 按真实版本历史评 coding agent 的持续演进能力 | 放缓（页面日期 2026-08） | 静态 HTML |
| Agents' Last Exam | https://agents-last-exam.org/leaderboard | 122 个真实职业工作流任务 | 活跃（HF 榜 11 条，榜首 Kimi K3.1 Pro） | 页面 JS 渲染；用 HF API \`agents-last-exam/agents-last-exam\` 更稳 |
| SkillsBench | https://www.skillsbench.ai/leaderboard | Agent 技能（skills）对任务表现的提升 | 活跃（2026-11-24） | 静态 HTML |
| FrontierCUA | https://frontiercua.com/leaderboard/ | 企业工作流电脑操作 Agent，40 个保留任务 | 活跃（快照 15 Dec 2026） | 静态 HTML |
| Steel Browser Agent Leaderboards | https://leaderboard.steel.dev/ | 汇总 WebVoyager、BrowseComp、WebArena、OSWorld 等浏览器 Agent 榜 | 活跃（Last updated Dec 5, 2026） | 静态 HTML |
| Browser Use Bench v2.1 | https://browser-use.com/benchmarks/agents | 180 个真实网站任务 | 放缓（Updated Oct 29, 2026） | 静态 HTML |
| PinchBench（OpenClaw） | https://pinchbench.com | OpenClaw Agent 在真实编码任务上的成功率、速度、成本 | 活跃（页面日期 2026-12-20） | 静态 HTML |
| airbench | https://airbench.ai/leaderboard | 49 个真实任务：视觉、邮件、网购、数学、代码；含本地模型 | 活跃（2026-12-12） | 静态 HTML |
| ClawBench | https://claw-bench.com | 63 个真实平台上的 130 个浏览器任务 | 放缓（V2 榜首 Claude Opus 4.7） | 静态 HTML |
| Claw-Eval | https://claw-eval.github.io | 真实 Agent 任务，含鲁棒性、安全 | 放缓（榜首 Claude Opus 4.6 一代） | 静态 HTML |
| ProgramBench | https://programbench.com | 只给编译后的二进制和文档，让模型从零重建程序 | 放缓（Updated Oct 22, 2026） | 静态 HTML |
| SlopCodeBench | https://www.scbench.ai/leaderboard | 代码生成，按独立解决的检查点比例 | 放缓（Last updated October 26, 2026） | 静态 HTML |
| InferenceBench | https://inferencebench.ai/ | 让 coding agent 在固定算力下优化推理服务 | 活跃（榜上有 GPT-6.3、Opus 5.5） | 静态 HTML |
| Long-Horizon Terminal-Bench 社区榜 | https://zli12321.github.io/LHTB/leaderboard.html | 46 个长程终端任务 | — | 静态 HTML |
| WildClawBench | https://internlm.github.io/WildClawBench | OpenClaw 框架下的 60 个真实任务 | 放缓（Updated 2026-07-20），但 HF 官方榜有 52 条 | 静态 HTML；或 HF API |
| ScreenSpot-Pro | https://gui-agent.github.io/grounding-leaderboard | 高分辨率专业软件界面的 GUI 定位 | 活跃（Last updated Nov 10, 2026） | 静态 HTML |
| IonWarp 代码审查基准 | https://ionwarp.com/benchmarks | 代码审查模型与审查应用对比 | 放缓（2026-10-12） | 静态 HTML |
| MLE-bench | https://github.com/openai/mle-bench | 机器学习工程 Agent | 暂停（README：2026-04-24 起暂停接收新提交） | GitHub |
| BigCodeBench | https://bigcode-bench.github.io/ | 代码生成 | 停更（results.json Last-Modified 2025-04-16） | 可下 results.json，但数据旧 |

## 5. 多模态、语音、视频、3D、OCR、机器人

| 名称 | URL | 评什么 | 状态 | Actions 可抓取性 |
|---|---|---|---|---|
| DesignArena → Intelligence | https://www.designarena.ai/leaderboard （301 跳到 https://intelligence.ai/leaderboard） | 设计类人类偏好：网站、Web App、移动端、游戏、3D、SVG、幻灯片、TTS、代码等几十个子榜 | 活跃（Updated Dec 20, 2026） | 静态 HTML |
| Spline Arena | https://spline.design/arena | 3D 场景生成的盲投偏好 | 活跃（Updated December 20, 2026） | 静态 HTML |
| AA-3D v2 | https://artificialanalysis.ai/evaluations/aa-3d | 模型以 Agent 方式搭建交互式 3D 场景 | 活跃 | AA HTML |
| Lumenfall Arena | https://lumenfall.ai/arena | 图像、视频、超分模型的盲投 Elo | 活跃（页面显示 2026-12-19 左右更新） | 静态 HTML |
| StarZero 视频理解榜 | https://starzero.ai/video-understanding-leaderboard/ | 95 个模型的视频理解与每小时成本 | 活跃（Last updated 8 December 2026） | 静态 HTML |
| OmniCompass | https://omnicompass.netlify.app/ | 全模态视频定位与理解 | 活跃（Last updated December 18, 2026） | 静态 HTML |
| WBench（美团 LongCat） | https://meituan-longcat.github.io/WBench/ | 交互式视频世界模型多轮评测 | 活跃（Updated 2026/12/14） | 静态 HTML |
| LongShOT | https://longshot.cvmbzuai.com/leaderboard | 长视频理解 | 活跃（Last updated November 6, 2026） | 静态 HTML |
| OmniDocBench | https://github.com/opendatalab/OmniDocBench | 文档解析 | 活跃（README 有 2026/12/17 更新记录） | GitHub |
| MTEB | https://huggingface.co/spaces/mteb/leaderboard | 向量模型（多语言、多模态、检索） | 活跃（Space 2026-12-19 更新；results 仓库 2026-12-18 提交） | Space 页面；数据在 GitHub embeddings-benchmark/results |
| Open ASR Leaderboard | https://huggingface.co/spaces/hf-audio/open_asr_leaderboard | 语音识别 WER 与速度 | 活跃（Space 2026-12-18 更新）；同时是 HF 官方基准榜 | Space；HF 榜 API |
| TTS Arena（V2） | https://huggingface.co/spaces/TTS-AGI/TTS-Arena | 语音合成盲投 | 放缓（Space 2026-10-31 更新，页面提示已迁到 V2） | Space |
| Cekura 语音对话基准 | https://benchmarks.cekura.ai/speech-to-speech/real-calls | 23 个语音对话模型接真人录音电话 | 活跃（Last updated Dec 18, 2026） | 静态 HTML |
| AA Speech Agent Arena | https://artificialanalysis.ai/speech-to-speech/arena | 语音对话 Agent | 活跃 | AA HTML |
| AI Music Benchmark（A Thousand Listeners） | https://aimusicbenchmark.org/ | 5 个音乐生成系统的盲听对比 | 放缓（快照 2026-09-01，页面写明是冻结快照） | 静态 HTML |
| PandaSI TTS 榜 | https://pandasi.ai/leaderboard/text-to-speech | 汇总 TTS Elo | 活跃（Updated 2026-12-20） | 静态 HTML |
| Robot Intelligence Index（Playground） | https://www.withplayground.ai/leaderboard | 137 个机器人策略，29 个仿真与真机基准 | 活跃（Updated December 19, 2026） | 静态 HTML |
| OpenBot 机器人 Agent 榜 | https://openbot.ai/agent | 仿真与真机排名，附成本 | 活跃（Checked Dec 20, 2026） | 静态 HTML |
| Embodied First Exam | https://www.embodied-first-exam.ai/ | coding agent 控制 47 种机器人、1,156 个任务 | 活跃（2026-12-05 更新） | 静态 HTML |
| vla-eval leaderboard | https://allenai.github.io/vla-evaluation-harness/leaderboard/ | 汇总论文报告的机器人策略分数 | — | 静态 HTML |
| DTS Robotics Safety Index | https://digitaltwinsecurity.ai/robotics-safety-index/ | 开源机器人控制器安全压力测试 | 活跃（Updated 1 December 2026） | 静态 HTML |

## 6. 人类偏好竞技场、游戏、写作与情商

| 名称 | URL | 评什么 | 状态 | Actions 可抓取性 |
|---|---|---|---|---|
| Agent Duel | https://agentduel.com/leaderboard | 开发者在自己仓库上对 coding 模型盲投，Elo 附成本 | 活跃（Generated Dec 20, 2026） | 静态 HTML |
| Kaggle Game Arena | https://www.kaggle.com/benchmarks/kaggle/four-in-a-row ；统一榜介绍 https://www.kaggle.com/blog/unified-game-arena-leaderboard/ | 象棋、扑克、狼人杀、四子棋等博弈 | 活跃（Four in a Row 评估于 December 14, 2026） | curl 遇 reCAPTCHA；网页抓取能读到 |
| EQ-Bench 系列 | https://eqbench.com/ | EQ-Bench 4 情商、Creative Writing v3、Longform Writing、Judgemark 等 | 活跃（站点仓库 2026-12-03 提交新模型） | 数据是静态 JS，如 \`eqbench.com/eqbench4/eqbench4_data.js\` |
| Arena Alignment Index | https://arena.ai/leaderboard/agent/alignment | Agent 是否按用户意图行事、是否如实汇报 | 活跃（Dec 17, 2026） | arena.ai 对 curl 返回 403；可考虑 HF 数据集 lmarena-ai/agent-arena-alignment |
| GameAtlas | https://allspark-research.github.io/GameAtlas/ | 游戏开发中的视觉编码与空间推理 | — | 静态 HTML |
| SenseBench | https://sense-bench.com | 英文词义消歧 | 活跃（2026-12-15） | 静态 HTML |
| Yupp | https://yupp.ai/leaderboard | 用户偏好榜 | 未能核实 | curl 429（Vercel Security Checkpoint），网页抓取超时 |

## 7. 安全、红队、治理

| 名称 | URL | 评什么 | 状态 | Actions 可抓取性 |
|---|---|---|---|---|
| Arena Safety Leaderboard | https://arena.ai/blog/safety-leaderboard-preview | Agent 场景下模型对有害请求的配合率；12 月扩展到 39 个模型 | 活跃（2026-12 发布与扩展） | 博客介绍页；榜单页地址未确认，arena.ai 对 curl 403 |
| FAR.AI AI Security Leaderboard | https://leaderboard.far.ai/ | 通用越狱数量与找到越狱的成本 | 放缓（数据里最新测试日期 September 2026） | JS 渲染，但数据直接打包在前端 JS \`/assets/index-*.js\` 里 |
| Gray Swan Frontier Hazard Tracker | https://grayswan.ai/hazards | 滥用风险、防护强度、Agent 行为 | 活跃（New, Dec 14, 2026） | 静态 HTML |
| Sampura Alignment Judge Index | https://sampura.org/leaderboard/ | 安全/对齐评审模型（judge）的排行 | 活跃（10 Dec 2026 发布） | 静态 HTML |
| MLCommons AILuminate Agentic Security | https://mlcommons.org/ailuminate/agentic-security/ | Agent 在完成任务时抵御攻击的能力 | 活跃（2026-12 发布 1.0） | 静态 HTML |
| DefendBench | https://www.spectrum.security/defendbench | 安全运营（SecOps）防御任务 Agent | 活跃（v1.1 · Updated December 14, 2026） | curl 429（Vercel checkpoint）；网页抓取能读到 |
| AA Cyber Index 及 CWE-Bench-AA、CyberGym-E2E-AA、DeepsecBench-AA | https://artificialanalysis.ai/evaluations/artificial-analysis-cyber-index | 防御向：在真实软件里找漏洞、修漏洞 | 活跃 | AA HTML |
| AA Safety Index、AA-Safety-Adversarial、Iris Safety-AA | https://artificialanalysis.ai/evaluations/artificial-analysis-safety-index | 拒绝有害请求同时不过度拒绝 | 活跃 | AA HTML |
| SEC-bench Pro | https://sec-bench.github.io/ | 长程漏洞挖掘 | 放缓（页面最新日期 June 17, 2026） | 静态 HTML |
| Paydirt（Bounty Operator） | https://bountyoperator.com/benchmark | AI 安全审查：找植入的 bug、不误报 | 放缓（Published 3 October 2026） | 静态 HTML |
| UGI Leaderboard | https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard | 无审查模型综合能力 | 活跃（Space 2026-12-14 更新） | HF Space |
| Future of Life AI Safety Index | https://futureoflife.org/ai-safety-index-winter-2026/ | 专家给头部 AI 公司的安全评级（评公司不评模型） | 活跃（Winter 2026 版） | 静态 HTML |
| SaferAI Frontier Risk Management Tracker | https://tracker.safer-ai.org/comparison | 各公司风险治理 65+ 项对比 | — | 静态 HTML |
| CeSIA 欧盟 GPAI 行为准则合规追踪 | https://cesia.org/data/code-of-practice | 各厂商按欧盟准则的文档合规评分 | 活跃（Updated 2026-12-13） | 静态 HTML |

## 8. 第三方聚合站（新发现）

| 名称 | URL | 内容 | 状态 | Actions 可抓取性 |
|---|---|---|---|---|
| BenchLM | https://benchlm.ai/ | 综合与分领域榜（医疗、金融、法律、网络安全、多语言、韩语等） | 活跃（Updated Dec 20） | 静态 HTML |
| BenchLeader | https://www.benchleader.com/ | 388 个模型，35 个数据源 | 活跃（20 Dec 2026） | 静态 HTML |
| Benchmark Almanac | https://www.benchmarkalmanac.com/ | 自称追踪 13,656 个基准、11,369 个公开榜 | 活跃（December 19, 2026） | 静态 HTML |
| BenchmarkList | https://benchmarklist.com/ | 2,500+ 基准数据库 | 放缓（首页最新日期 Aug 19, 2026） | 静态 HTML |
| BenchGecko | https://benchgecko.ai/ | 1,372 个模型、162 个基准 | 活跃（Dec 20, 2026） | 静态 HTML |
| TrustTheBench | https://trustthebench.com/ | 557 个模型，带来源 | 活跃（Updated 19 Dec 2026） | 静态 HTML |
| Noometry | https://noometry.com/ | 391 个模型、93 个基准 | 活跃（Last verified December 17, 2026） | 静态 HTML |
| AgentLeaderboards | https://agentleaderboards.com/ | 72 个模型、12 个 Agent 框架，能力对成本 | 活跃（2026-12-20） | 静态 HTML，自称有免费 JSON API |
| 17NAS LLM Leaderboard | https://17nas.com/llm-leaderboard.php?lang=en-US | 基于 LMArena Agent 指数 | 活跃（updated Dec 20, 2026） | 静态 HTML |
| The Aggregate | https://theaggregate.ai/ | 聚合公开基准的每日总排名 | 活跃 | 静态 HTML |
| Models Rank | https://modelsrank.org/en/ | AA + Arena 聚合 | 活跃（2026-12-19） | 静态 HTML |
| Benchmark Heaven | https://benchmarkheaven.com/ | 284 个基准，成本-能力分析，含 JevBench | 活跃（updated 2026-12-20） | 静态 HTML |
| llmbenchmark.ai | https://llmbenchmark.ai/rankings | 编程、推理、数学等 8 个维度 | 活跃（December 20, 2026） | 静态 HTML |
| LMSpeed | https://lmspeed.net/zh/leaderboard/best-model-for-reasoning | 按推理等维度排名 | 活跃（2026年12月20日） | 静态 HTML |
| MeetNewAI | https://meetnewai.com/models | 基准分与订阅价格 | 活跃（updated Dec 20, 2026） | 静态 HTML |
| cv.cm | https://cv.cm/en/rankings/ai-models/ | Arena 文本榜前 30，可下 CSV | 活跃（December 18, 2026） | 静态 HTML |
| aiblogly | https://www.aiblogly.com/benchmarks | Arena 等排名 | 活跃（Dec 19, 2026） | 静态 HTML |
| Springprompt | https://springprompt.com/leaderboard | 面向业务工作的综合分 | 活跃（Release 18 Dec 2026） | 静态 HTML |
| aicharts | https://aicharts.io/ | 分数对成本、推理强度 | 活跃（Updated 2026-12-15） | 静态 HTML |
| evals.report | https://evals.report/ | 带出处的评测分数库，不做综合排名 | — | 静态 HTML |
| The Latent Daily 基准页 | https://thelatentdaily.com/benchmarks/ | 各基准当前领先模型 | 活跃（updated December 20, 2026） | 静态 HTML |
| 聚模合 大模型排行榜 | https://www.jumohub.com/leaderboards/arena/ | Arena 各榜镜像与点评 | 活跃（2026-12-20） | 静态 HTML |
| AI家园 国内双榜 | https://spark1.cn/llm-rankings | SuperCLUE 与司南国内模型分数快照 | 活跃（最近同步 2026-12-14） | 静态 HTML |
| 17NAS / PandaSI 等附带的图像、视频、TTS 榜 | 见上 | — | — | — |
| LM Market Cap Arenas | https://lmmarketcap.com/arenas | Arena 汇总 | 存疑：页面写 2026-12-20 更新，但 Arena Elo 榜首是 Claude Opus 4.6 一代 | curl 403（Cloudflare） |
| OpenRouter Rankings | https://openrouter.ai/rankings | 按调用量排名，不是能力评测，只适合看热度 | 活跃（Dec 19, 2026） | 静态 HTML |
| CodeSOTA | https://www.codesota.com/papers-with-code | Papers with Code 停掉后的替代榜 | 放缓（页面为 2026 年 4 月） | 静态 HTML |
| paperswithcode.co | https://paperswithcode.co/ | 论文与榜单聚合 | 活跃（2026-12） | 静态 HTML |

## 9. 评测动态 / RSS

| 来源 | URL | 状态 | 备注 |
|---|---|---|---|
| Vals AI 博客 RSS | https://www.vals.ai/blogs/rss.xml | 活跃（2026-12-18） | 47 条，直接可用 |
| MLCommons RSS | https://mlcommons.org/feed/ | 活跃（2026-12-17） | 12 条 |
| GovAI RSS | https://www.governance.ai/post/rss.xml | 活跃（2026-12-15） | 偏治理 |
| Redwood Research RSS | https://blog.redwoodresearch.org/feed | 活跃（2026-12-02） | 安全研究 |
| FLI RSS | https://futureoflife.org/feed/ | 活跃（2026-11） | 安全政策 |
| Hamel Husain 博客 | https://hamel.dev/index.xml | 活跃（2026-12-17 “Lies, Damned Lies, and AI Benchmarks”） | 评测方法论 |
| Interconnects | https://www.interconnects.ai/feed | 活跃（2026-12-19） | 开源模型动态 |
| Import AI | https://importai.substack.com/feed | 活跃（2026-12-07） | 周报 |
| Latent Space | https://www.latent.space/feed | 活跃（2026-12-19） | 日更 AINews |
| Simon Willison | https://simonwillison.net/atom/everything/ | 活跃（2026-12-19） | 模型与工具动态 |
| 量子位 | https://www.qbitai.com/feed | 活跃（2026-12-19） | 中文 AI 新闻，含评测榜发布 |
| BenchLM Trends | https://benchlm.ai/trends | 活跃（December 20, 2026） | 无 RSS，需解析 HTML |
| FutureX Blog | https://futurex-ai.github.io | 放缓（最新 2026-06-11） | 预测类 Agent 周报 |

---

## 查过但没核实、或已停更的

- Yupp 榜：curl 429 验证页，网页抓取超时，状态未知。
- 中国信通院官网：curl 412，方升结果只能从新闻稿拿。
- arena.ai（含 Safety 榜）：curl 403，网页抓取能读部分页面。
- Kaggle：curl 遇 reCAPTCHA。
- Mercor APEX：curl 403（Cloudflare 拦截页），网页抓取能读到。
- DefendBench：curl 429，网页抓取能读到。
- lmmarketcap：curl 403，且榜单内容看起来滞后。
- aib.vote 韩语榜：curl 403，网页抓取能读到。
- 停更或暂停：BigCodeBench（2025-04）、MLE-bench（2026-04 暂停提交）、CLiB（2025-01）、LLMEval（榜上是 2025 年模型）、xbench（2026-01）、FlagEval_Report（2025-05）。
- awesome 列表里大量 2023–2024 年的 HF Space 榜（Open Medical LLM、Open Arabic LLM、WildBench、RewardBench 等）长期没更新，没有列入。
- 连接失败（无响应）：openeval.org.cn、ultraeval.openbmb.cn、botchat.opencompass.org.cn、cevalbenchmark.com 等旧站点。
- 404：llmbench.ai 的 align/safety/agent 数据页、livecodebenchpro.com、robochallenge.ai 等。
