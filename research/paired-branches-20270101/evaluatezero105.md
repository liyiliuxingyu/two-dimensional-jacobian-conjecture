# 不同有限值组的联合评价

## G7064a　不需要各组的常数相同

令 $0<t\le u$，取真低次子空间
$$
          W_t=\{P\in\mathcal V_t:\deg_y P<tB\}.
$$
取有限个不同的零高度轨道构成集合 $\mathcal A$，它们可以位于不同底值。写 $b_O=m_O/s_O$。对每个 $O$，在代表中心取 $P$ 的零阶剩余。由 G7055 及 G7060，这个多项式关于 $Y^{s_O}$ 的次数严格小于 $t b_O$。故每个轨道的评价值至多提供 $\lceil t b_O\rceil$ 维。

记
$$
      N_F(t)=\deg\left\lfloor(t/v)D_G\right\rfloor .
$$
若 $u\sum_{\mathcal A}b_O>N_F(t)$，联合评价在 $W_t$ 上单射。确实核中多项式在一般 $F$ 纤维的至少 $u\sum b_O$ 个不同点上取零。除子次数保证其限制为零，纵次严格小于 $uB$ 又保证它本身为零。

## G7064b　进一步使用取整

因此
$$
          \dim W_t\le\sum_{O\in\mathcal A}\lceil t b_O\rceil .
$$
按 G7046，在一个正轨道 $d,z,s$ 上，置 $\eta=1$ 当 $s>1$ 且 $s\mid v$，其余取零。对 $N_F(t)$ 的贡献精确为
$$
                 \frac{ud-\eta}{s}\lfloor tz\rfloor
                             +\eta\lfloor tz/s\rfloor .
$$
这对非整数 $t$ 也保留长轨道的取整损失。若只用较弱的 $N_F(t)\le tuL$，选取条件变成 $\sum b_O>tL$。
