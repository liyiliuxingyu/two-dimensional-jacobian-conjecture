# 三个自由方向在同一极点的头两项

## G2392a　一处统一的局部坐标

仍取 $B(\beta)=0,\ A'(\beta)\ne0$。在 $\mathscr T$ 的完备正规化上取它上方任一点。由 G2386，$y B^m$ 是 $A^{b/s_0}$ 的 $i/s_0$ 次根，在该点是单位。单位的根在局部幂级数域中分裂，故这里 $B$ 是局部参数。可改取参数 $u$ 使
$$
                   y=u^{-m},\qquad B=\gamma u+O(u^2),
                                  \quad \gamma\ne0 .
$$
由 (2390) 的递推，$T$ 的三阶系数都在这里正则，因为 $1/y$ 正则且 $\Delta(\beta)\ne0$。因此 $b_*,d_0,a_*,e_0,g_*,h_*$ 都是 $O(u^{-m})$。

## G2392b　齐次方向给出相同的一次项

令 $f_1=b_*, f_2=a_*, f_3=h_*$，只在本节这样记。由 G2389 的核向量及 (2390)，
$$
     \frac{f_j}{y}=
      \frac{A' B V_j(0)-B'A U_j(0)}{\Delta}
                -y^{-j}\frac{A' V_j-B' U_j}{\Delta}.
$$
第二、三阶取该阶新参数的系数即可，较早各层与该参数无关。因 $qU_j(0)-pV_j(0)=1$，第一项为 $U_j(0)/p-A'B/(p\Delta)$。故
$$
         f_j/y=\alpha_j+\omega u+O(u^2),\qquad
     \alpha_j=U_j(0)/p,\quad
            \omega=-\frac{A'(\beta)\gamma}{p\Delta(\beta)}\ne0 .
                                                               \tag{2392}
$$
所以每个 $f_j$ 的极阶为 $m$ 或 $m-1$。此处 $m=dn+2\ge3$，因而 $1/a_*,1/h_*$ 至少有二阶零。
