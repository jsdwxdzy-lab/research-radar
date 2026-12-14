# 科研雷达 · 2026-12-14（周一）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 11:08 · 抓取窗口 12-12 19:08 → 现在 · 候选 683 → 本轮入库 56 → 今日累计 **5**（本次 +4） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Lightweight Transformer Autoencoders Efficiently Compress 3D Molecular Structures（13.6）
- **本周条目最多**：分子晶体结构预测（CSP）与能量图景（22 篇）
- **升温主题**：手性分子与分子晶体
- **构成**：化学相关生成模型（分子、材料与反应） 3 · 分子晶体结构预测（CSP）与能量图景 2

## 今日最值得看

1. **[Lightweight Transformer Autoencoders Efficiently Compress 3D Molecular Structures](https://arxiv.org/abs/2612.17576)**
   `生成模型` `生成设计` · *arXiv* · 2026-12-10 · [PDF](https://arxiv.org/pdf/2612.17576)
   <sub>命中：diffusion transformer、molecular generation、diffusion models、molecular design、diffusion model 等 8 个</sub>
   > Diffusion models have emerged as central pillars in structural biology and computational chemistry, underpinning state-of-the-art pipelines for \emph{de novo} 3D molecular design and structure-based generative modeling.

2. **[Not How Much, but Where: A Jump-Process Theory of Probability Redistribution and Convergence in Generative Models](https://arxiv.org/abs/2612.18355)**
   `生成模型` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.18355)
   <sub>命中：generative models、flow matching</sub>
   > Diffusion, flow-matching, transition-matching and generator-matching models generate images, molecules and protein conformations by gradually transforming noise into data. Each family, however, describes this transformation in its own language (stochastic denoising, continuous transport or discrete transitions), so the…

3. **[Complex Structural Evolution and Compressibility of $β$-Cu$_2$V$_2$O$_7$ under Pressure](https://arxiv.org/abs/2612.18380)**
   `CSP` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.18380)
   <sub>命中：polymorphism、polymorph</sub>
   > The structural response of $β$-Cu$_2$V$_2$O$_7$ to compression was investigated by synchrotron single-crystal X-ray diffraction up to 12.6 GPa using helium as a highly hydrostatic pressure-transmitting medium and complemented by density-functional theory calculations.

4. **[FragBART: fragment-masked denoising for molecular generation with SAFE](https://arxiv.org/abs/2612.17958)**
   `生成模型` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.17958)
   <sub>命中：molecular generation</sub>
   > Chemical language models for molecular generation have largely relied on atom-level string representations, while fragment-aware models remain comparatively limited. Here we introduce FragBART, to our knowledge the first encoder-decoder molecular generator pretrained on Sequential Attachment-based Fragment Embedding (S…

5. **[Lattice Energy Reservoirs in Halide Perovskites: A Nonequilibrium Paradigm for Emerging Functionalities](https://arxiv.org/abs/2612.17941)**
   `CSP` · *arXiv* · 2026-12-11 · [PDF](https://arxiv.org/pdf/2612.17941)
   <sub>命中：lattice energy</sub>
   > Metal halide perovskites exhibit an extraordinary range of nonequilibrium phenomena that distinguish them from conventional semiconductors, including slowed hot-carrier cooling, efficient anti-Stokes photoluminescence, dynamic defect tolerance, variable long carrier lifetimes, light-soaking effects, persistent structur…

## 按主题展开

_（今日无）_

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
| arxiv | 538 | ok |
| crossref | 43 | ok |
| openalex | 119 | ok |
| rss | 96 | ok |
| github | 0 | ok |

> 原始 796 → 去重 683 → 剔除标题噪声 32 → 低相关度 595 → 入库 56。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
