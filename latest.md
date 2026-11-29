# 科研雷达 · 2026-11-29（周日）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 12:48 · 抓取窗口 11-27 20:48 → 现在 · 候选 814 → 本轮入库 59 → 今日累计 **7**（本次 +0） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：klasp: Performance-Portable Crystal Structure Prediction with Distributed Multipoles and M…（14.2）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（36 篇）
- **构成**：机器学习势与通用势函数（MLIP / UMA） 3 · 分子晶体结构预测（CSP）与能量图景 2 · 手性分子与分子晶体 1 · 化学相关生成模型（分子、材料与反应） 1

## 今日最值得看

1. **[klasp: Performance-Portable Crystal Structure Prediction with Distributed Multipoles and Machine-Learned Interatomic Potentials](https://doi.org/10.26434/chemrxiv.15012881/v1)**
   `CSP` · *ChemRxiv* · 2026-11-26
   <sub>命中：crystal structure prediction (csp)、crystal structure prediction、molecular crystals、crystal structure、lattice energy</sub>
   > Crystal structure prediction (CSP) of molecular crystals commonly begins with the lattice energy minimisation of very large numbers of trial structures, treating molecules as rigid bodies interacting through distributed multipoles and an empirical repulsion–dispersion potential.

2. **[Crystal-Structure-Guided Enantioselective Binding of Kynurenine by a Chiral Cd(II)−IMP−Phen Coordination Polymer](https://doi.org/10.1021/acs.cgd.6c01179)**
   `手性晶体` · *Crystal Growth & Design* · 2026-11-28
   <sub>命中：chiral molecular、enantiomeric、chirality、chiral</sub>
   > A chiral cadmium−inosine monophosphate−phen coordination polymer, CP-1, was designed as a crystal-structure-guided host for enantioselective recognition of kynurenine (KYN). CP-1 forms a 1D phosphate-bridged chain. Two chains assemble into a 2D supramolecular network through π−π stacking between phen units.

3. **[Generating proteins with computationally predicted functions and multiple states via multimodal diffusion](https://doi.org/10.1038/s42256-026-01329-2)**
   `生成模型` · *Nature Machine Intelligence* · 2026-11-27
   <sub>命中：diffusion transformer、generative models、diffusion model</sub>
   > Generating proteins with the full diversity and complexity of functions found in nature is a grand challenge in protein design. Here we present protein diffusion transformer (ProDiT), a multimodal diffusion model that unifies sequence and structure modelling paradigms to enable the generation of proteins with computati…

4. **[In silico design and prediction of M-sandwiched MCP (M = Cu, Ag, Au) compounds featuring buckled phosphidocarbide sheets](https://doi.org/10.1039/d6cp02532c)**
   `CSP` · *Physical Chemistry Chemical Physics* · 2026-11-24
   <sub>命中：crystal structure prediction、crystal structure、space group</sub>
   > A new family of ternary MCP phosphidocarbide compounds (M = Cu, Ag, Au) is predicted by combining evolutionary crystal structure prediction with density functional theory calculations.

5. **[Self-Organized Defect Clustering and Concentration-Dependent Vacancy Diffusion in MoS2](https://doi.org/10.1021/acsmaterialslett.6c00965)**
   `MLIP` · *ACS Materials Letters* · 2026-11-27
   <sub>命中：machine learning interatomic potential、interatomic potential</sub>
   > Defect migration is crucial for the functional behavior of transition-metal dichalcogenide-based devices, such as MoS2 memristors and memtransistors. Sulfur-vacancy migration has been shown to govern the memristive behavior of MoS2.

6. **[Quasichemical short-range order in high-entropy reciprocal melts: Li, Na, K‖F, Cl](https://doi.org/10.1039/d6cp03168d)**
   `MLIP` · *Physical Chemistry Chemical Physics* · 2026-11-25
   <sub>命中：machine learning interatomic potential、interatomic potential</sub>
   > We present a combined molecular dynamics and analytical study of quasichemical short-range order and entropy decomposition in the high-entropy reciprocal quaternary melt LiF-NaF-KF-LiCl-NaCl-KCl (equimolar composition Li1/6Na1/6K1/6F1/4Cl1/4) at 900 K.

## 按主题展开

### 机器学习势与通用势函数（MLIP / UMA） · 持平

- **[Simulating Silicon Surface Passivation in Water using ReaxFF Force Field and Fine-Tuned Machine Learning Models](https://doi.org/10.26434/chemrxiv.15012877/v1)**
  `MLIP` · *ChemRxiv* · 2026-11-26
  <sub>命中：fine-tuning、mlip</sub>
  > The passivation of silicon surfaces is important in several industrial settings, such as for semiconductor device fabrication and photovoltaic applications.

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 会议与活动（未来 120 天，日期以官网为准）

- **12-01**（2 天后）[MRS Fall Meeting](https://www.mrs.org/fall-meeting) — 材料计算与 AI 相关 session
- **12-08**（9 天后）[NeurIPS + ML4PS / AI4Science workshops](https://neurips.cc/) — 机器学习与物理科学交叉方法的最新动向
- **03-10**（101 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（111 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 645 | ok |
| crossref | 66 | ok |
| openalex | 121 | ok |
| rss | 108 | ok |
| github | 0 | ok |

> 原始 940 → 去重 814 → 剔除标题噪声 29 → 低相关度 726 → 入库 59。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
