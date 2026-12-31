# 科研雷达 · 2026-12-31（周四）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 11:08 · 抓取窗口 12-29 19:08 → 现在 · 候选 754 → 本轮入库 53 → 今日累计 **6**（本次 +2） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Cocrystal Engineering Enables Tunable Mechanical and Photomechanical Responses in Cyanosti…（9.6）
- **本周条目最多**：化学相关生成模型（分子、材料与反应）（17 篇）
- **构成**：机器学习势与通用势函数（MLIP / UMA） 3 · 分子晶体结构预测（CSP）与能量图景 1 · 化学相关生成模型（分子、材料与反应） 1 · 晶体生成模型与逆向设计 1

## 今日最值得看

1. **[Cocrystal Engineering Enables Tunable Mechanical and Photomechanical Responses in Cyanostilbene Molecular Crystals](https://doi.org/10.1021/acs.cgd.6c01479)**
   `CSP` · *Crystal Growth & Design* · 2026-12-30
   <sub>命中：molecular crystals、crystal packing、cocrystal</sub>
   > Intermolecular interactions and crystal packing play a very important role in the mechanical flexibility of organic molecular crystals. However, most of the π-conjugated molecular crystals are intrinsically fragile.

2. **[Quantifying numerical uncertainty in lattice thermal conductivity predictions](https://arxiv.org/abs/2612.47824)**
   `MLIP` · *arXiv* · 2026-12-30 · [PDF](https://arxiv.org/pdf/2612.47824)
   <sub>命中：machine learning interatomic potential、uncertainty quantification、interatomic potential</sub>
   > Reliable first-principles predictions of lattice thermal conductivity require quantifying numerical uncertainty, yet a single reported value hides sensitivity to computational settings.

3. **[Evolutionary structure prediction and first-principles study of missing binary compounds in the B-Te system](https://arxiv.org/abs/2612.47208)**
   `MLIP` · *arXiv* · 2026-12-29 · [PDF](https://arxiv.org/pdf/2612.47208)
   <sub>命中：machine learning interatomic potential、density functional theory、interatomic potential</sub>
   > Boron-rich solids combine structural diversity with exceptional physical properties. In contrast to the lighter chalcogens, tellurium is not known to form crystalline binary compounds with boron.

4. **[Pedagogical RL: Teaching Models to Teach Themselves with Privileged Information](https://arxiv.org/abs/2612.47284)**
   `生成模型` · *arXiv* · 2026-12-29 · [PDF](https://arxiv.org/pdf/2612.47284)
   <sub>命中：molecule generation</sub>
   > Typical LLM post-training algorithms operate $\textit{on-policy}$, and can therefore be notoriously sample-inefficient on tasks beyond the LLM's capabilities. They rely on $\textit{privileged information}$ (e.g., labeled final answer or execution feedback) to $\textit{evaluate}$ rollouts but not for $\textit{finding}$…

5. **[Structural Properties of Symmetric Tilt Grain Boundaries in Tungsten Trioxide Investigated through Molecular Dynamics Simulations](https://doi.org/10.1021/acs.jpcc.6c06538)**
   `MLIP` · *The Journal of Physical Chemistry C* · 2026-12-31
   <sub>命中：interatomic potential</sub>
   > A grain boundary (GB) in an oxide can significantly influence mechanical and transport behavior. In this work, an interatomic potential was developed for WO3 and utilized in molecular dynamics simulations to study the mechanical and transport properties of symmetric tilt GBs with different misorientations.

6. **[MagLM: A Domain-Adapted Large Language Model Framework for Magnetic-Property Prediction and Inverse Design](https://arxiv.org/abs/2612.47541)**
   `生成设计` `生成模型` `AI4S` · *arXiv* · 2026-12-30 · [PDF](https://arxiv.org/pdf/2612.47541)
   <sub>命中：inverse design、large language model、llm</sub>
   > Predictive design of magnetic materials requires models that connect composition and crystal structure to magnetic performance while accounting for the variability of experimental data.

## 按主题展开

_（今日无）_

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（69 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（79 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium
- **04-15**（105 天后）[MRS Spring Meeting](https://www.mrs.org/spring-meeting) — 材料信息学、机器学习势相关 session

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 693 | ok |
| crossref | 59 | ok |
| openalex | 116 | ok |
| rss | 6 | ok |
| github | 1 | ok |

> 原始 875 → 去重 754 → 剔除标题噪声 21 → 低相关度 680 → 入库 53。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
