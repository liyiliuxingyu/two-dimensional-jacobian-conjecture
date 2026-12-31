# 从上侧总数中扣去中心所有真组

## G6230a　包括辅助负项后才有恒等式

沿 G6229，每个实际负后继给一组，$m_g$ 为相应的 $L$ 或 $\mu_t$，$L_g=-J_t$。它的标记均在 $\nu$ 首次缺项，见 [G5473](../extra-meridians-20261231/negativesector85.md)、[G5474](../extra-meridians-20261231/forwardprefix85.md)。没有其他组在此首次缺项。分真组与仅含普通标记的组，分别记其 $L_g$ 总和为 $Z_\nu,Z_\nu^{\rm ord}$。

由 $\sum_{t=0}^v J_t=(s-v)W_0$，逐点将负项移到右边，得
$$
 \boxed{\quad
 \begin{aligned}
 C(\nu+)-Z_\nu={}& C_{\rm pass}+Z_\nu^{\rm ord}\\
 &+\sum_{\mathcal N_\nu}
       \left((s-v)W_0+\mathbf1_{\{L=0\}}\,W_0/f\right).
 \end{aligned}\quad}
$$
每一项都非负。空零方向没有标记，故不能把 $W_0/f$ 记入普通组。

## G6230b　与首面函数的比较

[G3017](../local-fibres-20261227/nodeorders56.md) 的每个首面部分有 $(s-v)W_0/\lambda$ 个未列出的普通单零，另在 $L=0$ 时有 $W_0/(f\lambda)$ 个填入的单零。每节点有 $p\lambda$ 个部分。恰好得到上式末行乘 $p$ 的总数。

这项核对不依赖普通单零在下一张盘中是否仍与某个负后继连通。等式先在父盘边计算所有活动片，再以整连通部分计算中心的活动片，差数在计数完成后才解释为各类来源。
