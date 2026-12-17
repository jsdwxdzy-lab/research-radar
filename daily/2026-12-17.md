# 科研雷达 · 2026-12-17（周四）

> 领域：计算化学 / 有机分子晶体结构预测、化学生成模型、有机铁电计算与手性分子晶体；低优先级跟踪视觉生成  
> 自动生成 14:39 · 抓取窗口 12-15 22:39 → 现在 · 候选 1024 → 本轮入库 70 → 今日累计 **11**（本次 +1） · 来源 arxiv/crossref/openalex/rss/github

## 今日速览

- **最高相关度**：Property-Aware Molecular Representation Learning for Inverse Molecular Design via Conditio…（8.3）
- **本周条目最多**：机器学习势与通用势函数（MLIP / UMA）（27 篇）
- **构成**：机器学习势与通用势函数（MLIP / UMA） 4 · 化学相关生成模型（分子、材料与反应） 2 · 晶体生成模型与逆向设计 2 · 分子晶体结构预测（CSP）与能量图景 2 · 生成模型相关数学 1

## 今日最值得看

1. **[Property-Aware Molecular Representation Learning for Inverse Molecular Design via Conditional Diffusion Prior VAEs](https://arxiv.org/abs/2612.25694)**
   `生成模型` · *arXiv* · 2026-12-16 · [PDF](https://arxiv.org/pdf/2612.25694)
   <sub>命中：molecular generation、generative models、molecular design</sub>
   > Inverse molecular design using molecular generative models aims to generate molecular structures with desired molecular properties. Although existing molecular generative models through latent representation incorporate target property information into conditional generation, the effectiveness of incorporating the targ…

2. **[Multi-objective molecular inverse design through weighted and autonomous preference optimization](https://arxiv.org/abs/2612.25761)**
   `生成模型` · *arXiv* · 2026-12-16 · [PDF](https://arxiv.org/pdf/2612.25761)
   <sub>命中：generative models、molecular design、inverse design</sub>
   > We introduce a framework for generative molecular inverse design that uses weighted preferences to balance competing properties. The weights control how molecular comparisons are combined for direct preference optimization, translating design priorities into a training signal.

3. **[Molecule-to-film discovery of hosts for n-type charge-generation layers in tandem OLEDs](https://arxiv.org/abs/2612.25754)**
   `MLIP` · *arXiv* · 2026-12-16 · [PDF](https://arxiv.org/pdf/2612.25754)
   <sub>命中：machine learning interatomic potential、interatomic potential、active learning</sub>
   > Tandem organic light-emitting diodes (OLEDs) achieve higher luminance at a given current density by stacking emitting units in series and linking them via charge generation junctions.

4. **[FieldForge: A Pretraining and Post-Training Framework for Flow-Based Crystal Generation](https://arxiv.org/abs/2612.26436)**
   `生成设计` · *arXiv* · 2026-12-16 · [PDF](https://arxiv.org/pdf/2612.26436)
   <sub>命中：crystal generation、flow matching</sub>
   > Generating thermodynamically competitive crystals while retaining novelty remains a central challenge in materials discovery. To address this challenge, we present FieldForge, a flow-based training framework that unifies pretraining (PT), supervised fine-tuning (SFT), and reinforcement learning (RL) within a single cry…

5. **[Investigating Isomorphism and Elucidating the Influence of Heavier Halogens and Trifluoromethyl Substitutions on Fluorine-Based Noncovalent Interactions in N -Aryl Benzamides](https://doi.org/10.1021/acs.cgd.6c01045)**
   `CSP` · *Crystal Growth & Design* · 2026-12-16
   <sub>命中：crystal packing、space group</sub>
   > A systematic investigation of the role of noncovalent interactions in directing supramolecular assembly was carried out on a series of halogen- and trifluoromethyl-substituted N-aryl benzamide derivatives.

6. **[Universal machine-learning potentials for solvation chemistry with r$^2$SCAN accuracy](https://arxiv.org/abs/2612.26332)**
   `MLIP` · *arXiv* · 2026-12-16 · 👤Michele Ceriotti · [PDF](https://arxiv.org/pdf/2612.26332)
   <sub>命中：fine-tuning</sub>
   > Solvation determines the thermodynamics, reactivity and transport of essentially every liquid-phase process. Conformational sampling, the balance of ionic and dispersion interactions and bond-breaking events challenge both ``universal'' machine-learning potentials and the electronic-structure methods they are trained o…

## 按主题展开

### 分子晶体结构预测（CSP）与能量图景 · 持平

- **[phono3py-gpu: GPU-accelerated phonon thermal transport for materials screening and complex crystals](https://arxiv.org/abs/2612.25708)**
  `CSP` · *arXiv* · 2026-12-16 · [PDF](https://arxiv.org/pdf/2612.25708)
  <sub>命中：molecular crystals</sub>
  > Predictive modeling of lattice thermal conductivity is important for advancing energy-conversion technologies, electronics cooling, and thermal insulation.

### 晶体生成模型与逆向设计 · 回落 ↓0.6×

- **[2D-S$^{2}$CG: Structure- and Symmetry-Constrained Two-Dimensional Crystal Generation for Quantum Materials Design](https://arxiv.org/abs/2612.26931)**
  `生成设计` · *arXiv* · 2026-12-16 · [PDF](https://arxiv.org/pdf/2612.26931)
  <sub>命中：crystal generation</sub>
  > Structural motifs and crystalline symmetry play a central role in determining electronic properties of quantum materials, yet systematically realizing prescribed motifs with compatible symmetries in e…

### 生成模型相关数学 · 持平

- **[Gauge Freedom as a Numerical Design Variable](https://arxiv.org/abs/2612.26990)**
  `生成数学` · *arXiv* · 2026-12-16 · [PDF](https://arxiv.org/pdf/2612.26990)
  <sub>命中：flow matching、wasserstein</sub>
  > Many generative models produce samples by numerically transporting noise towards a target distribution. Two velocity fields can produce the same distribution at every instant yet give very different r…

### 机器学习势与通用势函数（MLIP / UMA） · 持平

- **[Chemistry and System Size Determine the Deployment of Fine-Tuned NEP89 and MatterSim Potentials](https://arxiv.org/abs/2612.26398)**
  `MLIP` · *arXiv* · 2026-12-16 · [PDF](https://arxiv.org/pdf/2612.26398)
  <sub>命中：fine-tuning、mattersim</sub>
  > Fine-tuned universal interatomic potentials are routinely validated by fixed-configuration errors, yet how native fine-tuning affects relaxed structures, starting-point consistency, localized chemical…

- **[Machine-Learned Prediction of NMR and IR Signals of Ice Crystals: Can Withholding Structural Information Improve Predictions?](https://doi.org/10.1021/acs.jpcc.6c04271)**
  `MLIP` · *The Journal of Physical Chemistry C* · 2026-12-16
  <sub>命中：mace</sub>
  > Atomistic machine-learning models for prediction of spectroscopic properties in the literature almost invariably employ descriptors based on the complete local atomic geometry surrounding the target a…

## 工具与模型发布

_（窗口内没有关注工具的版本发布）_

## 领域新闻

_（窗口内没有命中关注主题的新闻）_

## 关注课题组的新作

- [Universal machine-learning potentials for solvation chemistry with r$^2$SCAN accuracy](https://arxiv.org/abs/2612.26332) — *arXiv* · 2026-12-16（Michele Ceriotti）

## 会议与活动（未来 120 天，日期以官网为准）

- **03-10**（83 天后）[APS March Meeting](https://www.aps.org/meetings/march) — 凝聚态/材料模拟大本营，MLIP 与晶体方法学分会场集中
- **03-20**（93 天后）[ACS Spring National Meeting](https://www.acs.org/meetings.html) — COMP 分会（计算化学）与晶体学相关 symposium
- **04-15**（119 天后）[MRS Spring Meeting](https://www.mrs.org/spring-meeting) — 材料信息学、机器学习势相关 session

## 运行健康

| 数据源 | 抓取 | 状态 |
| --- | --- | --- |
| arxiv | 771 | ok |
| crossref | 152 | ok |
| openalex | 129 | ok |
| rss | 110 | ok |
| github | 1 | ok |

> 原始 1163 → 去重 1024 → 剔除标题噪声 30 → 低相关度 924 → 入库 70。

<sub>配置 `config/config.json` · 历史 `state/radar.sqlite3` · 重跑 `./run_daily.sh` · 调试 `python3 -m radar explain '标题'`</sub>
