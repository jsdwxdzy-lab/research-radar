# 科研雷达 · 2026-12-29（周二）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 17:27 · 抓取窗口 12-28 01:27 → 现在 · 候选 807 → 本轮入库 58 → 今日累计 **24**（本次 +8） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：A Composition-Transferable Machine-Learning Interatomic Potential for Potassium Silicate G…（10.6）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（22 篇）
- **构成**：化学相关生成模型（分子、材料与反应） 9 · 机器学习势与通用势函数（MLIP / UMA） 6 · 分子晶体结构预测（CSP）与能量图景 4 · 生成模型相关数学 3 · 晶体生成模型与逆向设计 1 · AI for Science 方法与自动化 1

## 今日最值得看

1. **[A Composition-Transferable Machine-Learning Interatomic Potential for Potassium Silicate Glasses: Structure, Thermomechanical Properties, and Cooling-Rate Effects](https://doi.org/10.1021/acs.jpcb.6c06826)**
   `MLIP` · *The Journal of Physical Chemistry B* · 2026-12-28
   <sub>命中：machine learning interatomic potential、interatomic potential、mlip</sub>
   > Potassium silicate glasses are prototypical alkali-modified silicate glasses and technologically important materials used in glazes, sintering aids, and coatings. However, constructing an atomistic model that consistently describes composition-dependent structure and thermomechanical properties remains challenging.

2. **[Hypergraph-guided Complex Structure Enhancement for Accurate 3D Molecule Generation](https://arxiv.org/abs/2612.42142)**
   `生成模型` · *arXiv* · 2026-12-25 · [PDF](https://arxiv.org/pdf/2612.42142) · 多源×2
   <sub>命中：molecular generation、molecule generation、generative models、de novo</sub>
   > Recent advances in generative models have enabled the de novo generation of 3D molecules, offering new opportunities for drug discovery. Despite substantial progress with flow- and diffusion-based methods, accurately generating chemically valid molecules with complex structural patterns remains challenging.

3. **[Crystal Topology as a Prior for Generative Materials Design](https://arxiv.org/abs/2612.43229)**
   `生成模型` `生成设计` · *arXiv* · 2026-12-27 · [PDF](https://arxiv.org/pdf/2612.43229)
   <sub>命中：generative models、diffusion model、inverse design、MatterGen</sub>
   > The network of contacts between atoms shapes a crystal's stability and properties. Known crystals record such networks, yet most generative models have to infer them while placing atoms. Here we turn these coordination networks into an explicit prior.

4. **[Energy-conditioned generation of Pt surface structures with a crystal diffusion model](https://arxiv.org/abs/2612.43823)**
   `生成模型` `生成设计` · *arXiv* · 2026-12-27 · [PDF](https://arxiv.org/pdf/2612.43823)
   <sub>命中：generative model、diffusion model、MatterGen</sub>
   > Metal-surface configurations, including metastable ones, govern surface properties, but forward search of defective surfaces is costly. We applied MatterGen, a generative model built for perfect bulk crystals, to vacancies and adatoms on Pt surfaces with two small changes.

5. **[FieldForge-2: Conditional Crystal Flows Are Multi-Task Materials Designers](https://arxiv.org/abs/2612.42133)**
   `生成模型` `CSP` `生成设计` · *arXiv* · 2026-12-25 · [PDF](https://arxiv.org/pdf/2612.42133) · 多源×2
   <sub>命中：generative models、rectified flow、inverse design、de novo、crystal structure prediction (csp) 等 7 个</sub>
   > Deep generative models show growing promise in inorganic crystal design, yet remain divided into separate specialists for isolated tasks. We present FieldForge-2, a conditional rectified-flow generator that consolidates multi-property inverse design, crystal structure prediction (CSP), and de novo generation (DNG) in o…

6. **[Magnetic Interatomic Potentials with Equivariant Cartesian Tensor Networks](https://arxiv.org/abs/2612.42249)**
   `MLIP` · *arXiv* · 2026-12-25 · [PDF](https://arxiv.org/pdf/2612.42249) · 多源×2
   <sub>命中：machine learning interatomic potential、interatomic potential、equivariant</sub>
   > The properties of magnetic materials are intimately linked to the interplay between atomic structure and magnetic order. Capturing this interplay in atomistic simulations remains challenging owing to the complexity of magnetic interactions and their dependence on the local atomic environment.

## 按主题展开

### 分子晶体结构预测（CSP）与能量图景 · 回落 ↓0.5×

- **[Machine learning for materials discovery: assessing evidence in crystal-structure prediction, phase stability and experimental validation](https://doi.org/10.1016/j.ssc.2026.116745)**
  `CSP` · *Solid State Communications* · 2026-12-28
  <sub>命中：crystal structure prediction、crystal structure</sub>

- **[ShiftMind: Dual-System Reinforcement Learning for NMR Structure Elucidation](https://arxiv.org/abs/2612.44685)**
  `CSP` · *arXiv* · 2026-12-28 · [PDF](https://arxiv.org/pdf/2612.44685)
  <sub>命中：crystal structure prediction、crystal structure</sub>
  > A decade of research on molecular, protein and crystal structure prediction has yielded specialist models and, more recently, LLM agents, but how best to combine them in a unified training framework r…

- **[Hybrid Functionals for Covalent and Molecular Crystals at the All-Electron Basis-Set and Thermodynamic Limits](https://arxiv.org/abs/2612.43953)**
  `CSP` · *arXiv* · 2026-12-27 · [PDF](https://arxiv.org/pdf/2612.43953)
  <sub>命中：molecular crystals</sub>
  > Hybrid density functionals are widely used for solids, but their intrinsic accuracy is difficult to establish: exact exchange converges slowly to the thermodynamic limit (TDL), and most periodic calcu…

- **[Expanding the Compositional and Structural Diversity of Pnictogen- and Chalcogen-Based Honeycomb-Layered and Other Multinary Oxides through Solid-State Metathesis](https://doi.org/10.26434/chemrxiv.15014951/v1)**
  `CSP` · *ChemRxiv* · 2026-12-28
  <sub>命中：polymorph</sub>
  > The compositional and structural diversity of pnictogen- and chalcogen-containing oxides remains challenging to access through conventional high-temperature solid-state synthesis.

### 晶体生成模型与逆向设计 · 持平

- **[Why Do Diffusion Language Models Reuse Occupied Positions? Controlled Interventions on Crystal Generation](https://arxiv.org/abs/2612.44461)**
  `生成设计` · *arXiv* · 2026-12-28 · [PDF](https://arxiv.org/pdf/2612.44461)
  <sub>命中：crystal generation</sub>
  > Some outputs must never repeat a value: two atoms cannot share a position, and two meetings cannot share a room and time.

### 化学相关生成模型（分子、材料与反应） · 回落 ↓0.5×

- **[Flow-Driven Multi-Property Optimization with Preference-Conditioned Hypernetworks for Novel Crystal Material Discovery](https://arxiv.org/abs/2612.41922)**
  `生成模型` `生成设计` · *arXiv* · 2026-12-25 · [PDF](https://arxiv.org/pdf/2612.41922) · 多源×2
  <sub>命中：generative models、generative model</sub>
  > Crystalline materials underpin technological advances in numerous fields, yet discovering candidates that simultaneously satisfy multiple desired properties remains challenging.

- **[TangentMol: Local Tangent Consistency for Few-Step 3D Molecular Generation](https://arxiv.org/abs/2612.43015)**
  `生成模型` · *arXiv* · 2026-12-26 · [PDF](https://arxiv.org/pdf/2612.43015)
  <sub>命中：molecular generation</sub>
  > Diffusion and flow-based models generate 3D molecules by gradually denoising random initial structures over many steps, jointly refining atomic coordinates and chemical structure (atom types, bonds, a…

- **[Picking Ionic Liquid for Low‐Energy CO 2 Capture Process](https://doi.org/10.1002/advs.78819)**
  `生成模型` · *Advanced Science* · 2026-12-28
  <sub>命中：molecular generation</sub>
  > The urgent need for sustainable CO2 capture technologies has driven extensive exploration of ionic liquids (ILs) as green solvents, owing to their tunable properties and numerous inherent advantages.

- **[Probabilistic inference of air-carbon ablation model parameters using conditional flow matching](https://arxiv.org/abs/2612.42399)**
  `生成模型` · *arXiv* · 2026-12-25 · [PDF](https://arxiv.org/pdf/2612.42399)
  <sub>命中：flow matching</sub>
  > Air carbon ablation models are central to predicting the thermochemical response of carbon based thermal protection systems during atmospheric entry.

- **[OncoLiquidDB: A Curated Structural and Pharmacological Database of Ligands Targeting Hematologic Malignancies](https://doi.org/10.2174/0113894501515403261213072342)**
  `生成模型` · *Current Drug Targets* · 2026-12-24
  <sub>命中：conformer generation</sub>
  > INTRODUCTION: Hematologic malignancies are treated with diverse modalities, including conventional cytotoxic and targeted small molecules, monoclonal antibodies, antibody-drug conjugates, bispecific a…

### 生成模型相关数学 · 持平

- **[Off-Support Geometry of Few-Step Diffusion and Flow Matching](https://arxiv.org/abs/2612.43481)**
  `生成数学` · *arXiv* · 2026-12-27 · [PDF](https://arxiv.org/pdf/2612.43481)
  <sub>命中：flow matching、score-based</sub>
  > Score-based diffusion and Gaussian flow matching achieve strong fidelity, yet few-step generation produces off-support geometric artifacts.

- **[Anchor-TDF: Coupling Temporal-Difference Flows through Discrete Occupancy](https://arxiv.org/abs/2612.45045)**
  `生成数学` · *arXiv* · 2026-12-28 · [PDF](https://arxiv.org/pdf/2612.45045)
  <sub>命中：optimal transport、flow matching</sub>
  > Geometric horizon models (GHMs) predict a policy's discounted state occupancy directly, avoiding the compounding errors of model-based rollouts.

- **[Conditional Flow Matching: Statistical Guarantees and Stability of Generation](https://arxiv.org/abs/2612.42058)**
  `生成数学` · *arXiv* · 2026-12-25 · [PDF](https://arxiv.org/pdf/2612.42058)
  <sub>命中：flow matching、wasserstein</sub>
  > When does accurate velocity regression imply accurate conditional generation? We analyze additive interpolation from a Gaussian reference using independent covariate--response pairs.

### 机器学习势与通用势函数（MLIP / UMA） · 持平

- **[Constant-Potential Machine Learning Force Field with Explicit Charging Response](https://arxiv.org/abs/2612.42846)**
  `MLIP` · *arXiv* · 2026-12-26 · [PDF](https://arxiv.org/pdf/2612.42846)
  <sub>命中：density functional theory、equivariant、mace</sub>
  > At electrochemical interfaces, the electrode potential controls charge accumulation and solvent structure. A force field can predict energies and forces accurately at individual charge states yet miss…

- **[Charge-Based Collective Variables for Enhanced Sampling of Reactive Processes](https://arxiv.org/abs/2612.44689)**
  `MLIP` · *arXiv* · 2026-12-28 · [PDF](https://arxiv.org/pdf/2612.44689)
  <sub>命中：interatomic potential、mace</sub>
  > The success of enhanced sampling depends critically on the choice of collective variables, which, for chemical and catalytic reactions, are commonly built on geometric descriptors that track bond brea…

- **[Universal machine learning electron density with a field-conditioned equivariant reciprocal-space neural operator](https://arxiv.org/abs/2612.44902)**
  `MLIP` · *arXiv* · 2026-12-28 · [PDF](https://arxiv.org/pdf/2612.44902)
  <sub>命中：density functional theory、equivariant、fine-tuning</sub>
  > A universal machine learning model of the electron density, the central quantity of density functional theory, requires an accurate, fast and transferable architecture.

- **[Learning compact equivariant Hamiltonians for large-scale electronic structure across the magnetic symmetry hierarchy](https://arxiv.org/abs/2612.41862)**
  `MLIP` · *arXiv* · 2026-12-25 · [PDF](https://arxiv.org/pdf/2612.41862)
  <sub>命中：density functional theory、equivariant</sub>
  > Large-scale magnetic electronic-structure calculations require accurate, efficient first-principles Hamiltonian representations.

### AI for Science 方法与自动化 · 持平

- **[PolySync: LLM-Agent-Driven Polypropylene Scheduling System](https://arxiv.org/abs/2612.44382)**
  `AI4S` · *arXiv* · 2026-12-28 · [PDF](https://arxiv.org/pdf/2612.44382)
  <sub>命中：large language model、agent、llm</sub>
  > Scheduling in polypropylene production is commonly formulated as a mixed-integer linear programming (MILP) problem and solved with mature solvers.

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（71 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（81 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium
- **04-15**（107 天后）[MRS Spring Meeting](https://www.mrs.org/spring-meeting) — 材料信息学、机器学习势相关 session

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 732 | ok |
| crossref | 60 | ok |
| openalex | 118 | ok |
| rss | 4 | ok |
| github | 0 | ok |

> 原始 914 → 去重 807 → 剔除标题噪声 20 → 低相关度 729 → 入库 58。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
