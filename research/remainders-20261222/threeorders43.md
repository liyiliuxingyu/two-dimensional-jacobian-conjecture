# 不固定奇数次数的三层比较

## G1589a　代数命题

令 $p\ge3$ 为任意奇数，$N\ge2$。以下首式指关于 $T$ 的最高项。设
$$
 \begin{aligned}
       P&=T^pD(w)+\cdots,\quad Q=H(w)T^2+F(w)T+E(w),\\
       \deg D&=pN,\quad \deg H=2N,\quad D,H\ \text{首一},\\
       \deg F&<2N,\qquad E-F^2/(4H)=O(1)\quad(w\to\infty).
 \end{aligned}                                                 \tag{1589}
$$
各式都是复多项式。要求 $[P,Q]_{T,w}$ 关于 $T$ 的次数为 $p+1$，从 $T^{p+1}$ 到 $T^{p-2}$ 的四个系数均为常数。则有以下两种可能，允许平移 $w$。
1. $F=0$，$E$ 为常数。
2. $H=w^{2N}+a w,\ F=b w,\ E$ 为常数，$ab\ne0$，且 $2N-1\mid p$。

因此若 $[P,Q]_{T,w}=\lambda w+\Phi(T)$，$\lambda\ne0$ 且 $\deg\Phi=p+1$，则根本不存在 (1589) 中的多项式。若只要求行列式的前三项为常数、第四项关于 $w$ 至多一次，$N\ge4$ 时仍有
$$
                          \deg F\le N-1 .                      \tag{1589a}
$$
零多项式的次数取负无穷。以下分步证明，并将此命题用于一个两参数的首边族。

## G1589b　一定有一个负次系数

最高外积给
$$
              pD H'-2D'H=\Lambda\in\mathbb C^* .
$$
特别 $H$ 无重根。记 $Y=\sqrt H,\ U=[Y]_{\ge0,w}$，取首一根。由微分 $D H^{-p/2}$ 得
$$
                       D-H^{p/2}=O(w^{1-2N}).
$$
若 $H-U^2$ 为常数，则 $D$ 是 $(U^2+\text{常数})^{p/2}$ 的多项式部分，故为 $U$ 的多项式，$U'$ 将整除 $\Lambda$，矛盾。因此
$$
           Y=\sum_{j\le N} y_j w^j,\quad y_N=1,\qquad
             y_{-l}\ne0,\quad 1\le l<N,\quad
                        y_{-1}=\cdots=y_{1-l}=0 .             \tag{1589b}
$$
最后一串在 $l=1$ 时为空。平移 $w$ 不改变这个首个负下标。这里并未要求 $y_{-1}$ 一定非零。
