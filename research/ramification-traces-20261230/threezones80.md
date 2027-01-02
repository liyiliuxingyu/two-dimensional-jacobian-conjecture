# 异支交数的三个区间

## G5022a　用共轭积判断所在区间

取不同的本原像支 $B$，写作 $x=s^r,\ y=Y(s)$，置 $\ell=\operatorname{ord}_sY$，零级数的阶取 $+\infty$。用 G5019 的目标坐标。$A$ 的首一方程代入 $B$ 后，按 $s$ 的分数幂可分解为
$$
           \prod_{\xi^m=1}\big(Y(s)-f(s^r,\xi s^{r/m})\big).
$$
各个被减项的次数为 $rn/m$，首系数 $w_* C\xi$ 两两不同，因此
$$
 \begin{array}{c|c}
 \text{条件}& I\\ \hline
 \ell<rn/m&m\ell\\
 \ell>rn/m&rn\\
 \ell=rn/m,\ \text{首项无相消}&rn\\
 \ell=rn/m,\ \text{首项有相消}&rn+h
 \end{array}
$$
最后一行只有一个相消因子，该因子在提出 $s^\ell$ 后阶为 $h>0$，因 $B\ne A$，故 $h$ 有限。

## G5022b　两个整除条件

若 $I<rn$，有 $m\mid I$。若 $I>rn$，则 $\ell=rn/m$ 为整数，故 $m\mid r$。没有假设两像支的切线不同，也没有将较晚的首次相异项截去。

在 $I=rn$ 时需合并两个情况。即使初式有零根，也要把它作为一个局部解追踪。否则会对 $Y\equiv0$ 或接触阶很高的情形多算一张分歧片。
