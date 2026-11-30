# 科研雷达 · 2026-11-30（周一）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 19:30 · 抓取窗口 11-29 03:30 → 现在 · 候选 839 → 本轮入库 62 → 今日累计 **14**（本次 +2） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：GEM-x: Exploration-driven Materials Discovery using Gaussian Mixtures and Ensemble Learnin…（6.7）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（30 篇）
- **构成**：机器学习势与通用势函数（MLIP / UMA） 6 · 化学相关生成模型（分子、材料与反应） 4 · 分子晶体结构预测（CSP）与能量图景 2 · 晶体生成模型与逆向设计 1 · 生成模型相关数学 1

## 今日最值得看

1. **[GEM-x: Exploration-driven Materials Discovery using Gaussian Mixtures and Ensemble Learning](https://arxiv.org/abs/2611.35567)**
   `生成模型` · *arXiv* · 2026-11-26 · [PDF](https://arxiv.org/pdf/2611.35567)
   <sub>命中：diffusion transformer、generative models、flow matching</sub>
   > Generative modeling offers a promising route to discovering crystalline materials beyond known databases, yet existing models often sample densely populated regions of composition-structure space, limiting novelty of the generated candidates.

2. **[Transfer Learning of Equivariant Interatomic Potentials across Numerical Fidelity Levels in Periodic DFT](https://doi.org/10.1021/acs.jctc.6c01566)**
   `MLIP` · *Journal of Chemical Theory and Computation* · 2026-11-30
   <sub>命中：equivariant、fine-tuning、allegro</sub>
   > Numerical convergence is an underexplored source of fidelity variation in machine-learning interatomic potentials for periodic systems, for which reference calculations with high plane-wave cutoffs and dense Brillouin-zone sampling remain computationally expensive.

3. **[Hit Expansion via Localized Exploration of Synthesizable Chemical Space](https://arxiv.org/abs/2611.35133)**
   `生成模型` · *arXiv* · 2026-11-25 · [PDF](https://arxiv.org/pdf/2611.35133)
   <sub>命中：generative models、molecular design、de novo</sub>
   > Generative models for drug discovery which directly produce synthesis routes have gained significant popularity due to their ability to constrain the search space to synthetically accessible molecules.

4. **[Bayesian reconstruction of quantum free energies from path-integral molecular dynamics](https://arxiv.org/abs/2611.36489)**
   `MLIP` · *arXiv* · 2026-11-26 · [PDF](https://arxiv.org/pdf/2611.36489)
   <sub>命中：machine-learned interatomic potential、interatomic potential、active learning</sub>
   > Predicting the relative stability of molecular crystals requires free energies that account for nuclear quantum motion and anharmonicity. We present a Gaussian-process method that combines path-integral molecular dynamics, phonon calculations, and physical constraints to reconstruct Gibbs free-energy differences.

5. **[GeoSaddle: Geometry-Guided Saddle Networks for Periodic Ion Migration](https://arxiv.org/abs/2611.37630)**
   `MLIP` · *arXiv* · 2026-11-27 · 👤Shyue Ping Ong · [PDF](https://arxiv.org/pdf/2611.37630)
   <sub>命中：density functional theory、potential energy surface</sub>
   > Ion migration mechanisms govern ionic conductivity in solid electrolytes and battery electrodes, yet nudged elastic band (NEB) calculations require prescribed endpoints and an initial path, precluding the discovery of multi-step and concerted mechanisms with unknown intermediates.

6. **[Generating Graphs for a Reason: Explanation-Conditioned Adapters for Discrete Flow Matching](https://arxiv.org/abs/2611.37801)**
   `生成模型` · *arXiv* · 2026-11-27 · [PDF](https://arxiv.org/pdf/2611.37801)
   <sub>命中：generative models、flow matching</sub>
   > Generative models based on discrete flow matching can now efficiently produce molecular graphs for a specified target property. The properties of a graph often result from particular structural motifs within it.

## 按主题展开

### 分子晶体结构预测（CSP）与能量图景 · 持平

- **[A Continuum of O–O Redox States in Pressure-Stabilized Sodium Polyoxides](https://doi.org/10.1021/jacs.6c19469)**
  `CSP` · *Journal of the American Chemical Society* · 2026-11-30
  <sub>命中：polymorph</sub>
  > Reduction of molecular oxygen from O2 to superoxide O2– and peroxide O22– progressively populates antibonding π* orbitals, linking the reduction state of an O2 unit to its bond strength, spin state, a…

- **[A Solid-Solid Phase Transition Reverses Carrier Selectivity in the Molecular Crystal Electrolyte (Adpn)$_2$LiI](https://arxiv.org/abs/2611.35418)**
  `CSP` · *arXiv* · 2026-11-26 · [PDF](https://arxiv.org/pdf/2611.35418)
  <sub>命中：molecular crystal</sub>
  > Understanding and controlling temperature-dependent phase transitions in molecular solid electrolytes is essential for achieving high lithium-ion conductivity.

### 晶体生成模型与逆向设计 · 持平

- **[AI‐Based Generative Search for New Altermagnetic Candidates With Large Spin Splitting](https://doi.org/10.1002/adma.75804)**
  `生成设计` · *Advanced Materials* · 2026-11-27
  <sub>命中：crystal generation、generative models</sub>
  > Altermagnets combine zero net magnetization with momentum-dependent spin splitting, yet materials exhibiting sizable spin splitting remain scarce.

### 化学相关生成模型（分子、材料与反应） · 持平

- **[DAMi: RL Fine-Tuning of the MiAD Crystal Diffusion Model](https://arxiv.org/abs/2611.36383)**
  `生成模型` `生成设计` · *arXiv* · 2026-11-26 · [PDF](https://arxiv.org/pdf/2611.36383)
  <sub>命中：diffusion model</sub>
  > Crystal discovery requires a generator to produce stable structures while continuing to sample distinct candidates.

### 生成模型相关数学 · 回落 ↓0.5×

- **[Do Feature Attributions Need Generative Flows? A Theoretical and Empirical Reality Check](https://arxiv.org/abs/2611.36030)**
  `生成数学` · *arXiv* · 2026-11-26 · [PDF](https://arxiv.org/pdf/2611.36030)
  <sub>命中：optimal transport、flow matching</sub>
  > Integrated Gradients (IG) rests on a principled axiomatic foundation, yet its standard black-baseline straight-line formulation suffers from baseline blindness and out-of-distribution artifacts.

### 机器学习势与通用势函数（MLIP / UMA） · 持平

- **[Na/Vacancy Ordering and Its Interplay with Phase Stability, Redox Chemistry, and Local Structure in Na$_x$V$_2$(PO$_4$)$_3$](https://arxiv.org/abs/2611.37776)**
  `MLIP` · *arXiv* · 2026-11-27 · [PDF](https://arxiv.org/pdf/2611.37776)
  <sub>命中：machine-learned interatomic potential、interatomic potential</sub>
  > Na$_x$V$_2$(PO$_4$)$_3$ (N$_x$VP) is a promising NaSICON electrode material for sodium-ion batteries. Its cycling behavior is commonly described by two vanadium redox couples, yet the occurrence of in…

- **[Scaling charge-aware machine learning molecular dynamics through memory-bounded GPU streaming](https://arxiv.org/abs/2611.37665)**
  `MLIP` · *arXiv* · 2026-11-27 · [PDF](https://arxiv.org/pdf/2611.37665)
  <sub>命中：equivariant、mace</sub>
  > Charge-aware machine learning interatomic potentials (MLIPs) capture long-range electrostatics and electrical response, but retaining neural activations across the global electrostatic solve creates a…

- **[NEP-EM26: A Neuroevolution Potential for Accurate and Efficient Detonation Velocity Prediction in CHNO Energetic Materials](https://arxiv.org/abs/2611.36837)**
  `MLIP` · *arXiv* · 2026-11-27 · [PDF](https://arxiv.org/pdf/2611.36837)
  <sub>命中：density functional theory、interatomic potential</sub>
  > Accurate and efficient prediction of detonation velocities across diverse energetic materials requires an interatomic potential capable of describing thermodynamic states ranging from unreacted materi…

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 关注课题组的新作

- [GeoSaddle: Geometry-Guided Saddle Networks for Periodic Ion Migration](https://arxiv.org/abs/2611.37630) — *arXiv* · 2026-11-27（Shyue Ping Ong）

## 会议与活动（未来 120 天，日期以官网为准）

- **12-01**（1 天后）[MRS Fall Meeting](https://www.mrs.org/fall-meeting) — 材料计算与 AI 相关 session
- **12-08**（8 天后）[NeurIPS + ML4PS / AI4Science workshops](https://neurips.cc/) — 机器学习与物理科学交叉方法的最新动向
- **03-10**（100 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（110 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 717 | ok |
| crossref | 42 | ok |
| openalex | 123 | ok |
| rss | 93 | ok |
| github | 1 | ok |

> 原始 976 → 去重 839 → 剔除标题噪声 33 → 低相关度 744 → 入库 62。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
