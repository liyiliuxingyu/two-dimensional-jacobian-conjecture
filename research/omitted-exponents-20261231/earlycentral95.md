# 早停组恰好用尽父盘

## G6219a　原层组的选择

随 [G470](../widths-20261220/together25.md)、[G6176](../residual-sheets-20261231/allmarkers94.md)，记组的整数为 $L_g,m_g$。称在实际小盘有分歧的组为真组，即至少一个标记是横截指数大于一的轴。每个这样的组在其每一份截断的小盘上全部活动。由 [G468](../widths-20261220/slice25.md) 的相位传递，每个连通部分都有该轴上的点，[G469](../widths-20261220/residue25.md) 将整个部分剪成同次数的盘覆盖。盘基本群在部分的片上传递，含分歧则次数大于一。

令 $\mathcal Z$ 为原层所有恰好以第 $j$ 层为完整正幂部分的真组。此处按整条相位轨道登记，每组只登记一次。所有其他组对 G6218 的同心小盘不贡献活动片，组外余片也不贡献。故
$$
                    \boxed{\ \sum_{g\in\mathcal Z} L_g
                                         = b k a=b a_j^+ .\ }
$$
并且 [G6190](../residual-sheets-20261231/lastorbit94.md) 的选中组恰为 $\mathcal Z$。这一等式比仅用 $L_g\le b k a$ 逐组估计强。

## G6219b　独立计算右边的必要性

$\gamma>1/B$ 时，由 [G5473](../extra-meridians-20261231/negativesector85.md)、[G5474](../extra-meridians-20261231/forwardprefix85.md)、[G5477](../extra-meridians-20261231/withoutbase85.md)，左边只来自高重根处在 $\nu=\gamma$ 的负后继。$\gamma=1/B$ 时，左边只来自低重根。两种情况下长边极轴都保留更多项。

右边由大盘内的全部经线定义。为避免用同一批组反复计算，下面在源的一般纤维上按 $\Omega$ 的中间尺度截取带边界曲面，不用下层决定边界的条数。
