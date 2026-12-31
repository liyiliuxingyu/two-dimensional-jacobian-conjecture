# 三阶附加条件与未决问题

## G5247a　改写成一元有理函数的留数

令 $P(W)$ 是 [G5063](../ramification-traces-20261230/primitiveeven80.md) 的 Laurent 多项式，$D(W)=P(W)-P(1)$。在 G5246 令 $y=0$，有界支和 $c_k y^k$ 都消失。同尺度方程成为 $D(W)=\lambda v$，其中 $\lambda$ 为非零常数。由 $B_i(0)=0$，选中簇在该方程下的 $k$ 次幂和，常数和前面三个非常数系数都为零。故
$$
 \sum_{\alpha\in J}\alpha^k=0,\qquad
 \sum_{\alpha\in\operatorname{supp}J}
      \operatorname{Res}_{W=\alpha}
       \frac{W^{k-1}\,dW}{D(W)^i}=0\qquad(i=1,2,3).
$$
确实绕每个选中首根取小圆，幂和为 $W^kD'/(D-\lambda v)$ 的总围道积分除以 $2\pi\mathrm i$。展开取 $v^i$ 后，分部积分得上式留数和乘 $k\lambda^i/i$。五重根只取一个小圆，常数幂和则按五份计。这里 $1\le k\le\min(3z,s-1)$。

## G5247b　先检查能否排除真子集

在 $z<j-1$ 时，[G5157](../outer-cycles-20261230/shortproduct81.md) 中的额外指数 $4s-\mu$ 已落入原空缺内。互补因子的空缺不能照搬。可检验上述留数是否足以约束单根的选择，并另行处理多个中心与外侧循环。G5245 至本章属待复核的条件推导。

一般情形仍须审查 [G5097](../outer-cycles-20261230/exactdisc81.md)、[G5115](../outer-cycles-20261230/unionheight81.md) 的局部长度与全局计数。没有证明所有反例都归入本卷的二次模型，也没有构造满足 G5205 的输入。
