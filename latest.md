# 科研雷达 · 2026-12-10（周四）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 11:08 · 抓取窗口 12-08 19:08 → 现在 · 候选 989 → 本轮入库 63 → 今日累计 **6**（本次 +2） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Bayesian Active Crystal Hopping: Machine-Learned Potentials and Surrogate-Guided Sampling…（15.9）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（21 篇）
- **升温主题**：AI for Science 方法与自动化
- **构成**：分子晶体结构预测（CSP）与能量图景 3 · 化学相关生成模型（分子、材料与反应） 1 · 生成模型相关数学 1 · 机器学习势与通用势函数（MLIP / UMA） 1

## 今日最值得看

1. **[Bayesian Active Crystal Hopping: Machine-Learned Potentials and Surrogate-Guided Sampling for Crystal Structure Prediction of π -Extended Organic Molecules](https://doi.org/10.1021/acs.jctc.6c01715)**
   `CSP` · *Journal of Chemical Theory and Computation* · 2026-12-09
   <sub>命中：crystal structure prediction (csp)、crystal structure prediction、molecular crystals、crystal structure、lattice energy</sub>
   > Crystal structure prediction (CSP) of molecular organic solids is a demanding global-optimization problem: the lattice energy is the sum of many weak noncovalent interactions, and their balance leaves numerous candidate packings nearly isoenergetic.

2. **[Molecular Crystal Structure Functions for Dark Matter Detectors](https://arxiv.org/abs/2612.13829)**
   `CSP` · *arXiv* · 2026-12-08 · [PDF](https://arxiv.org/pdf/2612.13829)
   <sub>命中：molecular crystals、molecular crystal、crystal structure</sub>
   > Organic molecular crystals are leading candidates for directional dark matter detection, owing to their intrinsic anisotropy and low excitation thresholds. However, the response of a molecular crystal is not simply that of its constituent molecules, as it depends on how they are arranged and interact.

3. **[Evaluating Local-Field Models for the Electric Dipole Transitions of a Eu(III) Molecular Crystal via Thermal Expansion](https://doi.org/10.1021/acs.jpcc.6c05935)**
   `CSP` · *The Journal of Physical Chemistry C* · 2026-12-09
   <sub>命中：molecular crystals、molecular crystal</sub>
   > Identifying the appropriate local-field model governing spontaneous emission in molecular crystals has remained challenging due to the difficulty of modulating the refractive index, n, without altering the chemical environment.

4. **[Finite-Temperature Potential Energy Surfaces for Universal Machine Learning Interatomic Potentials](https://arxiv.org/abs/2612.14588)**
   `生成模型` · *arXiv* · 2026-12-09 · [PDF](https://arxiv.org/pdf/2612.14588)
   <sub>命中：generative model、MatterGen</sub>
   > Universal machine learning interatomic potentials (uMLIPs) are trained on large databases of density functional theory (DFT) calculations, which are dominated by relaxed structures. uMLIPs trained on such data underestimate the forces on atoms away from equilibrium, an effect known as potential softening.

5. **[Conditional optimal transport with mean-variance constraints](https://arxiv.org/abs/2612.13787)**
   `生成数学` · *arXiv* · 2026-12-08 · [PDF](https://arxiv.org/pdf/2612.13787)
   <sub>命中：optimal transport、wasserstein</sub>
   > We develop a constrained conditional Wasserstein gradient flow framework for training infinitely deep and wide residual neural networks, represented by mean-field neural ordinary differential equations.

6. **[Degree of s-Orbital Participation of the Less Active Metal as a Descriptor for Reaction Barriers in H2 Dissociation on Single-Atom Alloys](https://doi.org/10.1021/acs.jpclett.6c03329)**
   `MLIP` · *The Journal of Physical Chemistry Letters* · 2026-12-09
   <sub>命中：neural network potential</sub>
   > Here, we investigate H2 dissociation on Ag1/Cu(111), Au1/Cu(111), and Cu(111) using six-dimensional quantum dynamics on neural network potential energy surfaces. We report a unified rule: an active dopant in an inert host acts as a center, while an inert dopant in an active host acts as a synergist.

## 按主题展开

_（今日无）_

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（90 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（100 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 736 | ok |
| crossref | 150 | ok |
| openalex | 107 | ok |
| rss | 108 | ok |
| github | 2 | ok |

> 原始 1103 → 去重 989 → 剔除标题噪声 45 → 低相关度 881 → 入库 63。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
