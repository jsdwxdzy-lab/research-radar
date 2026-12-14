# 科研雷达 · 2026-12-14（周一）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 22:56 · 抓取窗口 12-13 06:56 → 现在 · 候选 897 → 本轮入库 62 → 今日累计 **13**（本次 +3） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Lightweight Transformer Autoencoders Efficiently Compress 3D Molecular Structures（14.3）
- **本周条目最多**：分子晶体结构预测（CSP）与能量图景（25 篇）
- **升温主题**：手性分子与分子晶体
- **构成**：分子晶体结构预测（CSP）与能量图景 5 · 化学相关生成模型（分子、材料与反应） 4 · 机器学习势与通用势函数（MLIP / UMA） 3 · 生成模型相关数学 1

## 今日最值得看

1. **[Lightweight Transformer Autoencoders Efficiently Compress 3D Molecular Structures](https://arxiv.org/abs/2612.17576)**
   `生成模型` `生成设计` · *arXiv* · 2026-12-10 · [PDF](https://arxiv.org/pdf/2612.17576) · 多源×2
   <sub>命中：diffusion transformer、molecular generation、diffusion models、molecular design、diffusion model 等 8 个</sub>
   > Diffusion models have emerged as central pillars in structural biology and computational chemistry, underpinning state-of-the-art pipelines for \emph{de novo} 3D molecular design and structure-based generative modeling.

2. **[Tunable Photosensitive Responses of Organic Cocrystals via Polymorphism Engineering](https://doi.org/10.1021/acs.cgd.6c01776)**
   `CSP` · *Crystal Growth & Design* · 2026-12-14
   <sub>命中：polymorphism、polymorph、cocrystal</sub>
   > Organic cocrystals have broad application prospects for advanced optoelectronic applications. However, the regulation mechanism of crystal growth kinetics on their microstructures and resultant functional properties remains unclear.

3. **[MLIPAudit: Benchmarking Machine Learning Interatomic Potentials on Downstream Chemical and Biomolecular Tasks](https://doi.org/10.1002/aisy.70652)**
   `MLIP` · *Advanced Intelligent Systems* · 2026-12-13
   <sub>命中：mlip、mace</sub>
   > Machine‐learned interatomic potentials (MLIPs) promise quantum‐level accuracy for large molecular systems at a fraction of the cost of electronic structure methods. Despite emerging model hubs and categorization efforts, consistently discovering, comparing, and applying these models remains difficult, and the field lac…

4. **[Sparse Mixture of Experts for Accelerating Machine-Learned Interatomic Potentials](https://arxiv.org/abs/2612.18623)**
   `MLIP` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.18623)
   <sub>命中：omol25、mlip</sub>
   > Machine-learned interatomic potentials (MLIPs) enable atomistic simulations at a fraction of the cost of electronic structure calculations, but the growing computational demands of increasingly capable models limit the scale and duration of simulations.

5. **[Not How Much, but Where: A Jump-Process Theory of Probability Redistribution and Convergence in Generative Models](https://arxiv.org/abs/2612.18355)**
   `生成模型` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.18355)
   <sub>命中：generative models、flow matching</sub>
   > Diffusion, flow-matching, transition-matching and generator-matching models generate images, molecules and protein conformations by gradually transforming noise into data. Each family, however, describes this transformation in its own language (stochastic denoising, continuous transport or discrete transitions), so the…

6. **[Complex Structural Evolution and Compressibility of $β$-Cu$_2$V$_2$O$_7$ under Pressure](https://arxiv.org/abs/2612.18380)**
   `CSP` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.18380)
   <sub>命中：polymorphism、polymorph</sub>
   > The structural response of $β$-Cu$_2$V$_2$O$_7$ to compression was investigated by synchrotron single-crystal X-ray diffraction up to 12.6 GPa using helium as a highly hydrostatic pressure-transmitting medium and complemented by density-functional theory calculations.

## 按主题展开

### 分子晶体结构预测（CSP）与能量图景 · 持平

- **[Unraveling the Structural Origins of Anisotropic Diffusion in Zeolites via Interpretable Machine Learning](https://doi.org/10.1021/jacs.6c18197)**
  `CSP` · *Journal of the American Chemical Society* · 2026-12-14
  <sub>命中：crystal structure、energy landscape</sub>
  > Understanding how molecular transport differs along crystallographic directions in zeolites is essential for designing catalysts, yet the structural origins of diffusion anisotropy remain obscure.

- **[Lattice Energy Reservoirs in Halide Perovskites: A Nonequilibrium Paradigm for Emerging Functionalities](https://arxiv.org/abs/2612.17941)**
  `CSP` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.17941)
  <sub>命中：lattice energy</sub>
  > Metal halide perovskites exhibit an extraordinary range of nonequilibrium phenomena that distinguish them from conventional semiconductors, including slowed hot-carrier cooling, efficient anti-Stokes…

- **[Robust kagome superlattice self-assembly via geometric selection](https://arxiv.org/abs/2612.18520)**
  `CSP` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.18520)
  <sub>命中：molecular crystals</sub>
  > The kagome superlattice is an important open architecture in condensed-matter physics and materials science, supporting unusual electronic, optical and mechanical properties across diverse systems.

### 化学相关生成模型（分子、材料与反应） · 持平

- **[FragBART: fragment-masked denoising for molecular generation with SAFE](https://arxiv.org/abs/2612.17958)**
  `生成模型` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.17958)
  <sub>命中：molecular generation</sub>
  > Chemical language models for molecular generation have largely relied on atom-level string representations, while fragment-aware models remain comparatively limited.

- **[ProtWorld: An Action-Conditioned World Model of Protein Molecular Dynamics](https://arxiv.org/abs/2612.18259)**
  `生成模型` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.18259)
  <sub>命中：flow matching</sub>
  > Protein function often relies on transitions between long-lived conformations, known as metastable states, which are costly to capture with molecular dynamics (MD) simulations that advance in femtosec…

### 生成模型相关数学 · 持平

- **[Kernel Dispersing Diffusion Sampling](https://arxiv.org/abs/2612.18414)**
  `生成数学` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.18414)
  <sub>命中：probability flow、wasserstein</sub>
  > Deep generative models have achieved significant success in sample generation. In particular, diffusion models learn the Stein score of the perturbed data distribution at each noise level through deno…

### 机器学习势与通用势函数（MLIP / UMA） · 持平

- **[Analytic Nuclear Gradients for Machine-Learned Orbital-Free DFT](https://doi.org/10.1021/acs.jctc.6c01673)**
  `MLIP` · *Journal of Chemical Theory and Computation* · 2026-12-14
  <sub>命中：density functional theory、fine-tuning</sub>
  > Accurate and internally consistent nuclear gradients are essential for extending machine-learned orbital-free density functional theory (ML-OFDFT) to molecular structure prediction.

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（86 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（96 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 728 | ok |
| crossref | 73 | ok |
| openalex | 125 | ok |
| rss | 107 | ok |
| github | 0 | ok |

> 原始 1033 → 去重 897 → 剔除标题噪声 30 → 低相关度 805 → 入库 62。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
