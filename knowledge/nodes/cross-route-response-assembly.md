```json
{
  "id": "cross-route-response-assembly",
  "title": "跨路线组装离子响应",
  "type": "method",
  "parent": "finite-difference-vs-dfpt",
  "research": ["piezo"],
  "keywords": [
    "ionic contribution",
    "Born effective charge",
    "force constants",
    "internal strain",
    "hybrid elastic constants",
    "response reconstruction"
  ],
  "purpose": "离子对压电/弹性的贡献形式上是 Z*、力常数与内应变的组合；当这些块来自不同数值路线或不同能量面时，组装结果不再是任一能量面的精确导数，需要说清它检验的是什么。",
  "prereq": {
    "intuitive": [
      "[[piezoelectric-tensor]] 的夹持离子项与内应变项",
      "[[finite-difference-vs-dfpt]]：两条路线在什么条件下应一致"
    ],
    "full": [
      "[[elastic-tensor]] 里弛豫离子弹性常数的分解",
      "[[dielectric-born]] 的玻恩有效电荷"
    ]
  },
  "status": "draft",
  "version": "0.1",
  "updated": "2026-11-30",
  "origin": "工作提炼（2026-11-30）",
  "sources": [
    "wu-2005-strain",
    "baroni-2001-dfpt",
    "ieee-176-piezo"
  ],
  "changelog": [
    {
      "version": "0.1",
      "date": "2026-11-30",
      "note": "初稿：跨路线组装的代数结构、何时不再是精确导数、闭合检验与虚模；配图 1 张"
    }
  ]
}
```

## 直觉 {intuition}

弛豫离子压电（以及弹性里的离子项）不是一个“黑盒输出”，而是几块中间量的组合：玻恩有效电荷 $Z^{*}$、力常数矩阵 $K$、内应变耦合 $\Lambda$，再必要时加上夹持离子项 $\bar e$ 或 $\bar C$ [@wu-2005-strain]。

数值上，这些块常常来自**不同开关**：例如电场微扰给出 $Z^{*}$ 与 $\bar e$，原子/应变有限差分给出 $K$ 与 $\Lambda$。若所有块都对**同一个**能量泛函、同一套基组与 k 点收敛，这种拆开只是实现细节，组装后仍应逼近该能量面的解析二阶导数 [@baroni-2001-dfpt]。

一旦某条路线缺了某一物理项（典型例子：微扰实现未包含某色散校正，而有限差分路线包含），再把 $Z^{*}$（路线 A）和 $K,\Lambda$（路线 B）拼回去，得到的就不是 A 的导数，也不是 B 的导数，而是一个**混合面**上的组装量。它可以作敏感性检查，但不能自动当成“正确的压电 $e$”。

![示意：路线 A 的 Z* 与路线 B 的 K、Λ 组装成离子项，结果不是任一路线的精确导数。](figs/cross-route-response-assembly.svg)

| 符号 | 是什么 | 图里对应 |
| --- | --- | --- |
| $Z^{*}$、$\bar e$ | 玻恩电荷与夹持离子压电（常来自电场微扰） | 左上蓝框 |
| $K$、$\Lambda$ | 力常数与内应变耦合（常来自位移/应变差分） | 左下橙框 |
| $e_{\mathrm{ion}}$ | 组装得到的离子压电贡献 | 中间紫框 |
| “Not exact” | 混合面结果不是单一能量面的导数 | 右侧红框 |

图是示意，不对应具体程序开关。

## 定义与关键公式 {math}

在均匀应变下，弛豫离子压电应力系数可写成 [@wu-2005-strain]

$$
e_{\alpha j} = \bar e_{\alpha j} + \frac{1}{\Omega}\sum_{m,n} Z^{*}_{m\alpha}\,(K^{-1})_{mn}\,\Lambda_{nj},
$$

其中 $\Omega$ 是晶胞体积；$m,n$ 遍历去掉整体平移后的原子自由度；$\Lambda_{nj}=-\partial^{2}E/\partial u_n\partial\eta_j$。弹性的离子软化项是同构的：

$$
C_{ij} = \bar C_{ij} - \frac{1}{\Omega}\sum_{m,n}\Lambda_{mi}\,(K^{-1})_{mn}\,\Lambda_{nj}.
$$

::: definition 同面组装与跨面组装
**同面组装**：$\bar e$（或 $\bar C$）、$Z^{*}$、$K$、$\Lambda$ 都是同一能量面 $E$ 上、同一数值设定下收敛的导数块；此时上式是 $E$ 的二阶导数分解。
**跨面组装**：至少一块来自另一能量面 $E'$ 或另一套未对齐的数值设定；记结果为 $\tilde e$ 或 $\tilde C$。一般地，$\tilde e$ 既不等于 $\partial^{2}E$，也不等于 $\partial^{2}E'$。
:::

::: approximation 跨面组装的可用含义
跨面组装只在下列有限目的下有解释价值：估计“若把某一通道换成另一路线，离子项会偏多少”；或做闭合检验（把组装结果与第三条、独立的有限差分极化–应变斜率比较）。它不是把缺失物理项“补进”微扰实现的正式定理。
:::

::: unverified 待核验
- 具体程序中电场微扰是否包含某一色散或杂化项，按该版本的文档与能量–力一致性测试核对；这里不预设某软件的默认行为。
- 丢掉虚模（$K$ 的负本征值）后再求逆，等于在子空间上重定义响应；与“结构不稳定就不报告弛豫离子张量”是两种不同选择，后果需对照力常数谱再写清。
:::

## 在本研究线里的样子 {mapping}

- **压电链**：常见实现是电场微扰给 $Z^{*}$、$\bar e$，有限差分给弹性与力常数，再换成 $d=e\,s^{E}$ [@ieee-176-piezo]。先确认这些块是否同面；若色散只进入其中一条路线，把差异当成**方法不确定度**，不要只报一个拼出来的中心值。
- **闭合检验**：在同一结构上，用小应变 + 极化差分得到的有效 $e$（或 $d$）与组装结果比较；分歧大时，优先查虚模、步长、自洽阈值与是否同面（见 [[finite-difference-vs-dfpt]]、[[berry-phase-polarization]]）。
- **弹性混合**：$\tilde C=\bar C_{\mathrm{A}}+C_{\mathrm{ion,B}}$ 与压电同构；软本征方向上跨面偏差会被柔顺放大（见 [[elastic-tensor]]、[[energy-structure-response]]）。

## 常见坑 {mapping}

- **把跨面 $\tilde e$ 写成“该泛函的压电系数”**：标签应写明各块来源，否则无法复现。
- **闭合差很大仍继续换算 $d$**：离子项主导时，$K^{-1}$ 的病态或虚模处理会主导分歧。
- **只对能量做一致性、不对响应块做一致性**：总能接近不保证 $Z^{*}$ 与 $K$ 来自可比的面。
- **用跨面组装“修复”缺失项**：这是启发性诊断，不是把未实现的微扰项补进理论的合法手续。

## 检验自己 {mapping}

::: question 解释
为什么“$Z^{*}$ 来自路线 A、$K$ 来自路线 B”时，组装出的离子压电一般不是 A 或 B 的精确导数？
:::

::: question 推导
从 $e_{\mathrm{ion}}\propto Z^{*}K^{-1}\Lambda$ 看：若 $K$ 有一个很小的正本征值，而 $Z^{*}$ 与 $\Lambda$ 在该模上的投影不小，$e_{\mathrm{ion}}$ 会怎样？
:::

::: question 迁移
若同面的有限差分与微扰在 $\bar e$ 上一致，但跨面组装的弛豫离子 $e$ 与第三种应变–极化差分差很多，你会先查哪一块？
:::
