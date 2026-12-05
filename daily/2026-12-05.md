# 科研雷达 · 2026-12-05（周六）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 12:34 · 抓取窗口 12-03 20:34 → 现在 · 候选 950 → 本轮入库 59 → 今日累计 **4**（本次 +0） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Scalable Prediction of Complex Surface Reconstructions under Reaction Conditions via Varia…（6.2）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（25 篇）
- **构成**：机器学习势与通用势函数（MLIP / UMA） 2 · 化学相关生成模型（分子、材料与反应） 2

## 今日最值得看

1. **[Scalable Prediction of Complex Surface Reconstructions under Reaction Conditions via Variable-Lattice Harmony-Search-Based Global Optimization](https://doi.org/10.1021/acs.jctc.6c01917)**
   `MLIP` · *Journal of Chemical Theory and Computation* · 2026-12-04
   <sub>命中：density functional theory、fine-tuning、mlip</sub>
   > Determining operando surface structures by global optimization with machine learning interatomic potentials (MLIPs) remains challenging because of vast search spaces and inaccuracies in predicted potential energy surfaces (PES).

2. **[Reconstructing Electronic Property Distributions from the Coarse-Grained Resolution with Conditional Flow Matching](https://doi.org/10.1021/acs.jctc.6c02205)**
   `生成模型` · *Journal of Chemical Theory and Computation* · 2026-12-05
   <sub>命中：flow matching</sub>
   > Coarse-grained (CG) simulations efficiently sample the mesoscale morphologies that govern charge, ion, and exciton transport in soft electronic materials, but they integrate out the atomistic degrees of freedom needed to evaluate electronic properties.

3. **[Conservation-Resolved Error Decomposition: A Benchmark Axis for Electronic-Structure Methods and Machine-Learned Interatomic Potentials](https://doi.org/10.1021/acs.jctc.6c01914)**
   `MLIP` · *Journal of Chemical Theory and Computation* · 2026-12-04
   <sub>命中：omol25</sub>
   > Molecular benchmarks rank methods by how closely they reproduce the energies of single molecules. Thermochemical predictions are made with reaction energies, in which part of each molecule’s error cancels and the rest survives, so the two kinds of benchmark can rank methods in opposite orders.

4. **[Surrogate-Gated Generation and Foundation-Model Embeddings for Bayesian Materials Design](https://doi.org/10.1039/d6dd00590j)**
   `生成模型` · *Digital Discovery* · 2026-12-04
   <sub>命中：foundation model</sub>
   > Closed-loop materials discovery iterates between proposing candidate structures and evaluating their properties, and property evaluation dominates the cost. In the generative variant, a learned prior proposes candidate crystals and a...

## 按主题展开

_（今日无）_

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **12-08**（3 天后）[NeurIPS + ML4PS / AI4Science workshops](https://neurips.cc/) — 机器学习与物理科学交叉方法的最新动向
- **03-10**（95 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（105 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 740 | ok |
| crossref | 127 | ok |
| openalex | 117 | ok |
| rss | 106 | ok |
| github | 1 | ok |

> 原始 1091 → 去重 950 → 剔除标题噪声 34 → 低相关度 857 → 入库 59。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
