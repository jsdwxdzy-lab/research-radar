# 科研雷达 · 2026-12-22（周二）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 12:48 · 抓取窗口 12-20 20:48 → 现在 · 候选 840 → 本轮入库 54 → 今日累计 **6**（本次 +1） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：CatWalk: Reaction Pathway Generation and Transition State Sampling via Score-Based Diffusi…（10.0）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（23 篇）
- **构成**：化学相关生成模型（分子、材料与反应） 3 · 晶体生成模型与逆向设计 1 · 分子晶体结构预测（CSP）与能量图景 1 · 机器学习势与通用势函数（MLIP / UMA） 1

## 今日最值得看

1. **[CatWalk: Reaction Pathway Generation and Transition State Sampling via Score-Based Diffusion Models](https://doi.org/10.1021/acs.jctc.6c01780)**
   `生成模型` `MLIP` · *Journal of Chemical Theory and Computation* · 2026-12-21
   <sub>命中：diffusion models、diffusion model、score-based、machine-learned interatomic potential、interatomic potential 等 6 个</sub>
   > Computing transition states for heterogeneous catalyst surface reactions is computationally demanding due to the relatively high cost of precisely locating a saddle point using ab initio electronic structure calculations.

2. **[FamilySpaceV2: Joint Composition and Structure Control for Crystal Generation](https://arxiv.org/abs/2612.31873)**
   `生成设计` `生成模型` · *arXiv* · 2026-12-19 · [PDF](https://arxiv.org/pdf/2612.31873)
   <sub>命中：crystal generation、generative models、flow matching</sub>
   > Material properties depend on both chemical composition and crystal structure, making joint control of these two aspects important for targeted materials discovery. However, existing generative models primarily focus on either composition or structure control, while their joint control remains relatively underexplored.…

3. **[COFAT: Correlation-Aware Query Design for Controllable Generation](https://arxiv.org/abs/2612.31560)**
   `生成模型` · *arXiv* · 2026-12-18 · [PDF](https://arxiv.org/pdf/2612.31560)
   <sub>命中：molecule generation、generative models</sub>
   > Conditional generative models should not only produce realistic samples but also reliably follow the requests they are given. Evaluating this requires checking four things: whether the requested attribute combination is feasible, whether the generated sample is obedient to it, and whether it remains realistic and novel…

4. **[AI-resistance of materials science: the château fort in the AI era](https://arxiv.org/abs/2612.31364)**
   `CSP` · *arXiv* · 2026-12-19 · [PDF](https://arxiv.org/pdf/2612.31364)
   <sub>命中：crystal structure prediction、crystal structure</sub>
   > Artificial intelligence (AI) has achieved remarkable success across multiple academic fields, particularly in mathematics and other abstract disciplines. In experimental sciences such as materials science, however, AI has primarily accelerated screening and candidate proposal rather than resolving general fundamental p…

5. **[Design Rules for Ultraviolet-C-Stable Organic Photovoltaic Active Layers: Predictive Modeling Points to Non-Fused Ring Electron Acceptors](https://doi.org/10.1021/jacs.6c21430)**
   `生成模型` · *Journal of the American Chemical Society* · 2026-12-21
   <sub>命中：inverse design</sub>
   > Ultraviolet (UV) radiation is a major contributor to the degradation of organic photovoltaics (OPV), making intrinsic UV stability a crucial consideration in active layer material design.

6. **[Foundation force fields as thermodynamic potentials](https://arxiv.org/abs/2612.32585)**
   `MLIP` · *arXiv* · 2026-12-19 · [PDF](https://arxiv.org/pdf/2612.32585)
   <sub>命中：density functional theory、equivariant、fine-tuning</sub>
   > Universal machine-learned force fields predict ground-state properties across the periodic table at near density functional theory accuracy. However, experiments impose conditions such as added charge, hot electrons, and applied fields, each currently requiring a purpose-built model.

## 按主题展开

_（今日无）_

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（78 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（88 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium
- **04-15**（114 天后）[MRS Spring Meeting](https://www.mrs.org/spring-meeting) — 材料信息学、机器学习势相关 session

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 688 | ok |
| crossref | 85 | ok |
| openalex | 115 | ok |
| rss | 70 | ok |
| github | 0 | ok |

> 原始 958 → 去重 840 → 剔除标题噪声 26 → 低相关度 760 → 入库 54。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
