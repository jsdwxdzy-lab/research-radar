# 科研雷达 · 2026-12-23（周三）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 11:27 · 抓取窗口 12-21 19:27 → 现在 · 候选 913 → 本轮入库 63 → 今日累计 **6**（本次 +1） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Machine-Learned Interatomic Forces as Inference-Time Physical Guidance for All-Atom Diffus…（12.2）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（26 篇）
- **构成**：化学相关生成模型（分子、材料与反应） 2 · 分子晶体结构预测（CSP）与能量图景 2 · 机器学习势与通用势函数（MLIP / UMA） 1 · AI for Science 方法与自动化 1

## 今日最值得看

1. **[Machine-Learned Interatomic Forces as Inference-Time Physical Guidance for All-Atom Diffusion Peptide Design](https://doi.org/10.1021/acs.jctc.6c01990)**
   `MLIP` · *Journal of Chemical Theory and Computation* · 2026-12-22
   <sub>命中：machine-learned interatomic potential、interatomic potential、mlip、mace</sub>
   > Diffusion-based biomolecular generative models can efficiently explore peptide-receptor sequence-structure space, but the learned generative distribution does not explicitly represent the underlying atomistic potential-energy landscape.

2. **[Geometric Deep Learning for Molecular Modelling and Design](https://arxiv.org/abs/2612.35952)**
   `生成模型` · *arXiv* · 2026-12-21 · [PDF](https://arxiv.org/pdf/2612.35952)
   <sub>命中：diffusion transformer、molecular generation、inverse design</sub>
   > Molecules are the foundations of biological life and physical materials. Computational modelling of molecular behaviour remains a grand challenge as molecules span a spectrum of complexity: from periodic crystals to non-periodic biomolecules; from small drug-like molecules to massive proteins; and from data-rich to dat…

3. **[Agentic Nanoindentation](https://arxiv.org/abs/2612.35516)**
   `AI4S` · *arXiv* · 2026-12-21 · [PDF](https://arxiv.org/pdf/2612.35516)
   <sub>命中：bayesian optimization、large language model、autonomous、benchmark、agent 等 6 个</sub>
   > Large language model (LLM) agents now operate laboratory instruments, extending self-driving laboratories from closed-loop Bayesian optimization toward hypothesis-driven autonomous experimentation.

4. **[GeneMorphGen: Gene Expression-Aware Reference-Guided Conditional Generation for 3D Neuron Morphology](https://arxiv.org/abs/2612.36609)**
   `生成模型` · *arXiv* · 2026-12-22 · [PDF](https://arxiv.org/pdf/2612.36609)
   <sub>命中：generative models、autoregressive</sub>
   > Neuronal morphology is closely linked to transcriptomic identity, yet existing generative models for 3D neuron synthesis rely solely on morphological signals, ignoring underlying molecular context.

5. **[Spray Drying of Metastable β-Glycine: Critical Process Parameters and Polymer-Mediated Stabilization](https://doi.org/10.1039/d6ce00747c)**
   `CSP` · *CrystEngComm* · 2026-12-22
   <sub>命中：polymorph</sub>
   > β-Glycine, the least stable polymorph of glycine at ambient-pressure, has gained interest as a bio-based piezoelectric material. It has been formed using several processes, including spray drying, freeze-drying, crystallisation from...

6. **[Crystal Structures, Magnetism and Mesomorphism in Dodecylpyridinium Tetrachlorometallates: The Role of Metal Identity](https://doi.org/10.1021/acs.cgd.6c01416)**
   `CSP` · *Crystal Growth & Design* · 2026-12-22
   <sub>命中：crystal packing</sub>
   > Varying the metal center in the tetrachlorometallate anion while keeping the C12py+ cation constant shows that, unlike magnetism, the thermal phase sequence cannot be reliably inferred from crystal packing alone.

## 按主题展开

_（今日无）_

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（77 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（87 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium
- **04-15**（113 天后）[MRS Spring Meeting](https://www.mrs.org/spring-meeting) — 材料信息学、机器学习势相关 session

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 747 | ok |
| crossref | 122 | ok |
| openalex | 115 | ok |
| rss | 59 | ok |
| github | 0 | ok |

> 原始 1043 → 去重 913 → 剔除标题噪声 31 → 低相关度 819 → 入库 63。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
