```json
{
  "id": "ensembles",
  "title": "系综与配分函数",
  "type": "concept",
  "parent": "statmech",
  "research": ["csp"],
  "keywords": [
    "statistical ensemble",
    "partition function",
    "canonical ensemble",
    "grand canonical ensemble",
    "chemical potential"
  ],
  "purpose": "微正则、正则与巨正则（以及恒温恒压）怎样规定“平均什么”；配分函数 Q 是状态函数的生成装置，不是又一个能量。",
  "prereq": {
    "intuitive": [
      "温度、压强、粒子数作为宏观约束",
      "玻尔兹曼因子 e^{-E/kT} 的直观含义"
    ],
    "full": [
      "相空间积分或量子态求和的记号",
      "[[free-energy]] 中亥姆霍兹与吉布斯自由能"
    ]
  },
  "status": "draft",
  "version": "0.1",
  "updated": "2026-11-30",
  "origin": "工作提炼（2026-11-30）",
  "sources": [
    "frenkel-2002-sim"
  ],
  "changelog": [
    {
      "version": "0.1",
      "date": "2026-11-30",
      "note": "由候选补成草稿：系综含义、配分函数与自由能、μ 与巨正则、常见概念混淆"
    }
  ]
}
```

## 直觉 {intuition}

统计力学要回答的不是“这个分子现在在哪”，而是：在给定的宏观约束下，微观状态按什么权重出现，宏观量（能量、压强、密度……）的平均值是多少。

**系综** (ensemble) 就是对约束的选择：

- 孤立、固定 $E,V,N$ → 微正则：每个允许的微观状态等权；
- 与热浴接触、固定 $T,V,N$ → 正则：权重 $\propto e^{-E/k_{\mathrm{B}}T}$；
- 还可换粒子（固定 $T,V,\mu$）→ 巨正则；或固定 $T,P,N$ → 恒温恒压。

**配分函数** $Q$（正则里常写作 $Q(N,V,T)$）把所有允许微观状态的权重加总。它本身不是能量；对 $\ln Q$ 求导才给出平均能量、压强、化学势等。把 $Q$ 想成“又一个要最小化的能量”，是常见概念混淆。

## 定义与关键公式 {math}

::: definition 正则配分函数与亥姆霍兹自由能
对可区分的经典或量子体系，正则配分函数 $Q(N,V,T)$ 是玻尔兹曼因子对微观状态的求和（或相空间积分，含正确的 $h$ 与全同粒子因子）。亥姆霍兹自由能

$$
F(N,V,T) = -k_{\mathrm{B}}T\ln Q(N,V,T).
$$

其中 $k_{\mathrm{B}}$ 是玻尔兹曼常数；$T$ 是绝对温度。平均能量 $U=\langle E\rangle = -\partial\ln Q/\partial\beta$（$\beta=1/k_{\mathrm{B}}T$），压强 $P=k_{\mathrm{B}}T(\partial\ln Q/\partial V)_{N,T}$ [@frenkel-2002-sim]。
:::

::: definition 化学势与巨配分函数
化学势 $\mu$ 是“在恒温恒容下再加入一个粒子时，自由能怎样变”：

$$
\mu = \left(\frac{\partial F}{\partial N}\right)_{T,V}.
$$

巨正则配分函数 $\Xi(T,V,\mu)=\sum_{N} e^{\beta\mu N} Q(N,V,T)$，巨势 $\Phi=-k_{\mathrm{B}}T\ln\Xi$，平均粒子数 $\langle N\rangle=k_{\mathrm{B}}T(\partial\ln\Xi/\partial\mu)_{T,V}$ [@frenkel-2002-sim]。
:::

恒温恒压系综的配分函数对压强积分（或对体积加权），对应的热力学势是吉布斯自由能 $G(N,P,T)$；晶体多晶型在给定 $T,P$ 下比较的是 $G$，不是真空 $0\ \mathrm{K}$ 的静态能量（见 [[free-energy]]）。

::: unverified 待核验
- 经典相空间里 $N!$ 与 $h^{3N}$ 的约定、以及量子与经典交叉的精确陈述，按所用教材章节核对；不同书对“绝对化学势”零点的写法可能不同。
- 分子晶体 CSP 文献里用的“自由能”常是谐振（或准简谐）近似下的 $F$ 或 $G$，与完整构型采样的 $G$ 不是同一层近似。
:::

## 在本研究线里的样子 {mapping}

- **多晶型排序**：静态 DFT 能量差只是 $T\to 0$、忽略振动熵时的起点；有限温度比较要进入 $F$ 或 $G$（见 [[free-energy]]、[[quasi-harmonic]]）。
- **分子动力学与蒙特卡罗**：在 $NVT$ 或 $NPT$ 下采样，是在用轨迹近似系综平均；时间平均代替系综平均依赖于各态历经假设（见 [[molecular-dynamics]]）。
- **化学势**：吸附、缺陷、开口体系才需要显式 $\mu$；闭口晶体同组分多晶型比较通常不引入巨正则，但理解 $\mu$ 有助于读清“粒子库”类模拟。

## 常见坑 {mapping}

- **把配分函数 $Q$ 当成能量**：$Q$ 无能量量纲（或按定义携带常数因子）；极值原理作用在 $F=-k_{\mathrm{B}}T\ln Q$ 上。
- **混淆 $F$ 与 $U$**：正则系综里系统能量会涨落；$F$ 才是该约束下的热力学势。
- **说“μ 就是每个粒子的能量”**：$\mu$ 是自由能对粒子数的导数，含熵贡献，不等于 $U/N$。
- **全同粒子计数漏掉 $N!$**：会导致熵和化学势出现错误的体积依赖；这是理想气经典极限的标准陷阱 [@frenkel-2002-sim]。

## 检验自己 {mapping}

::: question 解释
不用公式：配分函数和亥姆霍兹自由能各回答什么问题？为什么不能把 $Q$ 本身当成“要最小化的能量”？
:::

::: question 推导
由 $F=-k_{\mathrm{B}}T\ln Q$ 写出 $U=\langle E\rangle$ 与 $S=(U-F)/T$ 的表达式（正则系综）。
:::

::: question 迁移
比较两个分子晶体多晶型时，什么情况下只比静态能量不够？你会转向 $F$ 还是 $G$，取决于实验固定的是哪些变量？
:::
