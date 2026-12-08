# 科研雷达 · 2026-12-08（周二）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 12:08 · 抓取窗口 12-06 20:08 → 现在 · 候选 899 → 本轮入库 58 → 今日累计 **7**（本次 +3） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：TC-GEM: A Temperature-Concentration Conditioned Generative Model for Electrolyte Formulati…（7.5）
- **本周条目最多**：化学相关生成模型（分子、材料与反应）（19 篇）
- **构成**：化学相关生成模型（分子、材料与反应） 4 · 晶体生成模型与逆向设计 1 · 生成模型相关数学 1 · AI for Science 方法与自动化 1

## 今日最值得看

1. **[TC-GEM: A Temperature-Concentration Conditioned Generative Model for Electrolyte Formulation Design](https://arxiv.org/abs/2612.08840)**
   `生成模型` · *arXiv* · 2026-12-05 · [PDF](https://arxiv.org/pdf/2612.08840)
   <sub>命中：generative model、inverse design、flow matching</sub>
   > Electrolytes critically determine ionic transport, electrochemical performance, and battery safety, making their rational design a key challenge for next-generation batteries. Although recent AI approaches have enabled inverse electrolyte design, existing liquid-electrolyte generators typically fix temperature and salt…

2. **[Mathematically Guaranteed Multi-Property Inverse Molecular Design via Shared Representation and Mixed-Integer Linear Programming](https://arxiv.org/abs/2612.08984)**
   `生成模型` · *arXiv* · 2026-12-05 · [PDF](https://arxiv.org/pdf/2612.08984)
   <sub>命中：molecular design、inverse design</sub>
   > Computational molecular design often requires candidate compounds to satisfy multiple molecular properties simultaneously, making multi-property inverse design an important but still under-explored problem.

3. **[SimpleFold2: Efficient Biomolecular Co-folding with Transformers](https://arxiv.org/abs/2612.08478)**
   `生成模型` · *arXiv* · 2026-12-05 · [PDF](https://arxiv.org/pdf/2612.08478)
   <sub>命中：generative models、flow matching</sub>
   > Biomolecular co-folding models jointly predict the 3D atomic structure of systems where a protein interacts with other proteins, ligands, and nucleic acids. Most modern co-folding models build on the AlphaFold architecture, which designed bespoke components like pair representations, triangle updates, and deep MSA enco…

4. **[DISTINCTA: Separating Distribution Matching from Discovery in Crystal Generation](https://arxiv.org/abs/2612.09074)**
   `生成设计` · *arXiv* · 2026-12-05 · [PDF](https://arxiv.org/pdf/2612.09074)
   <sub>命中：crystal generation</sub>
   > Classical generative metrics (Frechet Inception Distance, kernel MMD, and related feature-space distances) score how well a model matches a target distribution. Discovery needs something else: valid samples that go beyond the training support.

5. **[A Video Diffusion Transformer as a Better Gaussian Atlas Generator Without Rendering Losses](https://arxiv.org/abs/2612.08303)**
   `生成数学` · *arXiv* · 2026-12-04 · [PDF](https://arxiv.org/pdf/2612.08303)
   <sub>命中：optimal transport、flow matching</sub>
   > Given limited 3D data, a practical route to 3D generation is Gaussian Atlas, which stores 3D Gaussians on a 2D grid so that a pretrained 2D diffusion UNet can be fine-tuned to generate them. Many of the strongest generators nowadays are video diffusion transformers.

6. **[Spatial Programming of Transport Pathways in Covalent Organic Framework Membranes](https://doi.org/10.1021/jacs.6c22013)**
   `生成模型` · *Journal of the American Chemical Society* · 2026-12-07
   <sub>命中：inverse design</sub>
   > Membrane design has traditionally focused on tailoring local pore properties to improve selectivity, whereas the role of their spatial arrangement along transport pathways remains less understood.

## 按主题展开

### AI for Science 方法与自动化 · 回落 ↓0.6×

- **[When to Trust Your AI Co-Scientist? Learning Prior Reliability in Closed-Loop Bayesian Optimization](https://arxiv.org/abs/2612.08735)**
  `AI4S` · *arXiv* · 2026-12-05 · [PDF](https://arxiv.org/pdf/2612.08735)
  <sub>命中：bayesian optimization、agent、llm</sub>
  > AI "co-scientists" can accelerate scientific discovery by proposing experimental candidates using knowledge distilled from scientific literature and other pretraining data.

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **12-08**（0 天后）[NeurIPS + ML4PS / AI4Science workshops](https://neurips.cc/) — 机器学习与物理科学交叉方法的最新动向
- **03-10**（92 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（102 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 729 | ok |
| crossref | 82 | ok |
| openalex | 123 | ok |
| rss | 80 | ok |
| github | 0 | ok |

> 原始 1014 → 去重 899 → 剔除标题噪声 37 → 低相关度 804 → 入库 58。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
