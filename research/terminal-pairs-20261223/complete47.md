# 任意模数的逆元和

## G1894a　所需的分析引理

写 $e_q(x)=\exp(2\pi\mathrm i x/q)$。此处 $q$ 为一般正整数模数，横线表示模 $q$ 的乘法逆元，星号表示只取可逆剩余类。对单位 $a$ 和 $q\le X\le Cq$，$C$ 固定，将证明
$$
        \sum_{n\le X}^{*}\Lambda(n)e_q(a\bar n)=o(q)
                       \qquad(q\to\infty),                    \tag{1894}
$$
其中 $\Lambda$ 是 von Mangoldt 函数。估计对所给的 $a,X$ 一致。方法可对照 [Korolev 在 Sbornik Mathematics 209 (2018) 的论文](https://doi.org/10.1070/SM8939) 第二、三节。该文第一节定理写的是 $X\le q$。为明晰新的区间，以下将四阶矩、双线性和以及截断证明列出。

以下 $q^{o(1)}$ 可随步骤改变，容许任何固定次幂的对数和除数函数。事实上对任意固定 $\epsilon>0$，足够大素数 $p$ 满足 $j+1\le2^j\le p^{j\epsilon}$，其余有限多个素数各自带一个常数即可。故除数个数 $\tau(q)\ll_\epsilon q^\epsilon$，且 $q/\varphi(q)\le2^{\omega(q)}\le\tau(q)$。

## G1894b　先只求完全和的非平凡界

置 $K(a,b)=\sum_{x\bmod q}^{*}e_q(a\bar x+b x)$。对任意 $b$ 且 $(a,q)=1$ 有
$$
                       |K(a,b)|\le q^{3/4+o(1)} .             \tag{1894a}
$$
下面用四次平均得到这个弱于平方根界的估计，以便不额外要求模数无平方因子。
