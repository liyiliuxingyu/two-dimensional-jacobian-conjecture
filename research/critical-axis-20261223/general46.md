# 让三进制进位个数无界增长

## G1777a　可核对的整数条件

在 G1771 中，若对 $r=1,2$ 分别能取 $u=u_r$ 满足
$$
 \begin{gathered}
 J_r+2r-1\le u\le e-2,\qquad
      70(e-u+J_r)\le 3^u,\qquad
      r3^u\le c-L/r_0 ,
 \end{gathered}                                                  \tag{1777}
$$
则 $\eta=1$。事实上 G1775 使 $k=e-u+J_r<e-2r+2$。由 (1772a) 有 $a_{rn}\ne0$，但 $rn=2c-r(3^u-1)$ 在 (1755) 的空缺中。两个选择分别排除 $h\ne1,3$ 与 $h=3$，不要求 $J_1,J_2$ 有一个为零。

## G1777b　一个统一的范围

若 $e\ge18,\ 3\nmid m,\ m<3^{\lfloor e/2\rfloor-6}$，取 $u=\lfloor e/2\rfloor-1$。由三进制加法，$K,J_1,J_2$ 都至多为 $\lfloor e/2\rfloor-4$。确实对每个二项式，相加的两个数分别小于 $3^{\lfloor e/2\rfloor-4}$。故 (1771) 成立，且 $J_r+2r-1\le u$。再有
$$
    70(e-u+J_r)\le70(e-3)\le3^u,\qquad
          r3^u\le 2\cdot3^u\le\sqrt{c/2}.
$$
第一行所需的指数下界由 $e=18,19$ 和步长二的归纳得到。最后一步用 $8\cdot3^{2u}\le3^e$。G1763b 的 $c-L>\sqrt{c/2}$ 仍成立，故满足 (1777)。特别取任何固定的正整数 $m$ 且 $3\nmid m$，当 $e$ 足够大时端点必须对称。

例如 $m=3^b-1$，$m-1$ 与 $6m$ 的三进加法在第 $2$ 到 $b-1$ 位都进位，故 $J_2$ 可随 $b$ 无界增长。
