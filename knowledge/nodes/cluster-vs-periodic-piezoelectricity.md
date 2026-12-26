```json
{
  "id": "cluster-vs-periodic-piezoelectricity",
  "title": "有限团簇与周期体系的压电响应",
  "type": "contrast",
  "parent": "piezoelectric-tensor",
  "research": [
    "piezo"
  ],
  "keywords": [
    "cluster model",
    "finite dimer",
    "periodic boundary conditions",
    "piezoelectric response",
    "hydrogen-bonded dimer"
  ],
  "purpose": "分清有限氢键团簇上的机电响应和周期晶体的压电张量：前者适合看局部机制，后者才对应可与单晶实验对齐的宏观 e、d。",
  "prereq": {
    "intuitive": [
      "偶极、应变与压电的粗略图像",
      "[[piezoelectric-tensor]]、[[molecular-crystals]]"
    ],
    "full": [
      "[[berry-phase-polarization]]：周期体系中的宏观极化",
      "夹持离子与内应变分解"
    ]
  },
  "status": "draft",
  "version": "0.1",
  "updated": "2026-12-03",
  "sources": [
    "werling-2013-hbond-piezo",
    "werling-2014-piezo-hbond",
    "resta-2007-polarization",
    "king-smith-1993-polarization",
    "wu-2005-strain",
    "ieee-176-piezo"
  ],
  "origin": "工作提炼（2026-12-03）",
  "changelog": [
    {
      "version": "0.1",
      "date": "2026-12-03",
      "note": "初稿：团簇偶极响应与周期压电张量的对象差异、适用边界与常见坑；配图 1 张"
    }
  ]
}
```

## 直觉 {intuition}

氢键分子晶体里，压电常常被讲成“氢键被拉开或压紧，偶极跟着变”。把一对氢键分子提出来做成**有限二聚体**，在外电场或强制拉伸下看偶极变化，确实能把局部机制看清楚 [@werling-2013-hbond-piezo][@werling-2014-piezo-hbond]。

但晶体实验和器件报告的是**宏观压电张量**：周期边界下，极化对晶胞应变（或应力）的导数 [@ieee-176-piezo][@wu-2005-strain]。有限团簇没有晶胞，也没有唯一的宏观电场与应变的热力学定义；它的“机电系数”和某个 Voigt 分量 $d_{ij}$ 不是同一个对象。

一句话：团簇算的是**机制示意**；周期 DFT / DFPT 算的是**材料张量**。

![左：真空中的氢键二聚体，偶极可直接定义。右：周期晶胞在应变 η 下的宏观响应，极化需用 Berry 相。均为示意。](figs/cluster-vs-periodic-piezo.svg)

| 符号 | 是什么 | 图里对应 |
| --- | --- | --- |
| $M_1,M_2$ | 氢键两侧的分子 | 左图两个圆 |
| 真空边界 | 有限体系与外界的界面 | 左图外侧灰色箭头 |
| $\eta$ | 晶胞应变 | 右图底部绿色箭头 |
| 宏观极化 $P$ | 周期体系的多值极化（Berry 相） | 右图整胞响应，不是某个分子偶极 |

## 定义与关键公式 {math}

::: definition 有限团簇上的机电响应
对孤立团簇，偶极矩 $\boldsymbol{\mu}$ 可由电荷密度直接积分。可定义例如电场–几何耦合或键长–偶极斜率等标量指标 [@werling-2013-hbond-piezo]。它们描述的是**该有限体系**的响应，单位与边界条件都由团簇设定决定，不自动等于晶体的 $e_{\alpha j}$ 或 $d_{\alpha j}$。
:::

::: definition 周期晶体的压电张量
在周期边界与现代极化理论下，宏观极化 $P$ 由 Berry 相（或等价的Wannier中心表述）定义 [@king-smith-1993-polarization][@resta-2007-polarization]。压电应力系数是

$$e_{\alpha j}=\left.\frac{\partial P_\alpha}{\partial\eta_j}\right|_{\mathcal{E}=0},$$

并可经弹性柔顺换为 $d$（见 [[piezoelectric-tensor]]）[@wu-2005-strain][@ieee-176-piezo]。这里的 $\eta$ 是晶胞应变，求和与平均都在周期结构上进行。
:::

对象不同，数值不能直接对表：

| | 有限团簇 / 二聚体 | 周期晶体 |
| --- | --- | --- |
| 基本量 | 分子偶极 $\boldsymbol{\mu}$ | 宏观极化 $P$（多值，差一个量子） |
| 形变 | 键长、相对位移、外加力 | 晶胞应变 $\eta$ / 应力 $\sigma$ |
| 边界 | 真空；表面与截断敏感 | 周期；无表面 |
| 典型用途 | 局部氢键机制、高通量化学趋势 | 与单晶 $e$、$d$ 及器件取向对齐 |

团簇计算对“哪类氢键在电场下变硬/变软”可以很有启发 [@werling-2014-piezo-hbond]；一旦要和单晶测量的面法向有效 $d$ 或 Voigt 分量比较，就必须回到周期张量，并核对取向与实验对应（见 [[piezoelectric-tensor]]、[[error-sources]]）。

::: assumption 团簇“代表”晶体的隐含条件
只有在响应由少数局部坐标主导、且晶体环境对该坐标的投影可忽略时，团簇排序才可能近似晶体排序。氢键网络、色散堆积和长程静电同时重要的分子晶体，通常不满足这一条。
:::

## 在本研究线里的样子 {mapping}

- **机制解释**：用二聚体或小团簇看氢键在电场下的伸缩与偶极变化，适合写“为什么这类接触可能有大机电耦合”的化学叙事。
- **材料数值**：筛选候选、与实验 $d$ 对表、检查夹持离子项与内应变项，用周期结构上的 $e$、$C$、$Z^{*}$（见 [[dielectric-born]]、[[finite-difference-vs-dfpt]]）。
- **刚体分子图像**：周期晶体里分子的平动/转动内应变，不能被“只拉一根氢键”的团簇模型自动包含；那是集体坐标问题（与刚体分子近似的讨论相邻）。
- **工作流建议**：团簇用于提出可检验的局部假说；用周期计算在同一化学系列上验证假说是否仍排序成立，而不是把团簇系数换算成 $pC/N$ 去报。

## 常见坑 {mapping}

- **单位强行对齐**：把 $\partial\mu/\partial F$ 之类的团簇斜率乘一个任意体积，当成 $d_{ij}$。
- **忽略表面与截断**：团簇大小、封端与基组叠加误差可以大过所讨论的化学趋势。
- **用团簇解释中心对称晶体的“压电”**：宏观 $e$ 被对称性禁戒时，局部偶极响应仍可非零，二者不矛盾，也不能互相证明。
- **只改氢键、不改晶胞**：真实晶体应变同时改变分子取向与氢键几何；只扫键长会漏掉取向通道。

## 检验自己 {mapping}

::: question 解释
为什么周期体系里不能把“把所有分子偶极加起来再除以体积”当作宏观极化的一般定义？
:::

::: question 推导
写出晶体 $e_{\alpha j}=\partial P_\alpha/\partial\eta_j$ 与团簇标量 $\partial\mu_z/\partial F_z$ 在符号层面的三处不同（响应的量、扰动的量、平均的区域）。
:::

::: question 迁移
某系列分子的氢键二聚体机电斜率与周期 DFT 的 $d_{L,\max}$ 排序不一致。你会优先怀疑团簇截断、晶体对称性禁戒，还是内应变中的分子转动通道？怎样用一个最小对照计算分辨？
:::
