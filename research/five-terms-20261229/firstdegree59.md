# 第一类的两个最高次项和一个二倍次数上界

## G3364a　三个首项的比

现在取第一类 (3360)。按需交换 $A_0,A_1$，使中央方向的负向面为 $A_0,CW^k,DW^n$。另外两项严格在投影弦下。上边界只有一段，所以在源上取总次数，原关系要达到至少两个最大值，只能使这三项同为最高。记共同次数为 $M_0$。置
$$
                 L=M_0-\deg J=\deg R_3=\deg R_4 .
$$
$L>\deg R_2>0$，由 G3361a。记在源上 $Z_i$ 的首项为 $\bar Z_i$，则
$$
  \bar Z_0+\bar Z_3+\bar Z_4=0,\qquad k\bar Z_3+n\bar Z_4=0 .
$$
所以首项比为 $(n-k):(-n):k$。置 $g_*=\gcd(k,n)$。由 G3335b，
$$
        (n-k)u_0-n u_3+k u_4=\pm g_* (e,-d,0).             \tag{3364}
$$
故 $F_P^*=\sum_i (u_i)_1 Z_i$ 的次数恰为 $M_0$，取首项时第一坐标组合非零。这里 $(u_i)_1$ 是 $P$ 的指数。另有 $J_2=\sum k_i^2 Z_i$ 次数恰为 $M_0$，因为 $-n k^2+k n^2\ne0$。

## G3364b　对数微分的最高次项

用源导子 $\mathcal D=P\,\partial_P$。有
$$
 \begin{aligned}
       \mathcal D w/w&=-F_P^*/J,\\
       \mathcal D J/J&=\sum_i (u_i)_1 k_i R_i
                         -(J_2/J)(F_P^*/J).
 \end{aligned}
$$
第一式右边次数为 $L$。第二式第一项次数至多 $L$，乘积项次数恰为 $2L$。故 $\mathcal D J/J$ 次数为 $2L$。另一方面，对任何非零有理函数 $\phi$，只要 $\mathcal D\phi\ne0$，就有
$$
                    \deg(\mathcal D\phi/\phi)\le p+q-2
$$
由 $\partial_P\phi=[\phi,Q]/[P,Q]$ 的分子分母求导直接得出。于是
$$
                          2L\le p+q-2 .                     \tag{3364a}
$$
这里 $J$ 允许有分母。若用未经除以 $\phi$ 的多项式导数估计，不能直接套到它上面。
