# AI Benchmark Radar

自动化追踪全球主流与细分 AI 模型评测榜单及评测动态，每周一北京时间 `09:00`（UTC+8）通过 GitHub Actions 自动刷新。

- **最新快照**：`2026-W52` · 更新时间：`2026-12-21T09:09:50+08:00` (Asia/Shanghai, UTC+8)
- **已接入活跃榜单**：`38` 个（累计追踪 `3749` 条模型评测记录）
- **采集状态**：`15` 个采集器正常 / `0` 个异常（失败源自动保留上期快照并标 `stale`）
- **周报归档**：[`reports/2026-W52.md`](reports/2026-W52.md) · **全网评测源调研目录**：[`CATALOG.md`](CATALOG.md)

## 榜单总览（Top 5）

### 1. 综合能力与人类偏好 (General & Human Preference)

#### [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/leaderboards/models)
> Metric: `Intelligence Index` · Models tracked: `41`

| Rank | Model | Org | Intelligence Index |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 Max, Default Fallback | — | 62.0 |
| 2 | GPT-6.3 Astra Max | — | 61.0 |
| 3 | Gemini 4 Neon Xhigh | — | 59.0 |
| 4 | Claude Opus 5.5 Max, Default Fallback | — | 55.0 |
| 5 | Gemini 4 Carbon High | — | 55.0 |

#### [Epoch Capabilities Index (ECI)](https://epoch.ai/benchmarks/eci)
> Metric: `ECI Score` · Models tracked: `273` · Updated `2026-12-17`

| Rank | Model | Org | ECI Score |
|---:|---|---|---:|
| 1 | GPT-6.3 Astra | OpenAI | 174.7 |
| 2 | Claude Fable 5.2 | Anthropic | 172.5 |
| 3 | GPT-6.2 Astra | OpenAI | 170.9 |
| 4 | Gemini 4 Neon | Google DeepMind | 170.5 |
| 5 | GPT-6 Astra | OpenAI | 169.1 |

#### [LiveBench 2.0 (Global Average)](https://livebench.ai/)
> Metric: `Global Avg` · Models tracked: `34` · Updated `2026-12-16`

| Rank | Model | Org | Global Avg |
|---:|---|---|---:|
| 1 | gemini-4-neon | — | 86.9 |
| 2 | gpt-6.3-astra | — | 86.3 |
| 3 | claude-fable-5.2 | — | 85.8 |
| 4 | claude-opus-5.5 | — | 83.8 |
| 5 | gemini-4-carbon | — | 83.6 |

#### [LMArena Text (Overall)](https://arena.ai/leaderboard/text)
> Metric: `Elo` · Models tracked: `430` · Updated `2026-12-18`

| Rank | Model | Org | Elo |
|---:|---|---|---:|
| 1 | GPT-6.3 Astra (Max) | openai | 1545.2 |
| 2 | Gemini 4 Carbon (High) | google | 1537.4 |
| 3 | Gemini 4 Argon (High) | google | 1530.9 |
| 4 | Gemini 4 Neon (xHigh) | google | 1523.5 |
| 5 | Claude Opus 5.5 (High) | anthropic | 1510.8 |

#### [Vals Index (GDP-Weighted)](https://www.vals.ai/benchmarks/vals_index)
> Metric: `Accuracy (%)` · Models tracked: `37`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | GPT-6.3 Astra | — | 71.74% |
| 2 | Claude Fable 5.2 | — | 70.35% |
| 3 | Gemini 4 Neon | — | 69.76% |
| 4 | Claude Sonnet 5.5 | — | 69.67% |
| 5 | Gemini 4 Carbon | — | 69.27% |

### 2. 代码、终端与 Agent (Coding, Terminal & Agents)

#### [GAIA (Validation)](https://huggingface.co/spaces/gaia-benchmark/leaderboard)
> Metric: `Accuracy (%)` · Models tracked: `92` · Updated `2025-05-27`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | MasterAgent | — | 99.4% |
| 2 | MasterAgent20250510 | — | 99.4% |
| 3 | Alita v2.1 | Princeton AI Lab | 87.3% |
| 4 | agent-2030-v2.0 | — | 87.3% |
| 5 | Alita v2.0 | Princeton Al Lab | 86.1% |

#### [Agents' Last Exam (HF Official)](https://agents-last-exam.org/leaderboard)
> Metric: `Score (%)` · Models tracked: `11`

| Rank | Model | Org | Score (%) |
|---:|---|---|---:|
| 1 | moonshotai/Kimi-K3.1-Pro | moonshotai | 43.2% |
| 2 | XiaomiMiMo/MiMo-V2.6-Pro-RL | XiaomiMiMo | 31.6% |
| 3 | inclusionAI/Ling-3.2-flash | inclusionAI | 30.6% |
| 4 | MiniMaxAI/MiniMax-M3.1-Flash | MiniMaxAI | 29.6% |
| 5 | moonshotai/Kimi-K3 | moonshotai | 28.3% |

#### [LMArena Agent](https://arena.ai/leaderboard/agent)
> Metric: `Score` · Models tracked: `78` · Updated `2026-12-18`

| Rank | Model | Org | Score |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 (Max) | anthropic | 0.346 |
| 2 | GPT-6.3 Astra (Max) | openai | 0.294 |
| 3 | Claude Opus 5.5 (Max) | anthropic | 0.275 |
| 4 | Gemini 4 Neon (xHigh) | google | 0.240 |
| 5 | Gemini 4 Carbon (High) | google | 0.212 |

#### [LMArena WebDev](https://arena.ai/leaderboard/code)
> Metric: `Elo` · Models tracked: `172` · Updated `2026-12-18`

| Rank | Model | Org | Elo |
|---:|---|---|---:|
| 1 | GPT-6.3 Astra (Max) | openai | 1942.4 |
| 2 | Claude Opus 5.5 (Max) | anthropic | 1818.7 |
| 3 | Claude Fable 5.2 (xHigh) | anthropic | 1817.7 |
| 4 | GPT-6.2 Astra (Max) | openai | 1776.9 |
| 5 | Claude Sonnet 5.5 (xHigh) | anthropic | 1771.1 |

#### [OSWorld 2.0 (Binary Accuracy)](https://osworld-v2.xlang.ai/)
> Metric: `Success Rate (%)` · Models tracked: `20` · Updated `2026-12-01`

| Rank | Model | Org | Success Rate (%) |
|---:|---|---|---:|
| 1 | Darwinx w/ Claude Opus 4.8 (max (thinking disabled)) | Claude | 44.4% |
| 2 | NVIDIA Open Computer Agent (NOCA) w/ Claude Opus 5.5 (max (planner and final assessor), high (executor)) | Claude | 44.4% |
| 3 | Claude Opus 5 (max) | Claude | 44.3% |
| 4 | Sai w/ Claude Opus 5 (max) | Claude | 41.7% |
| 5 | MuseSpark 1.3 (max) | MuseSpark | 39.2% |

#### [SWE-bench Live (lite)](https://swe-bench-live.github.io/)
> Metric: `Resolved (%)` · Models tracked: `25` · Updated `2026-12-03`

| Rank | Model | Org | Resolved (%) |
|---:|---|---|---:|
| 1 | TianxiCode + Deepseek-v4.1-Flash | — | 71.0% |
| 2 | Slingshot-v3.4.0 + GPT-5.6-Sol | — | 70.3% |
| 3 | AMI Agent + Claude-4.6-Opus | — | 63.0% |
| 4 | agav-agent + GPT-5.5 (Medium) | — | 62.0% |
| 5 | Slingshot-v3.3.0 + GPT-5.6-Sol | — | 44.7% |

#### [Terminal-Bench 4.1](https://www.tbench.ai/leaderboard/terminal-bench/4.1)
> Metric: `Accuracy (%)` · Models tracked: `73` · Updated `2026-12-20`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | Copilot Fusion (max) | {'url': 'https://github.com', 'label': 'GitHub'} | 71.2% |
| 2 | GPT-6.3 Astra (max) | {'url': 'https://openai.com', 'label': 'OpenAI'} | 68.2% |
| 3 | Opus 5.5 (max) | {'url': 'https://www.anthropic.com', 'label': 'Anthropic'} | 65.8% |
| 4 | Fable 5.2 (max) | {'url': 'https://www.anthropic.com', 'label': 'Anthropic'} | 65.8% |
| 5 | Gemini 4 Carbon (high) | {'url': 'https://about.google/', 'label': 'Google'} | 64.5% |

### 3. 前沿推理与数学 (Frontier Reasoning & Math)

#### [ARC Prize (ARC-AGI-2)](https://arcprize.org/leaderboard)
> Metric: `ARC-AGI-2 (%)` · Models tracked: `122` · Updated `2026-12-14`

| Rank | Model | Org | ARC-AGI-2 (%) |
|---:|---|---|---:|
| 1 | GPT-6.3 Astra | — | 95.8% |
| 2 | GPT-6.2 Astra | — | 95.8% |
| 3 | GPT-6 Astra | — | 95.0% |
| 4 | Gemini 4 Carbon | — | 94.2% |
| 5 | GPT-6.1 Sol | — | 94.2% |

#### [Epoch FrontierMath (Tiers 1-3 v2)](https://epoch.ai/benchmarks/frontiermath)
> Metric: `Accuracy (%)` · Models tracked: `143` · Updated `2026-12-18`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | claude-fable-5-2_max | Anthropic | 95.1% |
| 2 | gpt-6.3-astra_max | OpenAI | 94.4% |
| 3 | gpt-6.1-sol_max | OpenAI | 93.7% |
| 4 | gpt-6-astra_max | OpenAI | 93.7% |
| 5 | gpt-6.2-sol_max | OpenAI | 92.6% |

#### [Epoch FrontierMath (Tier 4 v2)](https://epoch.ai/benchmarks/frontiermath)
> Metric: `Accuracy (%)` · Models tracked: `99` · Updated `2026-12-18`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | gpt-6.3-astra_max | OpenAI | 100.0% |
| 2 | claude-fable-5-2_max | Anthropic | 100.0% |
| 3 | gpt-6.2-astra_max | OpenAI | 100.0% |
| 4 | gpt-6.1-sol_max | OpenAI | 100.0% |
| 5 | gpt-6-astra_high | OpenAI | 97.6% |

#### [GPQA Diamond (Epoch AI)](https://epoch.ai/benchmarks/gpqa-diamond)
> Metric: `Accuracy (%)` · Models tracked: `360` · Updated `2026-12-18`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | gpt-6.2-astra_max | OpenAI | 96.8% |
| 2 | gemini-4-hydrogen_xhigh | Google DeepMind | 96.8% |
| 3 | gpt-6.3-astra_max | OpenAI | 96.5% |
| 4 | gemini-4-carbon_high | Google DeepMind | 96.5% |
| 5 | gemini-4-argon_high | Google DeepMind | 96.4% |

#### [Humanity's Last Exam (Epoch Mirror)](https://epoch.ai/benchmarks)
> Metric: `Accuracy (%)` · Models tracked: `51` · Updated `2026-10-07`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | gpt-6-astra_unknown | OpenAI | 54.8% |
| 2 | claude-fable-5-1_xhigh | Anthropic | 46.5% |
| 3 | gemini-3.1-pro-preview | Google DeepMind | 46.4% |
| 4 | claude-sonnet-5-5_xhigh | Anthropic | 46.1% |
| 5 | gemini-3.8-flash_unknown | Google DeepMind | 44.5% |

#### [MathArena (Competition Math)](https://matharena.ai/models)
> Metric: `Expected Performance (%)` · Models tracked: `126` · Updated `2026-12-14`

| Rank | Model | Org | Expected Performance (%) |
|---:|---|---|---:|
| 1 | GPT-6.3 Astra (max) | OpenAI | 97.7% |
| 2 | GPT-6.2 Astra (max) | OpenAI | 86.4% |
| 3 | Gemini 4 Neon (high) | Google | 84.8% |
| 4 | GPT-6.2 Sol (max) | OpenAI | 83.4% |
| 5 | Gemini 4 Carbon (high) | Google | 80.4% |

#### [SimpleBench (Commonsense Reasoning)](https://simple-bench.com/)
> Metric: `Score (%)` · Models tracked: `122` · Updated `2026-12-19`

| Rank | Model | Org | Score (%) |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | Anthropic | 94.9% |
| 2 | Gemini 4 Neon | Google | 94.4% |
| 3 | Gemini 4 Carbon | Google | 92.6% |
| 4 | Gemini 4 Helium | Google | 92.6% |
| 5 | Gemini 4 Argon | Google | 91.7% |

### 4. 事实性、搜索与幻觉 (Factuality, Search & Hallucination)

#### [Fiction.liveBench (Epoch Mirror)](https://epoch.ai/benchmarks)
> Metric: `Score (%)` · Models tracked: `43` · Updated `2026-01-27`

| Rank | Model | Org | Score (%) |
|---:|---|---|---:|
| 1 | o3-2025-04-16_medium | OpenAI | 100.0% |
| 2 | gpt-5-2025-08-07_medium | OpenAI | 96.9% |
| 3 | grok-4-0709 | xAI | 96.9% |
| 4 | gemini-2.5-pro-exp-03-25 | Google DeepMind | 90.6% |
| 5 | o3-pro-2025-06-10_medium | OpenAI | 88.9% |

#### [SimpleQA Verified (Epoch AI)](https://epoch.ai/benchmarks)
> Metric: `Accuracy (%)` · Models tracked: `122` · Updated `2026-12-18`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | claude-fable-5-2_max | Anthropic | 94.0% |
| 2 | gpt-6.2-astra_max | OpenAI | 78.5% |
| 3 | gemini-4-carbon_high | Google DeepMind | 77.7% |
| 4 | gpt-6.3-astra_max | OpenAI | 76.4% |
| 5 | gemini-4-argon_high | Google DeepMind | 76.0% |

#### [LMArena Search](https://arena.ai/leaderboard/search)
> Metric: `Elo` · Models tracked: `45` · Updated `2026-11-19`

| Rank | Model | Org | Elo |
|---:|---|---|---:|
| 1 | Amazon-Web-Search-Agent | amazon | 1266.3 |
| 2 | Qwen3.8-Max | alibaba | 1260.9 |
| 3 | GPT-5.6 Sol (xHigh) | openai | 1256.2 |
| 4 | Claude Opus 4.6 (Search) | anthropic | 1251.6 |
| 5 | GPT-5.5 (Search) | openai | 1246.4 |

#### [Vectara Hallucination Rate (Lower is Better)](https://huggingface.co/spaces/vectara/leaderboard)
> Metric: `Hallucination (%)` · Models tracked: `120`

| Rank | Model | Org | Hallucination (%) |
|---:|---|---|---:|
| 1 | antgroup/finix_s1_32b- | antgroup | 1.8% |
| 2 | openai/gpt-5.4-nano-2026-03-17 | openai | 3.1% |
| 3 | google/gemini-2.5-flash-lite- | google | 3.3% |
| 4 | microsoft/Phi-4- | microsoft | 3.7% |
| 5 | meta-llama/Llama-3.3-70B-Instruct-Turbo- | meta-llama | 4.1% |

### 5. 多模态：视觉 / 生图 / 视频 (Multimodal)

#### [LMArena Text-to-Image](https://arena.ai/leaderboard/text-to-image)
> Metric: `Elo` · Models tracked: `90` · Updated `2026-12-16`

| Rank | Model | Org | Elo |
|---:|---|---|---:|
| 1 | GPT-Image-2.5 Sunburst | openai | 1428.5 |
| 2 | GPT-Image-2.6 Sunburst (Medium) | openai | 1415.4 |
| 3 | GPT-Image-2.5 Flare | openai | 1399.2 |
| 4 | GPT-Image-2 (Medium) | openai | 1380.3 |
| 5 | MAI-Image-2.7 | microsoft-ai | 1377.5 |

#### [LMArena Text-to-Video](https://arena.ai/leaderboard/text-to-video)
> Metric: `Elo` · Models tracked: `52` · Updated `2026-12-16`

| Rank | Model | Org | Elo |
|---:|---|---|---:|
| 1 | Muse Video 2 | meta | 1594.8 |
| 2 | Gemini Omni 1.2 Flash | google | 1539.4 |
| 3 | Gemini Omni 1.1 Flash | google | 1513.3 |
| 4 | Gemini Omni Flash | google | 1511.3 |
| 5 | kling-4.0-20261103 | kling | 1507.2 |

#### [LMArena Vision](https://arena.ai/leaderboard/vision)
> Metric: `Elo` · Models tracked: `170` · Updated `2026-11-25`

| Rank | Model | Org | Elo |
|---:|---|---|---:|
| 1 | Claude Fable 5 (High) | anthropic | 1325.7 |
| 2 | Claude Fable 5.1 (Max) | anthropic | 1320.8 |
| 3 | Claude Opus 5.5 (High) | anthropic | 1320.7 |
| 4 | Claude Opus 4.7 | anthropic | 1317.6 |
| 5 | Claude Opus 5 (High) | anthropic | 1317.0 |

### 6. 中文与国内评测 (Chinese & Domestic)

#### [LAC-Bench 中国法律实务 Agent](https://lac-bench.org.cn/leaderboard.html)
> Metric: `Overall CSR` · Models tracked: `14`

| Rank | Model | Org | Overall CSR |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | — | 66.3 |
| 2 | Claude Opus 5.5 | — | 64.9 |
| 3 | GPT-6.3 Astra | — | 64.8 |
| 4 | GPT-6.2 Astra | — | 61.6 |
| 5 | GLM-5.4 | — | 59.5 |

#### [MedBench 医疗智能体 (Agent)](https://medbench.opencompass.org.cn/leaderboard)
> Metric: `Overall Score` · Models tracked: `10`

| Rank | Model | Org | Overall Score |
|---:|---|---|---:|
| 1 | 星火医疗大模型 | 讯飞医疗科技股份有限公司 | 99.6 |
| 2 | U2-Med | 云知声智能科技股份有限公司 | 99.2 |
| 3 | 健康画像 | 上海市静安区卫生信息中心 | 98.4 |
| 4 | 移动康养AI基座模型 | 中移（杭州）信息技术有限公司 | 98.0 |
| 5 | 微医医疗大模型 | 微医 | 97.7 |

#### [MedBench 医疗大模型 (LLM)](https://medbench.opencompass.org.cn/leaderboard)
> Metric: `Overall Score` · Models tracked: `10`

| Rank | Model | Org | Overall Score |
|---:|---|---|---:|
| 1 | 京医千询 | 京东健康 | 81.1 |
| 2 | 灵医大模型 | 百度智能云灵医智惠 | 78.4 |
| 3 | 华数智医-MDAM-Pro-2610 | 成都华西数字医疗科技有限公司 | 76.3 |
| 4 | 华数智医-MDAM-Flash | 成都华西数字医疗科技有限公司 | 75.7 |
| 5 | Med-Go静安医健芯基层版 | 上海市静安区卫生信息中心 | 74.5 |

#### [MedBench 医疗多模态 (VLM)](https://medbench.opencompass.org.cn/leaderboard)
> Metric: `Overall Score` · Models tracked: `10`

| Rank | Model | Org | Overall Score |
|---:|---|---|---:|
| 1 | iMed-6_Horus | DIAGENS | 66.5 |
| 2 | iMed-6_Thoth | DIAGENS | 64.4 |
| 3 | iMed-6_Aegis | DIAGENS | 61.7 |
| 4 | MentX-2.1 | 缘启智慧 | 61.1 |
| 5 | U2-RadiMed | 云知声智能科技股份有限公司 | 57.2 |

#### [ReLE 中文大模型评测](https://github.com/jeinlee1991/chinese-llm-benchmark)
> Metric: `ReLE 中文分` · Models tracked: `8`

| Rank | Model | Org | ReLE 中文分 |
|---:|---|---|---:|
| 1 | gemini-3-pro-preview(new) | — | 72.5 |
| 2 | DeepSeek-V3.2-Think | — | 70.9 |
| 3 | gpt-5.1-high(new) | — | 69.7 |
| 4 | gpt-5.1-medium(new) | — | 69.3 |
| 5 | gpt-5-2025-08-07 | — | 68.9 |

#### [SuperCLUE 中文总榜 (2026-11)](https://www.superclueai.com/)
> Metric: `总分` · Models tracked: `21` · Updated `2026-11`

| Rank | Model | Org | 总分 |
|---:|---|---|---:|
| 1 | Gemini-4-Argon | Google | 73.62 |
| 2 | GPT-6.1-Sol | OpenAI | 71.76 |
| 3 | Qwen4-Max | 阿里巴巴 | 61.61 |
| 4 | Kimi-K3.1-Pro | 月之暗面 | 61.46 |
| 5 | Hy4 | 腾讯 | 61.01 |

### 7. 领域专项：医疗 / 法律 / 金融 / 科研 / 预测 (Domain Specialists)

#### [Clinical Benchmarks (Medical Composite Index)](https://clinicalbenchmarks.ai/)
> Metric: `Index Score` · Models tracked: `161`

| Rank | Model | Org | Index Score |
|---:|---|---|---:|
| 1 | Claude Fable 5.2 | anthropic | 64.8 |
| 2 | Claude Opus 5.5 | anthropic | 63.1 |
| 3 | Claude Sonnet 5.5 | anthropic | 62.2 |
| 4 | Gemini 4 Neon | google | 59.3 |
| 5 | GPT-6.3 Astra | openai | 59.3 |

#### [ForecastBench (Tournament Overall)](https://www.forecastbench.org/leaderboards/)
> Metric: `Overall Score` · Models tracked: `413`

| Rank | Model | Org | Overall Score |
|---:|---|---|---:|
| 1 | adaptive ensemble 1 | NeuroFusion | 68.5 |
| 2 | hybrid ensemble 1 | NeuroFusion | 68.2 |
| 3 | fire hedgehog | Google DeepMind | 67.5 |
| 4 | Superforecaster median forecast | ForecastBench | 67.5 |
| 5 | blue croc | Google DeepMind | 67.2 |

#### [Vals Finance Agent (HF Official)](https://www.vals.ai/benchmarks/fabv2-1)
> Metric: `Accuracy (%)` · Models tracked: `16`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | deepseek-ai/DeepSeek-V4.1-Flash | deepseek-ai | 65.4% |
| 2 | zai-org/GLM-5.3 | zai-org | 65.0% |
| 3 | deepseek-ai/DeepSeek-V4.1-Flash-1017 | deepseek-ai | 62.9% |
| 4 | mistralai/Mistral-Large-4-1T-A52B | mistralai | 61.7% |
| 5 | tencent/Hy4-preview | tencent | 61.6% |

#### [Vals Finance Index](https://www.vals.ai/benchmarks/finance_index)
> Metric: `Accuracy (%)` · Models tracked: `55`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | Gemini 4 Neon | — | 68.31% |
| 2 | Gemini 4 Carbon | — | 67.05% |
| 3 | Gemini 4 Hydrogen | — | 66.14% |
| 4 | Gemini 4 Argon | — | 66.00% |
| 5 | Claude Opus 5.5 | — | 65.34% |

#### [Vals Legal Index](https://www.vals.ai/benchmarks/legal_index)
> Metric: `Accuracy (%)` · Models tracked: `47`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | Astra for Law | — | 81.06% |
| 2 | Gemini 4 Neon | — | 80.75% |
| 3 | Gemini 4 Carbon | — | 79.98% |
| 4 | Gemini Helium | — | 79.91% |
| 5 | Gemini 4 Argon | — | 79.68% |

#### [Vals Science Index](https://www.vals.ai/benchmarks/science_index)
> Metric: `Accuracy (%)` · Models tracked: `33`

| Rank | Model | Org | Accuracy (%) |
|---:|---|---|---:|
| 1 | GPT-6.3 Astra | — | 73.83% |
| 2 | GPT-6.2 Astra | — | 71.77% |
| 3 | GPT-6 Astra | — | 66.99% |
| 4 | Claude Fable 5.2 | — | 65.17% |
| 5 | Gemini 4 Neon | — | 64.54% |

## 近期评测动态（RSS/Atom）

- `2026-12-19` **[METR]** [Five Basic Questions About Reward Hacking on METR Tasks](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/)
- `2026-12-18` **[Vals AI]** [Your benchmark on Vals](https://www.vals.ai/news/community-benchmarks)
- `2026-12-18` **[Epoch AI]** [Evidence of distillation in AI models' outputs](https://epoch.ai/publications/evidence-of-distillation)
- `2026-12-17` **[MLCommons]** [Energy Benchmarking for AI Systems: Bringing MLPerf Power and Redfish Together](https://mlcommons.org/2026/12/energy-benchmarking-for-ai-systems/)
- `2026-12-17` **[Vals AI]** [What About Bob? IBM’s Coding Agent on SWE-bench Multimodal](https://www.vals.ai/research/ibm-bob-swebench-multimodal)
- `2026-12-17` **[METR]** [Open-Source Agent Evaluation Platform](https://metr.org/blog/2026-12-17-hawk/)
- `2026-12-17` **[Hamel Husain]** [Lies, Damned Lies, and AI Benchmarks](https://hamel.dev/blog/posts/benchmarks/)
- `2026-12-17` **[Epoch AI]** [GPT-6.3 Astra beats average human players in Slay the Spire 2's Dread Mode, but trails the top human](https://epoch.ai/data-insights/slay-the-spire-2-dread-mode)
- `2026-12-17` **[HuggingFace Blog]** [Mapping the AI Evaluation Ecosystem: Expertise, Access and Openness](https://huggingface.co/blog/mapping-evaluation-ecosystem)
- `2026-12-16` **[MLCommons]** [Agentic Security 1.0 launch wraps up a busy year for Candela](https://mlcommons.org/2026/12/agentic-security-1-0-launch/)
- `2026-12-16` **[Vals AI]** [Self-Knowledge: Models Don’t Know What They’re Good At](https://www.vals.ai/research/models-dont-know-what-theyre-good-at)
- `2026-12-16` **[Vals AI]** [The proof is in the tweet](https://www.vals.ai/research/the-proof-is-in-the-tweet)
- `2026-12-16` **[Epoch AI]** [Testing the limits of inference scaling for research mathematics](https://epoch.ai/publications/inference-scaling-research-mathematics)
- `2026-12-16` **[Latent Space]** [How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest](https://latent.space/p/harbor/)
- `2026-12-15` **[MLCommons]** [Fine-tuning Llama 2 70B under a 10 kW rack limit](https://mlcommons.org/2026/12/fine-tuning-llama-10-kw-rack/)

## 数据源运行状态

| Collector | Status | Boards | Duration | Notes |
|---|---|---:|---:|---|
| `clinical_bench` | OK | 1 | 0.4s | — |
| `epoch_ai` | OK | 7 | 0.6s | — |
| `forecastbench` | OK | 1 | 0.3s | — |
| `gaia` | OK | 1 | 0.6s | — |
| `hf_official` | OK | 2 | 0.2s | — |
| `html_boards` | OK | 9 | 5.5s | — |
| `livebench` | OK | 1 | 0.7s | — |
| `lmarena` | OK | 7 | 1.7s | — |
| `medbench` | OK | 3 | 0.9s | — |
| `osworld` | OK | 1 | 0.2s | — |
| `simplebench` | OK | 1 | 0.1s | — |
| `superclue` | OK | 1 | 1.2s | — |
| `swe_bench_live` | OK | 1 | 0.2s | — |
| `terminal_bench` | OK | 1 | 1.7s | — |
| `vectara` | OK | 1 | 0.5s | — |
| `news_rss` | OK | 40 items | 6.5s | — |

## 本地运行

```bash
pip install -r requirements.txt
python scripts/collect.py
python scripts/diff_weekly.py
python scripts/render.py
pytest -q
```

可选环境变量：`AA_API_KEY`（配置后 Artificial Analysis 优先走官方 Data API，否则自动降级解析官方 SSR 表格）。
