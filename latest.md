# 科研雷达 · 2027-01-01（周五）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 17:41 · 抓取窗口 12-31 01:41 → 现在 · 候选 781 → 本轮入库 64 → 今日累计 **18**（本次 +2） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Stress-Testing Machine-Learned Interatomic Potentials for Temperature-Dependent Crystal St…（13.1）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（24 篇）
- **构成**：分子晶体结构预测（CSP）与能量图景 6 · 化学相关生成模型（分子、材料与反应） 4 · 生成模型相关数学 4 · 机器学习势与通用势函数（MLIP / UMA） 3 · 晶体生成模型与逆向设计 1

## 今日最值得看

1. **[Stress-Testing Machine-Learned Interatomic Potentials for Temperature-Dependent Crystal Structure Prediction](https://doi.org/10.26434/chemrxiv.15015295/v1)**
   `CSP` · *ChemRxiv* · 2026-12-30
   <sub>命中：crystal structure prediction (csp)、crystal structure prediction、dispersion-corrected、molecular crystals、crystal structure</sub>
   > Universal machine-learned interatomic potentials (MLIPs) promise first-principles accuracy for molecular crystals at greatly reduced cost, but are limited by the level of theory and structures used in training.

2. **[A Solid-Solution Strategy for Stabilizing a Metastable Polymorph Lattice with Simultaneous Permeability Tuning and Trace Detection](https://doi.org/10.1021/acs.cgd.6c01594)**
   `CSP` · *Crystal Growth & Design* · 2026-12-31
   <sub>命中：lattice energy、space group、polymorph、cocrystal</sub>
   > Here, we show that nicotinamide (NIA) incorporation stabilizes the lattice of metastable favipiravir (FPV) Form II, tunes membrane transport, and enables monitoring of phase conversion. In neat FPV, Form II (FPV-II) is metastable relative to Form I (FPV-I).

3. **[Reliability of universal machine-learning interatomic potentials for lattice thermal conductivity calculations](https://arxiv.org/abs/2612.49902)**
   `MLIP` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.49902) · 多源×2
   <sub>命中：nequip、mlip、mace</sub>
   > We develop auto-kappa-MLIP, an automated workflow that integrates universal machine-learning interatomic potentials (uMLIPs) into anharmonic lattice dynamics calculations, enabling efficient and systematic lattice thermal conductivity ($κ_L$) calculations for diverse crystalline materials.

4. **[GeoTempo: Causal Equivariant Autoregressive Flows for Geometric Dynamics](https://arxiv.org/abs/2612.50112)**
   `生成模型` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.50112)
   <sub>命中：generative models、autoregressive、flow matching</sub>
   > Ab initio molecular dynamics (AIMD) reveals atomic-scale motion at a computational cost that limits accessible timescales. Generative models offer a way to learn dynamics directly from trajectories, but accurately reproducing the coordinated motion of interacting atoms over successive generation steps remains challengi…

5. **[No Training Required: Multiple Time Stepping with Field-blind Universal MLIPs for ab initio Molecular Dynamics of Electrified Interfaces](https://arxiv.org/abs/2612.50715)**
   `MLIP` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.50715)
   <sub>命中：machine-learned interatomic potential、interatomic potential、fine-tuning</sub>
   > Ab initio molecular dynamics (AIMD) simulations at constant electrode potential describe electrified solid-liquid interfaces from first principles; however, their computational demand limits trajectory lengths to tens of picoseconds.

6. **[The Materials Scientist Agent: Reinforcement Learning for Crystal Discovery](https://arxiv.org/abs/2612.50434)**
   `生成设计` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.50434)
   <sub>命中：crystal generation、wyckoff</sub>
   > Discovering new inorganic crystals can be seen as a search problem, where the evaluation reveals if a candidate is stable, but not how to improve it. For this purpose, we develop an LLM-based agent and train a 4B model to do targeted materials search.

## 按主题展开

### 分子晶体结构预测（CSP）与能量图景 · 持平

- **[Solid-State Characterization of a Novel Isoniazid-Citric Acid-Niacinamide-Water Quaternary Cocrystal](https://doi.org/10.1021/acs.cgd.6c01329)**
  `CSP` · *Crystal Growth & Design* · 2026-12-31
  <sub>命中：cocrystal</sub>
  > A novel quaternary cocrystal composed of isoniazid (INH), citric acid (CIT), niacinamide (NIA) and water (H2O) in a 1:1:1:1 stoichiometric ratio was successfully synthesized via slow solvent evaporati…

- **[MOF-Derived Ferrimagnetic Maghemite (γ-Fe2O3): Surface Lanthanum Suppressing Metastable Phase Transition](https://doi.org/10.1021/acs.cgd.6c01066)**
  `CSP` · *Crystal Growth & Design* · 2026-12-31
  <sub>命中：polymorph</sub>
  > Maghemite (γ-Fe2O3) is a metastable polymorph of iron oxide with ferrimagnetism in nature and readily transforms into thermodynamically stable hematite at elevated temperatures.

- **[Unraveling the Molecular Origins of Compact Crystal Packing in Energetic Isomers](https://doi.org/10.1021/acs.cgd.6c01560)**
  `CSP` · *Crystal Growth & Design* · 2026-12-31
  <sub>命中：crystal packing</sub>
  > Energetic isomers can exhibit substantial differences in crystal density (dc) despite having identical molecular compositions, providing a suitable model to elucidate structure-density relationships a…

- **[A review on combining machine learning for characterization and analysis of microstructure and spectral data of materials](https://doi.org/10.62184/in.jin010420266)**
  `CSP` · *Integrated Nano* · 2026-12-31
  <sub>命中：crystal structure、space group</sub>
  > Integrating machine learning (ML) with advanced analytical methods like Raman spectroscopy and X-ray diffraction (XRD) has greatly improved material characterization.

### 化学相关生成模型（分子、材料与反应） · 持平

- **[Direct generation of stable catalyst surfaces from target reaction energetics](https://arxiv.org/abs/2612.50338)**
  `生成模型` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.50338)
  <sub>命中：generative models、diffusion model</sub>
  > Computational catalyst discovery still relies on screening predefined structures. Generative models could accelerate this search by designing catalyst surfaces from target reaction energetics.

- **[A generative algorithm for atomically heterogeneous materials](https://arxiv.org/abs/2612.51200)**
  `生成模型` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.51200)
  <sub>命中：generative model、diffusion models</sub>
  > Technologies ranging from quantum information processing to thermal insulation rely on functional materials that are heterogeneous at the atomic or nanometric scale.

- **[Cryomni: Cryo-EM Foundation Model Using Self-Supervised Learning](https://arxiv.org/abs/2612.49778)**
  `生成模型` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.49778)
  <sub>命中：foundation model、de novo</sub>
  > Cryo-electron microscopy (cryo-EM) density maps provide a common source of three-dimensional structural information for structure detection and automated model building, but most deep learning methods…

### 生成模型相关数学 · 持平

- **[Wasserstein guarantees for DDIM with randomized score estimators](https://arxiv.org/abs/2612.49447)**
  `生成数学` · *arXiv* · 2026-12-30 · [PDF](https://arxiv.org/pdf/2612.49447)
  <sub>命中：probability flow、wasserstein</sub>
  > We study two discretizations of the Ornstein--Uhlenbeck probability flow ODE with randomized score estimators. We bound the Wasserstein distance of order two between the target and the output law of e…

- **[Toward knowledge-informed dynamics inference: Incorporating lineage knowledge into single-cell dynamics modeling via coupled optimal transport](https://arxiv.org/abs/2612.49772)**
  `生成数学` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.49772)
  <sub>命中：optimal transport、flow matching</sub>
  > Dynamic optimal transport (OT) provides a principled framework for reconstructing continuous time cellular dynamics from snapshots observed at discrete time points.

- **[Linear graph optimal transport: theoretical guarantees and applications to graph comparison](https://arxiv.org/abs/2612.50630)**
  `生成数学` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.50630)
  <sub>命中：optimal transport、wasserstein</sub>
  > Graph optimal transport (GOT) and its filtered extension fGOT compare graphs through the Bures--Wasserstein distance between Gaussian distributions associated with the graphs, thereby capturing global…

- **[Tight out-of-distribution assessment and certification of learning-based methods](https://arxiv.org/abs/2612.50624)**
  `生成数学` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.50624)
  <sub>命中：optimal transport、wasserstein</sub>
  > Assessing and certifying the performance of a learned model under distribution shifts is essential for its deployment.

### 机器学习势与通用势函数（MLIP / UMA） · 持平

- **[Intrinsic irreducible Cartesian tensor carriers for efficient equivariant machine-learning interatomic potentials](https://arxiv.org/abs/2612.50794)**
  `MLIP` · *arXiv* · 2026-12-31 · [PDF](https://arxiv.org/pdf/2612.50794)
  <sub>命中：equivariant、fine-tuning、mace</sub>
  > Equivariant machine-learning interatomic potentials (MLIPs) are usually more accurate and transferable but slower than invariant MLIPs.

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（68 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（78 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium
- **04-15**（104 天后）[MRS Spring Meeting](https://www.mrs.org/spring-meeting) — 材料信息学、机器学习势相关 session

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 723 | ok |
| crossref | 46 | ok |
| openalex | 127 | ok |
| rss | 5 | ok |
| github | 1 | ok |

> 原始 902 → 去重 781 → 剔除标题噪声 28 → 低相关度 689 → 入库 64。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
