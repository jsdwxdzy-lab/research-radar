```json
{
  "id": "bayesian-optimization",
  "title": "贝叶斯优化",
  "type": "method",
  "parent": "numerical-optimization",
  "research": [
    "csp",
    "piezo"
  ],
  "keywords": [
    "Bayesian optimization",
    "Gaussian process",
    "expected improvement",
    "acquisition function"
  ],
  "purpose": "用高斯过程代理昂贵黑箱，再用采集函数选下一个评估点：适合评估代价高、可并行次数少的材料与分子筛选。",
  "prereq": {
    "intuitive": [
      "把优化写成“在候选集合上最大化未知目标”",
      "[[numerical-optimization]] 的局部与全局搜索对照"
    ],
    "full": [
      "[[probabilistic-modeling]] 中的高斯过程与后验预测",
      "期望与分位数的基本概念"
    ]
  },
  "status": "draft",
  "version": "0.1",
  "updated": "2026-12-03",
  "sources": [
    "jones-1998-ego",
    "rasmussen-2005-gpml",
    "shahriari-2016-bo"
  ],
  "origin": "工作提炼（2026-12-03）",
  "changelog": [
    {
      "version": "0.1",
      "date": "2026-12-03",
      "note": "初稿：高斯过程代理、采集函数与期望改进、材料筛选中的用法与常见坑；配图 1 张"
    }
  ]
}
```

## 直觉 {intuition}

有些目标函数每算一次都很贵：一次 DFT、一次晶体结构搜索、一次实验。这时不能靠密网格穷举，也不适合只沿局部梯度爬。

贝叶斯优化 (Bayesian optimization) 的做法是：

1. 用已经算过的点，建一个**概率代理模型**，通常是高斯过程 (Gaussian process, GP)，给出“任意候选点上目标大概是多少、有多不确定”；
2. 用**采集函数** (acquisition function) 在便宜的代理上挑下一个真正去评估的点：既想去均值高的地方“利用”，也想去不确定度大的地方“探索”。

循环“评估 → 更新代理 → 再选点”，用很少的昂贵评估去逼近全局好点 [@jones-1998-ego][@shahriari-2016-bo]。

![示意：上图为未知目标、已评估点与 GP 后验均值/不确定度；下图为采集函数，其峰对应下一评估点。](figs/bayesian-optimization-acquisition.svg)

| 符号 | 是什么 | 图里对应 |
| --- | --- | --- |
| $x$ | 候选（连续或离散编码后的设计变量） | 横轴 |
| $f(x)$ | 昂贵的真实目标（示意） | 上图灰色虚线 |
| $\mu(x),\sigma(x)$ | GP 后验均值与标准差 | 上图蓝线与浅蓝带 |
| $\alpha(x)$ | 采集函数 | 下图绿线 |
| 下一评估点 | $\arg\max_x \alpha(x)$ | 下图红色虚线 |

## 定义与关键公式 {math}

::: definition 高斯过程回归代理
在已观测集合 $\mathcal{D}=\{(x_i,y_i)\}_{i=1}^{n}$ 上，取零均值（或去趋势后的）GP 先验与协方差核 $k$。新点 $x$ 的后验是正态分布 [@rasmussen-2005-gpml]

$$y(x)\mid\mathcal{D}\sim\mathcal{N}\bigl(\mu(x),\sigma^{2}(x)\bigr),$$

其中

$$\mu(x)=k_{x}^{\mathsf T}(K+\eta^{2}I)^{-1}y,\qquad
\sigma^{2}(x)=k(x,x)-k_{x}^{\mathsf T}(K+\eta^{2}I)^{-1}k_{x}.$$

这里 $K_{ij}=k(x_i,x_j)$；$k_{x}$ 的分量是 $k(x,x_i)$；$y=(y_1,\dots,y_n)^{\mathsf T}$；$\eta^{2}$ 是观测噪声方差（无噪声时可取极小正数以保证数值稳定）。
:::

核 $k$ 编码“相近的 $x$ 应有相近的 $y$”。常用平方指数核或 Matérn 核；长度尺度等超参数由边缘似然确定 [@rasmussen-2005-gpml]。

::: definition 期望改进
记当前最好观测为 $y_{\mathrm{best}}=\max_i y_i$。下一评估带来的改进是 $I(x)=\max\bigl(y(x)-y_{\mathrm{best}},0\bigr)$。期望改进 (expected improvement, EI) 是 [@jones-1998-ego]

$$\alpha_{\mathrm{EI}}(x)=\mathbb{E}\bigl[I(x)\mid\mathcal{D}\bigr]
=\sigma(x)\bigl[z\,\Phi(z)+\phi(z)\bigr],\qquad
z=\frac{\mu(x)-y_{\mathrm{best}}}{\sigma(x)},$$

其中 $\Phi,\phi$ 是标准正态的累积分布与密度；约定 $\sigma(x)=0$ 时 $\alpha_{\mathrm{EI}}(x)=0$。下一评估点取 $\arg\max_x\alpha_{\mathrm{EI}}(x)$。
:::

EI 不是唯一选择。还有破纪录概率、上置信界、熵搜索等；它们在“更敢探索 / 更敢利用”上权重不同 [@shahriari-2016-bo]。批量或带约束的变体改变的是采集函数的形式，不是“代理 + 采集”的框架本身。

::: assumption 代理可学、评估可重复
贝叶斯优化默认：目标在设计空间上足够光滑（由核刻画），且同一 $x$ 重复评估噪声结构稳定。若标签被随机打乱仍几乎不影响选点，说明当前反馈对代理没有信息量，应先检查特征与标签，而不是继续加大评估次数。
:::

## 在本研究线里的样子 {mapping}

- **昂贵目标**：分子或晶体候选的压电相关评分、自由能窗口内的排序量、需要 DFT 才能得到的响应量，都可以看成黑箱 $f(x)$。
- **代理放在哪里**：代理可以建在连续描述符上，也可以建在离散分子图的嵌入上；关键是核或嵌入要反映“结构相近 → 性质相近”，否则采集函数会在错误的邻域里探索。
- **和局部优化的分工**：晶胞与原子坐标的弛豫仍用梯度法（见 [[numerical-optimization]]）；贝叶斯优化更适合**外层**的离散/昂贵筛选，而不是替代每一步力场最小化。
- **多保真**：若有便宜的低保真估计（力场、MLIP）和昂贵的高保真标签（DFT），可以把低保真量当作额外特征或层级 GP 的一层；只有当低保真排序与高保真相关时，这层才有信息量。

## 常见坑 {mapping}

- **把均值最大点当成下一点**：只看 $\mu(x)$ 会过度利用，早熟收敛；采集函数才显式权衡不确定度。
- **核长度尺度不匹配**：尺度过短，代理把空间割成孤立点；过长，则几乎处处相关，探索失去意义。
- **忽略噪声与可复现性**：若 $y$ 含不可控随机性（随机搜索种子、未收敛计算），却把 $\eta$ 设成 0，EI 会反复打在噪声尖峰上。
- **目标与决策不一致**：优化的是代理好算的代理指标，最后却用另一个量做接受准则，等于优化了错误的 $f$。
- **与生成模型的反馈混用**：贝叶斯优化要的是可校准的数值标签；把不可校准的文本偏好直接当 $y$，需要额外的偏好模型，不能默认 EI 公式仍成立。

## 检验自己 {mapping}

::: question 解释
为什么“后验均值最高的点”一般不是贝叶斯优化的下一步？缺了哪一类信息？
:::

::: question 推导
在 $\sigma(x)>0$ 时，从 $y(x)\sim\mathcal{N}(\mu,\sigma^{2})$ 出发，写出 $I(x)=\max(y-y_{\mathrm{best}},0)$ 的期望，并指出 $\Phi(z)$ 与 $\phi(z)$ 各自对应哪一部分贡献。
:::

::: question 迁移
若低保真分数与 DFT 目标几乎不相关，却把它当作多保真贝叶斯优化的便宜层，会出现什么失效模式？你如何用一小批成对数据先做门禁？
:::
