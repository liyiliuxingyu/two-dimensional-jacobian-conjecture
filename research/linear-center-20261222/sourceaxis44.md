# 原直线上的两种次数

## G1640a　一个公共的换元

在 (1639) 中仿照 [G1514b](../traces-20261222/eleven42.md) 换元
$$
 \begin{aligned}
        t&=1/s,\qquad Z=a/s+c+d s+e s^2+w s^3 ,\\
        a&=-1/\gamma,\quad c=-b/\gamma,\quad
               d=-\kappa/(\gamma a),\quad e=\kappa c/(\gamma a^2).
 \end{aligned}                                                \tag{1640}
$$
代入 $Y=Z^3(1/s+\gamma Z+b+\kappa/Z)$，括号在 $s=0$ 处从三次开始，$Y(0,w)$ 为非退化一次式，$X(0,w)=0$。所以两目标没有负次幂。由 $3j-i\le n$，最高 $s$ 次数至多为 $n$。最高项须把 $Z$ 的每个因子都换成 $ws^3$，故 $[s^n]$ 在零消失。由 $dt\wedge dZ=-s\,ds\wedge dw$，
$$
        [P,Q]_{s,w}=\lambda(w s^4+e s^3+d s^2+c s+a).
$$
因此 $s$ 次数均满。按 (1636) 记各系数，原直线的归一化次数 $B_c$ 给 $\deg E=2B_c$。固定 $Z$，令 $s\to\infty$，此时 $w=-e/s+O(s^{-2})$，目标是 $t,Z$ 的多项式，故 $F(0)=eH'(0)$。分别缩放两个目标令 $D,H$ 首一，这条等式不变。

## G1640b　一个系数的范围

若所有单项式还满足 $j\le Nn$，则 $D,H$ 次数至多 $3N,2N$，$F$ 次数至多 $2N$。若另有 $4j-i\le3n$，则贡献给 $s^r$ 的项满足 $r\le3j-i\le3n-j$，所以 $[s^r]$ 的 $w$ 次数至多 $3n-r$。两种估计只在各自所需的支撑成立时使用。
