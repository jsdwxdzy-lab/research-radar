# 科研雷达 · 2026-12-31（周四）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 17:20 · 抓取窗口 12-30 01:20 → 现在 · 候选 777 → 本轮入库 63 → 今日累计 **14**（本次 +5） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：SSCHA-based evolutionary crystal structure prediction at finite temperatures with account…（13.3）
- **本周条目最多**：化学相关生成模型（分子、材料与反应）（21 篇）
- **构成**：机器学习势与通用势函数（MLIP / UMA） 6 · 化学相关生成模型（分子、材料与反应） 4 · 分子晶体结构预测（CSP）与能量图景 3 · 晶体生成模型与逆向设计 1

## 今日最值得看

1. **[SSCHA-based evolutionary crystal structure prediction at finite temperatures with account for quantum nuclear motion](https://doi.org/10.1038/s41524-026-02333-1)**
   `CSP` · *npj Computational Materials* · 2026-12-30
   <sub>命中：crystal structure prediction (csp)、crystal structure prediction、crystal structure、energy landscape</sub>
   > Reliable crystal structure prediction (CSP) at finite temperatures, including quantum anharmonic effects, remains challenging but is particularly important for systems containing light atoms such as superconducting hydrides.

2. **[OMC-bench and AtomBit-OMC: task-aligned benchmarks and robust, interpretable machine-learned interatomic potentials for organic molecular crystals](https://doi.org/10.1038/s41524-026-02315-3)**
   `CSP` · *npj Computational Materials* · 2026-12-30
   <sub>命中：molecular crystals、polymorphism、polymorph、cocrystal</sub>
   > Organic molecular crystals (OMCs) underpin key applications in pharmaceuticals and functional materials, but accurate atomistic simulation remains difficult because OMC stability depends on subtle noncovalent interactions, conformational flexibility, and polymorphism.

3. **[Cocrystal Engineering Enables Tunable Mechanical and Photomechanical Responses in Cyanostilbene Molecular Crystals](https://doi.org/10.1021/acs.cgd.6c01479)**
   `CSP` · *Crystal Growth & Design* · 2026-12-30
   <sub>命中：molecular crystals、crystal packing、cocrystal</sub>
   > Intermolecular interactions and crystal packing play a very important role in the mechanical flexibility of organic molecular crystals. However, most of the π-conjugated molecular crystals are intrinsically fragile.

4. **[Dynamic bond reconfiguration drives crack-tip carbon migration to strengthen iron grain boundaries](https://doi.org/10.1038/s41524-026-02352-y)**
   `MLIP` · *npj Computational Materials* · 2026-12-30
   <sub>命中：machine learning interatomic potential、interatomic potential</sub>
   > Developing stronger alloys is essential for structural applications, but their reliability is limited by brittle cracking along general grain boundaries (GGBs). Solute segregation can control grain-boundary fracture, yet its effects are typically interpreted in terms of static cohesion changes before and after interfac…

5. **[Quantifying numerical uncertainty in lattice thermal conductivity predictions](https://arxiv.org/abs/2612.47824)**
   `MLIP` · *arXiv* · 2026-12-30 · [PDF](https://arxiv.org/pdf/2612.47824)
   <sub>命中：machine learning interatomic potential、uncertainty quantification、interatomic potential</sub>
   > Reliable first-principles predictions of lattice thermal conductivity require quantifying numerical uncertainty, yet a single reported value hides sensitivity to computational settings.

6. **[Evolutionary structure prediction and first-principles study of missing binary compounds in the B-Te system](https://arxiv.org/abs/2612.47208)**
   `MLIP` · *arXiv* · 2026-12-29 · [PDF](https://arxiv.org/pdf/2612.47208)
   <sub>命中：machine learning interatomic potential、density functional theory、interatomic potential</sub>
   > Boron-rich solids combine structural diversity with exceptional physical properties. In contrast to the lighter chalcogens, tellurium is not known to form crystalline binary compounds with boron.

## 按主题展开

### 晶体生成模型与逆向设计 · 持平

- **[MagLM: A Domain-Adapted Large Language Model Framework for Magnetic-Property Prediction and Inverse Design](https://arxiv.org/abs/2612.47541)**
  `生成设计` `生成模型` `AI4S` · *arXiv* · 2026-12-30 · [PDF](https://arxiv.org/pdf/2612.47541) · 多源×2
  <sub>命中：inverse design、large language model、llm</sub>
  > Predictive design of magnetic materials requires models that connect composition and crystal structure to magnetic performance while accounting for the variability of experimental data.

### 化学相关生成模型（分子、材料与反应） · 持平

- **[R-DiT: Recursive Diffusion Transformers](https://arxiv.org/abs/2612.48479)**
  `生成模型` · *arXiv* · 2026-12-30 · [PDF](https://arxiv.org/pdf/2612.48479)
  <sub>命中：diffusion transformer、diffusion models</sub>
  > Diffusion models have primarily scaled along two axes: increasing the number of model estimations and increasing the capacity of the denoiser.

- **[MolLift: Target-State 3D Conformer Generation under Partial 2D Projection Constraints](https://doi.org/10.64898/2026.12.29.777243)**
  `生成模型` · *bioRxiv (Cold Spring Harbor Laboratory)* · 2026-12-30
  <sub>命中：conformer generation</sub>
  > Molecular function frequently depends on specific three-dimensional conformational states, yet isolating a state of interest within ensembles generated solely from molecular connectivity remains chall…

- **[Pedagogical RL: Teaching Models to Teach Themselves with Privileged Information](https://arxiv.org/abs/2612.47284)**
  `生成模型` · *arXiv* · 2026-12-29 · [PDF](https://arxiv.org/pdf/2612.47284)
  <sub>命中：molecule generation</sub>
  > Typical LLM post-training algorithms operate $\textit{on-policy}$, and can therefore be notoriously sample-inefficient on tasks beyond the LLM's capabilities.

- **[Kill Matching: learning to generate structured data with killed Markov chains](https://arxiv.org/abs/2612.48278)**
  `生成模型` · *arXiv* · 2026-12-30 · [PDF](https://arxiv.org/pdf/2612.48278)
  <sub>命中：molecule generation</sub>
  > Many structured objects can be built one step at a time, e.g. a molecule by adding atoms and bonds. New objects can be generated by a random walk that takes these steps until it is killed, returning i…

### 机器学习势与通用势函数（MLIP / UMA） · 回落 ↓0.6×

- **[Extrapolating Field Response and Long-Range Interactions with Machine Learning Interatomic Potentials](https://doi.org/10.26434/chemrxiv.15015228/v1)**
  `MLIP` · *ChemRxiv* · 2026-12-30
  <sub>命中：equivariant、mlip</sub>
  > Machine learning interatomic potentials (MLIPs) enable high-throughput simulations of materials. Recently, equivariant message-passing neural networks (MPNNs) have substantially improved the data effi…

- **[Force-guided flow matching unlocks transition-state kinetics for heterogeneous catalyst discovery](https://arxiv.org/abs/2612.48191)**
  `MLIP` `生成模型` · *arXiv* · 2026-12-30 · [PDF](https://arxiv.org/pdf/2612.48191)
  <sub>命中：interatomic potential、equivariant、flow matching</sub>
  > Heterogeneous catalyst discovery depends on activation barriers across thermodynamically exposed facets and competing active sites, yet computational kinetics remains split between slow trajectory sea…

- **[Structural Properties of Symmetric Tilt Grain Boundaries in Tungsten Trioxide Investigated through Molecular Dynamics Simulations](https://doi.org/10.1021/acs.jpcc.6c06538)**
  `MLIP` · *The Journal of Physical Chemistry C* · 2026-12-31
  <sub>命中：interatomic potential</sub>
  > A grain boundary (GB) in an oxide can significantly influence mechanical and transport behavior. In this work, an interatomic potential was developed for WO3 and utilized in molecular dynamics simulat…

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
| arxiv | 719 | ok |
| crossref | 39 | ok |
| openalex | 134 | ok |
| rss | 6 | ok |
| github | 1 | ok |

> 原始 899 → 去重 777 → 剔除标题噪声 23 → 低相关度 691 → 入库 63。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
