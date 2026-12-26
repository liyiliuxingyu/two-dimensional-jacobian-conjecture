# 判别式的另一个最高面

## G692a　对第二个小根作扰动

仍在 G686 的假设下。对
$$
                 \Delta=A^2-4BC=B^2(V-V^\iota)^2
$$
改用可取负值的权 $(1,-\delta)$。断言
$$
 \begin{aligned}
   \max_{[u^iw^k]\Delta\ne0}(i-\delta k)&=2b-2r\delta,\\
               [u^{2b-\delta}w^{2r-1}]\Delta&\ne0 .           \tag{692}
 \end{aligned}
$$

在 (690) 中取 $H=W U^{-\delta}$，把右端的方程改为
$$
           g_a z+\Gamma_{2,m}z^2=W .
$$
对一般 $W$，它有两个不同非零单根 $z_1,z_2$。其和为非零常数，积为 $-W/\Gamma_{2,m}$。两根都可提升，得到
$$
                   V_i\sim z_i^{-2r} U^{b+r\delta}.
$$
两首系数不同，否则根之比为常数，两根之和为非零常数使两根各自为常数，与根积矛盾。这是实际二次方程的两根，故
$$
 U^{-2b+2r\delta}\Delta(U,WU^{-\delta})
       \longrightarrow
          B_0^2 W^{4r}(z_1^{-2r}-z_2^{-2r})^2
             =B_0^2\Gamma_{2,m}^{4r}(z_1^{2r}-z_2^{2r})^2 .
                                                               \tag{692a}
$$
由于 $W$ 一般，不能有更高权的项。这里使用的是 $V$ 的两份不同首系数，在固定 $H$ 的图上该首系数恰会抵消。

## G692b　最高面的末项

置 $S=z_1+z_2,\ P_*=z_1 z_2$，考虑
$$
           L_i=\frac{z_1^i-z_2^i}{z_1-z_2},
           \quad L_1=1,\quad L_2=S,\quad
                     L_{i+1}=S L_i-P_* L_{i-1}.
$$
由递推或二项式，
$$
 L_{2r}=\sum_{\ell=0}^{r-1}(-1)^\ell
           \binom{2r-1-\ell}{\ell} P_*^\ell S^{2r-1-2\ell}.
$$
所以 $L_{2r}$ 对 $P_*$ 的最高系数是 $(-1)^{r-1}rS\ne0$。将 (692a) 的平方差写成 $(S^2-4P_*)L_{2r}^2$，得到 $W$ 次数恰为 $2r-1$。它对应的 $U$ 次数正好是 $2b-2r\delta+(2r-1)\delta=2b-\delta$，证明 (692)。
