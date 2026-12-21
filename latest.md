# 科研雷达 · 2026-12-21（周一）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 16:48 · 抓取窗口 12-20 00:48 → 现在 · 候选 855 → 本轮入库 56 → 今日累计 **11**（本次 +2） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Deep machine learning interatomic potential for vanadium oxide（6.5）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（29 篇）
- **构成**：机器学习势与通用势函数（MLIP / UMA） 5 · 化学相关生成模型（分子、材料与反应） 4 · 生成模型相关数学 1 · 分子晶体结构预测（CSP）与能量图景 1

## 今日最值得看

1. **[Deep machine learning interatomic potential for vanadium oxide](https://arxiv.org/abs/2612.29459)**
   `MLIP` · *arXiv* · 2026-12-17 · [PDF](https://arxiv.org/pdf/2612.29459)
   <sub>命中：machine learning interatomic potential、density functional theory、interatomic potential</sub>
   > Vanadium dioxide is a technologically important thermochromic material with many applications. A deep machine learning interatomic potential was developed for VO2 using density functional theory reference data spanning its thermochromic polymorphs VO2 (R) and VO2 (M1), non-thermochromic polymorphs VO2 (A) and VO2 (B),…

2. **[A machine-learned potential for charged defects in chalcogenide semiconductors](https://arxiv.org/abs/2612.29862)**
   `MLIP` · *arXiv* · 2026-12-18 · [PDF](https://arxiv.org/pdf/2612.29862)
   <sub>命中：machine-learned interatomic potential、density functional theory、interatomic potential</sub>
   > Charged point defects control doping and carrier recombination in chalcogenide solar absorbers, but density functional theory (DFT) calculations of their many charge states and configurations are expensive.

3. **[Machine learning interatomic potentials for electrochemistry: Merging GRACE with ACKS2 charge equilibration](https://arxiv.org/abs/2612.30432)**
   `MLIP` · *arXiv* · 2026-12-18 · [PDF](https://arxiv.org/pdf/2612.30432)
   <sub>命中：machine learning interatomic potential、density functional theory、interatomic potential</sub>
   > Simulating electrified systems on the required length and time scales to match experimental observations is a central challenge in atomistic modeling. Machine learning potentials are in principle able to reach these time scales; however, they typically fail to include the required physics in the form of charge transfer…

4. **[Do 3D Molecular Samplers Need a Neural Network Output at Every Step?](https://arxiv.org/abs/2612.30296)**
   `生成模型` · *arXiv* · 2026-12-18 · [PDF](https://arxiv.org/pdf/2612.30296)
   <sub>命中：molecular generation、flow matching</sub>
   > Sampling from pretrained 3D molecular diffusion and flow-matching models typically requires a fresh neural network output at every sampling step. However, this couples relatively inexpensive state updates with costly fresh-output computations, forcing both to occur at the same frequency.

5. **[Scalable Wannier Hamiltonian learning with long-range electrostatics for dynamically disordered materials](https://arxiv.org/abs/2612.30008)**
   `MLIP` · *arXiv* · 2026-12-18 · [PDF](https://arxiv.org/pdf/2612.30008)
   <sub>命中：machine-learned interatomic potential、interatomic potential</sub>
   > Machine-learned electronic Hamiltonians enable large-scale electronic-structure simulations, but achieving both accuracy and scalability in dynamically disordered bulk materials remains challenging. Here, we develop a scalable computational framework using methylammonium lead iodide (MAPbI$_3$) as an example.

6. **[Capturing Many-Body Effects for Metal Ions in Aqueous Phase through Developing Specialized Machine Learning Force Fields](https://doi.org/10.1021/acs.jctc.6c01475)**
   `MLIP` · *Journal of Chemical Theory and Computation* · 2026-12-21
   <sub>命中：equivariant、mace</sub>
   > Metal ion–ligand interactions govern reactivity, bioavailability, and catalytic function across chemistry and biology, yet the many-body effects underlying water exchange around multivalent metal ions remain difficult to capture with classical force fields.

## 按主题展开

### 分子晶体结构预测（CSP）与能量图景 · 持平

- **[Predicting the Charge Carrier Energy Landscape in Molecular Semiconductor Thin Films on Silica](https://doi.org/10.1021/acs.jctc.6c01389)**
  `CSP` · *Journal of Chemical Theory and Computation* · 2026-12-21
  <sub>命中：energy landscape</sub>
  > Organic semiconductor performance is governed by a subtle interplay between molecular properties, solid-state packing, mesoscale morphology, and interfacial phenomena, yet quantitative access to these…

### 化学相关生成模型（分子、材料与反应） · 持平

- **[Curriculum scheduled multi objective reinforcement learning with physical plausibility terms for structure based ligand design](https://arxiv.org/abs/2612.30414)**
  `生成模型` · *arXiv* · 2026-12-18 · [PDF](https://arxiv.org/pdf/2612.30414)
  <sub>命中：generative models、autoregressive</sub>
  > Generative models for structure based drug design often propose molecules that score well on predicted affinity but carry strained torsions and high internal energy, and such geometry rarely survives…

- **[ReFract: Projection-aware diffusion model with Radon-domain attention for noise-robust electron backscatter diffraction pattern restoration and crystallographic indexing](https://arxiv.org/abs/2612.30273)**
  `生成模型` `生成设计` · *arXiv* · 2026-12-18 · [PDF](https://arxiv.org/pdf/2612.30273)
  <sub>命中：diffusion model</sub>
  > Electron backscatter diffraction (EBSD) is a widely used technique for measuring the crystal orientation and microstructure of crystalline materials, recording a diffraction image, the Kikuchi pattern…

- **[One Bond Away: In Silico Training Spectra Turn De Novo Structure Elucidation Into Analog Recall](https://arxiv.org/abs/2612.31335)**
  `生成模型` · *arXiv* · 2026-12-18 · [PDF](https://arxiv.org/pdf/2612.31335)
  <sub>命中：de novo</sub>
  > MassSpecGym evaluates de novo molecular structure elucidation with experimental training and test molecules separated by at least ten bond edits, but simulated augmentation can reintroduce close test…

### 生成模型相关数学 · 持平

- **[A Bias-Variance Perspective on Diffusion Models and Flow Matching](https://arxiv.org/abs/2612.30701)**
  `生成数学` · *arXiv* · 2026-12-18 · [PDF](https://arxiv.org/pdf/2612.30701)
  <sub>命中：probability flow、flow matching</sub>
  > Diffusion models and flow matching can differ both in the velocity fields they target and in how accurately these fields are estimated from finite data.

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（79 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（89 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium
- **04-15**（115 天后）[MRS Spring Meeting](https://www.mrs.org/spring-meeting) — 材料信息学、机器学习势相关 session

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 709 | ok |
| crossref | 33 | ok |
| openalex | 111 | ok |
| rss | 105 | ok |
| github | 0 | ok |

> 原始 958 → 去重 855 → 剔除标题噪声 23 → 低相关度 776 → 入库 56。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
