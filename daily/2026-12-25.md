# 科研雷达 · 2026-12-25（周五）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 15:00 · 抓取窗口 12-23 23:00 → 现在 · 候选 846 → 本轮入库 34 → 今日累计 **7**（本次 +1） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Gromov-Wasserstein Geometric Flow for Whole Slide Image Prognosis Prediction（8.5）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（30 篇）
- **构成**：机器学习势与通用势函数（MLIP / UMA） 3 · 生成模型相关数学 2 · 晶体生成模型与逆向设计 2

## 今日最值得看

1. **[Gromov-Wasserstein Geometric Flow for Whole Slide Image Prognosis Prediction](https://arxiv.org/abs/2612.40915)**
   `生成数学` · *arXiv* · 2026-12-24 · [PDF](https://arxiv.org/pdf/2612.40915)
   <sub>命中：schrödinger bridge、optimal transport、flow matching、wasserstein</sub>
   > Multiple instance learning (MIL) is used for whole-slide image (WSI)-based prognosis prediction, aggregating patch-level morphology into patient-level outcomes. Existing methods rely on feature-based attention or similarity-based aggregation, overlooking intrinsic metric geometry and higher-order relations among morpho…

2. **[DiffraCSP: Asynchronous Dual-Stream Flows for Crystal Generation and Diffraction Inversion](https://arxiv.org/abs/2612.41067)**
   `生成设计` · *arXiv* · 2026-12-24 · [PDF](https://arxiv.org/pdf/2612.41067)
   <sub>命中：crystal generation、de novo</sub>
   > De novo crystal generation asks which structures could form, yet materials discovery often demands knowing which structure actually formed. We present DiffraCSP, a continuous-flow framework that unifies de novo generation with diffraction-based structure determination.

3. **[DFT-level continuum solvation from small molecules to proteins with an equivariant neural network](https://arxiv.org/abs/2612.40956)**
   `MLIP` · *arXiv* · 2026-12-24 · [PDF](https://arxiv.org/pdf/2612.40956)
   <sub>命中：equivariant、mace</sub>
   > Quantum-chemical solvation models such as COSMO-SAC predict liquid-mixture thermodynamics from molecular structure, but their need for DFT calculations limits the number and size of molecules.

4. **[Elastic constants of multi-component EAM alloys from single-trajectory stress fluctuations](https://arxiv.org/abs/2612.40667)**
   `MLIP` · *arXiv* · 2026-12-24 · [PDF](https://arxiv.org/pdf/2612.40667)
   <sub>命中：potential energy surface、interatomic potential</sub>
   > Finite-temperature elastic constants connect an interatomic potential to the mechanical response of a crystalline alloy. They also probe the curvature of the potential-energy surface, where recent benchmarks find the largest errors of machine-learned potentials.

5. **[Leveraging Generative Uncertainty Modeling for Distributionally Robust Offline Reinforcement Learning](https://arxiv.org/abs/2612.41298)**
   `生成数学` · *arXiv* · 2026-12-24 · [PDF](https://arxiv.org/pdf/2612.41298)
   <sub>命中：flow matching、wasserstein</sub>
   > Distributionally robust offline RL addresses the challenge of distribution shift of deployment environment by optimizing policies against an uncertainty set of environment dynamics.

6. **[Magnetic Structures Database for Two-Dimensional Materials: Symmetry-Aided Magnetic Structure Generation and High-Throughput Calculations](https://arxiv.org/abs/2612.40647)**
   `生成设计` · *arXiv* · 2026-12-24 · [PDF](https://arxiv.org/pdf/2612.40647)
   <sub>命中：structure generation</sub>
   > Two-dimensional (2D) magnets offer a platform for exploring emergent quantum phenomena and developing atomically thin devices. Many of these phenomena and functionalities depend on microscopic magnetic structures and the resulting magnetic symmetries, yet such structures have been experimentally established for only a…

## 按主题展开

### 机器学习势与通用势函数（MLIP / UMA） · 持平

- **[Diversity-Aware Genetic Sampling with Machine Learned Interatomic Potential Aided Generative Low-Energy Structure Search of Chemically Disordered Alloy](https://arxiv.org/abs/2612.40392)**
  `MLIP` · *arXiv* · 2026-12-24 · [PDF](https://arxiv.org/pdf/2612.40392)
  <sub>命中：interatomic potential</sub>
  > The vast configurational space of high-entropy alloys makes it difficult to identify energetically favorable atomic arrangements and determine how local chemical ordering affects alloy stability.

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（75 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（85 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium
- **04-15**（111 天后）[MRS Spring Meeting](https://www.mrs.org/spring-meeting) — 材料信息学、机器学习势相关 session

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 790 | ok |
| crossref | 101 | ok |
| openalex | 14 | ok |
| rss | 54 | ok |
| github | 0 | ok |

> 原始 959 → 去重 846 → 剔除标题噪声 14 → 低相关度 798 → 入库 34。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
