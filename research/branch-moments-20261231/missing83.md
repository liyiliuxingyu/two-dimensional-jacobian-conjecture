# 不含外侧支的假设

## G5255a　两个连续奇次系数

设一个分量完全不取外侧支。保留 $I,J$ 表示它的近支和单根支。由 [G5078](../ramification-traces-20261230/evensimpletrace80.md)、[G5126](../outer-cycles-20261230/nearagain81.md)，$w$ 的迹在 $b^{3-4z}, b^{1-4z}$ 两处的奇系数来自
$$
    2\lambda_0 b^{-1}w_0^{1-z}
       \left(\sum_{\alpha\in J}\alpha+\sum_{r\in I}(1-r)
                - b^{-2}\sum_{r\in I}\gamma_r\right),
$$
$$
    \lambda_0=-2A_0\beta/(Na),\qquad
                       \gamma_r=(r^2+5r+4)/(12c).
$$
这只用 $z\ge1$ 和单中心。特别地，非中心解的误差为 $O(b^{4-20z-5})$，有界解在用 $T_0=(G(w_0)/a)^{1/N}$ 替换后不贡献这两次。$T_0$ 取首项同 $w_0$。

## G5255b　若有同尺度支则须全取

两个次数均为负数。先消去括号中常数项，再得到 $\sum_{r\in I}\gamma_r=0$。由 [G4991](../shift-relations-20261230/closechanges79.md)，三个修正非零且和为零，故 $I$ 为空或全取。假设 $L$ 在有理数域不可约，G5254 给出 $J$ 为空或全取，和 $I$ 同步。

两者都空时，此分量仅有有界支。正则函数 $w$ 在完备正规化上没有极点，故为常数。由 [G5071](../ramification-traces-20261230/boundedroots80.md)，其值 $\alpha$ 满足 $A(\alpha)\ne0$。该直线上 $V$ 的次数二，而 $V^\circ(b)$ 在 $\Gamma$ 正规化上的次数为 $4N$，与映射次数的乘法矛盾。因此只能同取。
