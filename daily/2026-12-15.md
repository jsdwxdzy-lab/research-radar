# 科研雷达 · 2026-12-15（周二）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 12:08 · 抓取窗口 12-13 20:08 → 现在 · 候选 919 → 本轮入库 58 → 今日累计 **7**（本次 +1） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：SAFE: Structure-Assisted Feature Enhancement for End-to-End Adsorption-Energy Prediction（6.7）
- **本周条目最多**：分子晶体结构预测（CSP）与能量图景（22 篇）
- **构成**：机器学习势与通用势函数（MLIP / UMA） 4 · 生成模型相关数学 2 · AI for Science 方法与自动化 1

## 今日最值得看

1. **[SAFE: Structure-Assisted Feature Enhancement for End-to-End Adsorption-Energy Prediction](https://doi.org/10.1021/acs.jctc.6c01654)**
   `MLIP` · *Journal of Chemical Theory and Computation* · 2026-12-14
   <sub>命中：machine learning interatomic potential、interatomic potential</sub>
   > Adsorption energy is a fundamental descriptor in heterogeneous catalysis and a key target for high-throughput catalyst screening. Unlike machine-learning interatomic potential approaches that require iterative energy- and force-driven structural relaxation, the initial-structure-to-relaxed-energy (IS2RE) task provides…

2. **[Persistent Water-Starved Hydronium States Accompany Slow Grotthuss Hopping in HCl/NaCl Water-Ethanol Electrolytes](https://arxiv.org/abs/2612.20132)**
   `MLIP` · *arXiv* · 2026-12-12 · [PDF](https://arxiv.org/pdf/2612.20132)
   <sub>命中：active learning、equivariant、mace</sub>
   > The Grotthuss mechanism transports excess protons by reorganizing hydrogen-bond networks, but its response to local solvation changes and ion association in water-ethanol electrolytes remains incompletely resolved.

3. **[FRAME: finite element reasoning and AI-agent model engine for generative physics understanding benchmark and fine-tuning](https://doi.org/10.1038/s41524-026-02387-1)**
   `AI4S` · *npj Computational Materials* · 2026-12-15 · 多源×2
   <sub>命中：multimodal、benchmark、agent、llm</sub>
   > Finite element analysis (FEA) is central to computational materials and engineering design, yet interpreting simulation fields remains a manual, expert-intensive bottleneck. Existing AI-for-science benchmarks rarely test post-processing that links contour plots, boundary conditions, material response, and design object…

4. **[Distance-Dependent Angular Resolution for Equivariant Interatomic Potentials](https://arxiv.org/abs/2612.19902)**
   `MLIP` · *arXiv* · 2026-12-12 · [PDF](https://arxiv.org/pdf/2612.19902)
   <sub>命中：equivariant、omol25</sub>
   > Equivariant machine-learned interatomic potentials (MLIPs) typically use the same angular resolution on every edge, regardless of interatomic distance. We introduce radial gates with learnable cutoff radii that adapt angular resolution to interatomic distance within each message-passing block.

5. **[Gradient-Descent Based Convergence, Error Analysis, and Sampling Guarantees for Flow Matching in Deep ReLU Networks](https://arxiv.org/abs/2612.19301)**
   `生成数学` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.19301)
   <sub>命中：flow matching、wasserstein</sub>
   > Flow matching has proven to be a highly efficient technique for generative modeling of complex data. It learns the velocity field of a continuous normalizing flow by least-squares regression on simple displacement labels.

6. **[Soft Order-Preserving Imitation Learning from Observations](https://arxiv.org/abs/2612.19790)**
   `生成数学` · *arXiv* · 2026-12-12 · [PDF](https://arxiv.org/pdf/2612.19790)
   <sub>命中：optimal transport、wasserstein</sub>
   > In this paper, we study how to appropriately preserve expert temporal information in Imitation Learning from Observa?tion (IfO). Existing methods either overlook temporal struc?ture or impose brittle constraints based on absolute timestep synchronization or monotonic progress, potentially excluding valid correspondence…

## 按主题展开

### 机器学习势与通用势函数（MLIP / UMA） · 回落 ↓0.6×

- **[MLIP Embeddings Predict Extraordinary Material Properties](https://arxiv.org/abs/2612.19415)**
  `MLIP` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.19415)
  <sub>命中：mlip</sub>
  > Extraordinary materials have properties beyond the range of typical training datasets, so discovering them requires predictors that can extrapolate past the labels they were trained on.

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（85 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（95 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 754 | ok |
| crossref | 117 | ok |
| openalex | 123 | ok |
| rss | 60 | ok |
| github | 0 | ok |

> 原始 1054 → 去重 919 → 剔除标题噪声 35 → 低相关度 826 → 入库 58。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
