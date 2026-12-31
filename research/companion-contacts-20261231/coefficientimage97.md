# 将全部共轭横坐标看作一个射影点

## G6377a　去掉唯一极轴的假设

从本章开始重新取 G6368 的任意矩形型假想反例，允许 $R$ 一次和多个横极轴。只要求
$$
                K\subseteq F\subseteq L,\qquad
                         F\cap\mathbb C(x)=\mathbb C .
$$
把 $x$ 在 $F$ 上的首一最小多项式写成二元齐次式
$$
    \mathcal P(Z_0,Z_1)=Z_0^k+
                  \sum_{i=1}^k a_i Z_0^{k-i}Z_1^i .
$$
这里 $Z_0,Z_1$ 是形式自变量，不是 [G6300](../conjugate-traces-20261231/verticalresidue96.md) 的临界有理函数。用 $S_0=\mathbb C(a_1,\ldots,a_k)$ 表示系数生成的子域。设 $\mathcal Z$ 是射影点 $[1:a_1:\cdots:a_k]$ 的像闭包，故其函数域为 $S_0$。

## G6377b　像必为曲面

$x$ 在 $S_0$ 上代数。若 $\operatorname{trdeg} S_0\le1$，则 $S_0(x)$ 只能是 $\mathbb C(x)$ 的代数扩张。它含于 $\mathbb C(x,y)$，所以 $S_0\subseteq\mathbb C(x)$。与假设合用，所有系数都是常数，无法有超越根 $x$。故 $\mathcal Z$ 是曲面且 $F/S_0$ 有限。

$\mathcal Z$ 也可能落在真线性子空间里。以下都在实际像闭包上工作。不能预先把 $S_0$ 等同于 $F$。例如对固定一般 $x$，系数关于 $y$ 的有理映射是否双有理，仍是一个需要回答的问题。
