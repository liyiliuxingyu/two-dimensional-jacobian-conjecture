# 两个函数决定所有单点极阶

## G3131a　第二个生成元

取 G3130b 的情形，置
$$
                    u=1/g,\qquad v=x/g^R .
$$
在 $C_z$ 上，$u$ 的唯一极点为 $P_\infty$，极阶三。$v$ 在 $P_\infty$ 的极阶为 $3R-m=n$，在 $E$ 上 $x$ 的极阶 $R$ 正好抵消，在其他各点均正则。因此两数 $3,n$ 生成的非负整数半群包含于点 $P_\infty$ 的 Weierstrass 半群。

因 $3\nmid n$，该数值半群每个模三类的最小元为 $0,n,2n$ 这三个数的一个。缺口数为 $\lfloor n/3\rfloor+\lfloor 2n/3\rfloor=n-1$。而点半群的缺口数恰为亏格 $n-1$，可将 Riemann–Roch 用于次数充分大的 $jP_\infty$ 后逐次取维数差。因此
$$
                       \mathcal H(P_\infty)=\langle 3,n\rangle .
                                                               \tag{3131}
$$
对任意 $e\ge0$，$L(eP_\infty)$ 有基
$$
              u^i v^j,\quad i\ge0,\quad 0\le j<3,\quad
                             3i+nj\le e .
$$
它们的极阶互异且正好穷尽所需数目。$n=1$ 时这也包括有理曲线。

## G3131b　对次数与接触系数的限制

由 G3103b，$d$ 是无缺口的极阶。又 $d\equiv -n\pmod3$，故
$$
                d=2n+3k,\qquad R=n+k+1,\qquad k\ge0 .         \tag{3131a}
$$
由 G3108 和 G3088，终式多项式 $C,D$ 的每个非零系数下标都属于 $\langle3,n\rangle$，因为各下标至多为 $m$。若 $n\ge2$，两者一次项都消失。若 $n\ge4$，二次项也消失。G3089b 只排除所有下标落在同一真倍数集内，不能单凭那一条排除这些缺口。
