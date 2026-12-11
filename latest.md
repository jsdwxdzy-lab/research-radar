# 科研雷达 · 2026-12-11（周五）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 11:08 · 抓取窗口 12-09 19:08 → 现在 · 候选 1018 → 本轮入库 75 → 今日累计 **6**（本次 +2） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Optimal Crystal Flow for Fast and Reliable Crystal Generation（7.3）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（25 篇）
- **升温主题**：AI for Science 方法与自动化
- **构成**：化学相关生成模型（分子、材料与反应） 3 · 晶体生成模型与逆向设计 1 · 生成模型相关数学 1 · 机器学习势与通用势函数（MLIP / UMA） 1

## 今日最值得看

1. **[Optimal Crystal Flow for Fast and Reliable Crystal Generation](https://arxiv.org/abs/2612.15987)**
   `生成设计` `生成模型` · *arXiv* · 2026-12-10 · [PDF](https://arxiv.org/pdf/2612.15987)
   <sub>命中：crystal generation、flow matching、de novo</sub>
   > De novo crystal generation aims to discover novel materials by exploring the vast combinatorial space of atomic species and lattice geometries. While recent models based on diffusion and flow matching have shown strong generative capabilities, they often require a large number of sampling steps.

2. **[CodeSpec: Interpretable Spectrum-to-Molecular-Graph Translation via Dual Codebooks](https://arxiv.org/abs/2612.15597)**
   `生成模型` · *arXiv* · 2026-12-08 · [PDF](https://arxiv.org/pdf/2612.15597)
   <sub>命中：molecular generation、de novo</sub>
   > Structure elucidation from vibrational spectra is a fundamental inverse problem in chemistry, requiring both accurate molecular prediction and interpretable spectrum-structure associations.

3. **[PhysDock: a physics-guided all-atom diffusion model for protein-ligand complex prediction](https://doi.org/10.1038/s41467-026-80211-6)**
   `生成模型` · *Nature Communications* · 2026-12-10
   <sub>命中：diffusion model</sub>
   > Accurate prediction of protein-ligand complexes remains a central challenge in structural biology. Traditional methods are often computationally inefficient and prone to local minima, while deep learning approaches struggle to capture structural flexibility and physical plausibility.

4. **[Generative-predictive models enable the discovery of topological materials](https://doi.org/10.1038/s41524-026-02407-0)**
   `生成模型` `生成设计` `MLIP` · *npj Computational Materials* · 2026-12-10 · 多源×2
   <sub>命中：diffusion model、density functional theory、fine-tuning</sub>
   > We present a unified generative-predictive framework for the discovery of topological materials, in which the same pretrained generative representation is reused for both topology-conditioned sampling and transfer-learned predictive filtering.

5. **[Affine invariant convergence of Fisher--Rao gradient flows and their discretizations for Gaussian variational inference](https://arxiv.org/abs/2612.16109)**
   `生成数学` · *arXiv* · 2026-12-10 · [PDF](https://arxiv.org/pdf/2612.16109)
   <sub>命中：optimal transport、wasserstein</sub>
   > Gradient flows provide a common geometric approach to sampling and variational inference. We study the Fisher--Rao gradient flow, also known as the natural-gradient flow, for Gaussian variational inference.

6. **[TurboMACE: Fast and Memory-Efficient Inference for MACE Interatomic Potentials](https://arxiv.org/abs/2612.15932)**
   `MLIP` · *arXiv* · 2026-12-10 · [PDF](https://arxiv.org/pdf/2612.15932)
   <sub>命中：density functional theory、mace</sub>
   > Machine-learned interatomic potentials can approach the accuracy of density functional theory at length and time scales beyond standard methods. With suitable training data, they can describe systems ranging from solvated proteins to interfaces and crystalline or disordered solids.

## 按主题展开

_（今日无）_

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（89 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（99 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 738 | ok |
| crossref | 180 | ok |
| openalex | 121 | ok |
| rss | 109 | ok |
| github | 2 | ok |

> 原始 1150 → 去重 1018 → 剔除标题噪声 37 → 低相关度 906 → 入库 75。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
