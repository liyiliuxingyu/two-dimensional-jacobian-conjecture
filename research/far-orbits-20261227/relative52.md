# 即使加入增长的单位根仍有次数下界

## G2360a　消去行列式的分母

令 $h=d_*(2d_*-1)$。G2359 中的 $V$ 是若干个有理共轭的整系数多项式值，总次数至多 $\ell h$。由 G2356，$B^{\ell h}V^l$ 是代数整数。由 G2359b，$V^l/\ell^{d_* l}$ 在倒置 $B$ 后整。因此
$$
                        Z=\frac{B^{\ell h}V^l}{\ell^{d_* l}}
$$
是非零代数整数，因 $\ell\nmid B$。可用 $B$ 的充分高次与 $\ell^{d_*l}$ 的整数线性组合为一来核对此步。

对每个嵌入，G2352 和行列式的列长度界给
$$
      |\sigma V|\le (2d_*)^{d_*} r^{L\ell h/l} .
$$
将各点排成行，按列使用 Hadamard 不等式。第 $j$ 次幂列的长度至多 $\sqrt{2d_*}r^{L\ell j/l}$，而 $0+1+\cdots+(2d_*-1)=h$。$Z$ 至少有一个共轭的模不小于一，且 $B\le r^L$，故
$$
       \left(\frac{\ell}{2d_*}\right)^{d_*l}
                               \le r^{2L\ell h}.              \tag{2360}
$$

## G2360b　提取域次数

由 $\ell>4d_*$、$l\ge r$ 及 G2357，
$$
          r\le 2L\ell(2d_*-1)\log_2 r
                           \le C d_*(d_*+\log r)\log r .
$$
当 $r$ 充分大时，$d_*<\log r$ 将给 $r\le2C(\log r)^3$，不可能。因此存在正常数 $c_0$ 使
$$
 \boxed{\quad
    [\mathbb Q(\zeta_m,c):\mathbb Q(\zeta_m)]
              \ge c_0\sqrt{r/\log r}
                     \qquad (m\le r^{A_0}).\quad}           \tag{2360a}
$$
这一步没有把相对极小多项式的系数当成有理整数。先取素次幂再比较分圆自同构，正是为了得到 G2359b 的整除。
