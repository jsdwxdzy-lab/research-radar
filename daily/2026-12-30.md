# 科研雷达 · 2026-12-30（周三）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 17:15 · 抓取窗口 12-29 01:15 → 现在 · 候选 773 → 本轮入库 51 → 今日累计 **11**（本次 +2） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Accurate and efficient finite-temperature molecular dynamics across materials with a unive…（10.5）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（18 篇）
- **构成**：机器学习势与通用势函数（MLIP / UMA） 5 · 化学相关生成模型（分子、材料与反应） 3 · 分子晶体结构预测（CSP）与能量图景 2 · 生成模型相关数学 1

## 今日最值得看

1. **[Accurate and efficient finite-temperature molecular dynamics across materials with a universal interatomic potential](https://arxiv.org/abs/2612.46237)**
   `MLIP` · *arXiv* · 2026-12-29 · [PDF](https://arxiv.org/pdf/2612.46237) · 多源×2
   <sub>命中：machine learning interatomic potential、density functional theory、interatomic potential、mattersim、mace</sub>
   > Finite-temperature molecular dynamics requires accurate interatomic potentials and extensive sampling. Here we introduce DPA4-OpenMD, a universal machine-learning interatomic potential for such simulations.

2. **[SQUID: Structure- and Quantum-field-informed Inverse Molecular Designer](https://arxiv.org/abs/2612.45890)**
   `生成模型` · *arXiv* · 2026-12-29 · [PDF](https://arxiv.org/pdf/2612.45890)
   <sub>命中：generative models、generative model、de novo</sub>
   > Molecular recognition is governed by electrostatics, yet deep generative models of 3D molecular structure rarely exploit them. Here we present SQUID, a generative model of protein-bound ligands conditioned on quantum-mechanical electrostatic potential (ESP) fields computed at the GFN2-xTB level on surface point clouds.…

3. **[Physically Aware Post-Training for Diffusion-Based Protein Dynamics](https://arxiv.org/abs/2612.46024)**
   `生成模型` · *arXiv* · 2026-12-29 · [PDF](https://arxiv.org/pdf/2612.46024)
   <sub>命中：diffusion models、diffusion model、autoregressive</sub>
   > Molecular dynamics (MD) has been proven to be an effective tool for simulating protein ensembles, kinetics, and state transitions. Inspired by the autoregressive nature of classical MD, autoregressive diffusion models have been proposed to offer significant speedups for simulating microsecond-scale protein dynamics.

4. **[Parsimonious Bounded-Spectrum Diffusion for Graph Generation](https://arxiv.org/abs/2612.45481)**
   `生成模型` `生成设计` · *arXiv* · 2026-12-28 · [PDF](https://arxiv.org/pdf/2612.45481) · 多源×2
   <sub>命中：diffusion models、de novo</sub>
   > Synthesizing realistic graphs powers critical applications across de novo drug discovery, protein design, crystalline material synthesis, physical mesh construction, and relational network modeling, demanding global topological validity and rapid throughput.

5. **[SurgFlow: Discrete-Continuous Flow Matching for Plausible Surgical Scene Graphs](https://arxiv.org/abs/2612.45441)**
   `生成数学` · *arXiv* · 2026-12-28 · [PDF](https://arxiv.org/pdf/2612.45441)
   <sub>命中：optimal transport、flow matching</sub>
   > Surgical scene graphs pair categorical semantics with continuous spatial layout, yet the distribution over scenes has not been modeled, so no prior exists to sample, complete, or query. We introduce SurgFlow, a hybrid flow matching framework that natively generates semantics and geometry.

6. **[Universal coarse-grained models with equivariant tensor embeddings](https://arxiv.org/abs/2612.46201)**
   `MLIP` `生成设计` `生成模型` · *arXiv* · 2026-12-29 · [PDF](https://arxiv.org/pdf/2612.46201) · 多源×2
   <sub>命中：interatomic potential、equivariant、structure generation、diffusion model</sub>
   > {Graph neural networks that represent atoms as nodes can accurately describe soft matter systems, but their computational cost often imposes a trade-off between predictive accuracy and system size. Here we present EquiCG, an equivariant coarse-grained architecture for molecular systems.

## 按主题展开

### 分子晶体结构预测（CSP）与能量图景 · 回落 ↓0.4×

- **[Intermolecular Energy Landscapes of the α, β, and δ Polymorphs of HMX: From Lattice Energies to Atom···Atom Contacts](https://doi.org/10.1021/acs.jpclett.6c03885)**
  `CSP` · *The Journal of Physical Chemistry Letters* · 2026-12-30
  <sub>命中：lattice energy</sub>
  > The energetic nitramine HMX forms conformational polymorphs that interconvert before thermal decomposition. We compare the α, β, and δ polymorphs from lattice energies through molecular pairs to atom·…

- **[UWBG Records: A Multimodal Database and Knowledge Graph for Ultrawide-Bandgap Semiconductors](https://doi.org/10.26434/chemrxiv.15015138/v1)**
  `CSP` · *ChemRxiv* · 2026-12-29
  <sub>命中：polymorph</sub>
  > Ultrawide-bandgap (UWBG) semiconductors, including β-Ga2O3, AlN, diamond, hexagonal BN, and ternary oxides, are key materials for high-voltage power electronics and deep-ultraviolet optoelectronics.

### 机器学习势与通用势函数（MLIP / UMA） · 回落 ↓0.5×

- **[EMBRACE: Reformulating tensor coupling in equivariant interatomic potentials for efficient atomistic simulations](https://arxiv.org/abs/2612.46233)**
  `MLIP` · *arXiv* · 2026-12-29 · [PDF](https://arxiv.org/pdf/2612.46233) · 多源×2
  <sub>命中：equivariant、nequip</sub>
  > Machine learning interatomic potentials (MLIPs) have expanded system sizes and timescales accessible to accurate atomistic simulations, enabling microscopic descriptions of macroscopic molecular and m…

- **[GOAL: Enabling Geometry Optimization for Methods Lacking Analytical Gradients via Active Delta-Learning](https://arxiv.org/abs/2612.46287)**
  `MLIP` · *arXiv* · 2026-12-29 · [PDF](https://arxiv.org/pdf/2612.46287)
  <sub>命中：active learning、delta learning</sub>
  > Geometry optimization is a prerequisite for studying molecular properties, yet many quantum mechanical (QM) methods lack analytical energy gradients, and numerical gradients are expensive.

- **[Chemistry-adaptive energy ranking and low-energy basin recovery in heterogeneous doped clusters](https://doi.org/10.1063/5.0360727)**
  `MLIP` · *The Journal of Chemical Physics* · 2026-12-28
  <sub>命中：density functional theory、nequip</sub>
  > Elemental substitution enables doped clusters to access diverse electronic structures and bonding motifs, yet it simultaneously reshapes the low-energy regions of their potential-energy surfaces and m…

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（70 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（80 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium
- **04-15**（106 天后）[MRS Spring Meeting](https://www.mrs.org/spring-meeting) — 材料信息学、机器学习势相关 session

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 715 | ok |
| crossref | 45 | ok |
| openalex | 126 | ok |
| rss | 5 | ok |
| github | 1 | ok |

> 原始 892 → 去重 773 → 剔除标题噪声 24 → 低相关度 698 → 入库 51。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
