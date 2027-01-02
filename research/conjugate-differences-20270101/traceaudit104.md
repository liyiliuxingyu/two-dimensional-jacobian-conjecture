# 从全部根复核中间域的迹

## G6928a　改变底域的记法

取 $F,G\in\mathbb C[x,y]$，$F_xG_y-F_yG_x=c\in\mathbb C^\times$，令 $N=\deg_y F>1,\ M=\deg_y G>0$，$K=\mathbb C(x)$。把 $F$ 的值写为独立变量 $t$，在 $K(t)$ 上考虑 $F(x,Y)-t$。这是次数 $N$ 的既约可分方程，因为在 $K[Y,t]$ 中关于 $t$ 首一次且关于 $Y$ 本原。以下取分裂域 $\Omega$，根记为 $y_i$，并记 $g_i=G(x,y_i)$。

固定一根 $y_0$。域 $K(t,y_0)$ 与 $K(y)$ 通过 $t=F$ 识别。任意 $K(t)\subseteq E\subsetneq K(t,y_0)$ 都含 $F$，据 [G6903](../simple-directions-20270101/polynomialfield103.md)，$E=K(T(y_0))$，$T$ 首一且 $F=A(T)$，$r=\deg T>1$。此结论允许 $E=K(t)$。

## G6928b　不需要扩张正规

在 $\Omega$ 中取 $T(y_i)=T(y_0)$ 的全部指标为 $D$。这一集合恰有 $r$ 个元素。每个根给一次固定 $E$ 的嵌入，因 $T(Y)-T(y_0)$ 的次数就是扩张次数。该集合在保持 $E$ 逐点不变的群下传递，但不必在整个分裂域群下保持。

归一平均 $r^{-1}\sum_{i\in D}g_i$ 属于 $E$，且对 $K[y_0]$ 整。后一点用 $T$ 首一及 $g_i$ 为多项式。正是这一步允许在证明平均值仅依赖 $t$ 后排除其有限分母。
