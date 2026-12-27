# 固定 H 时极轴坐标的强制形式

## G657a　在有限横向参数上检验

在 G655b 的每个端令 $x=U$。把相应的首项统一写为
$$
                 V\sim C x^b z^{-\rho},\qquad
                \omega\sim C' x^b z^{-\rho-1}dx\wedge dz .
$$
各行的 $b$ 取相应因子的次数。
$$
 \begin{array}{c|c|c|c}
           & z & \rho & H\text{ 作为 }z\text{ 的函数}\\ \hline
 (653a)& H-\beta&r&\beta+z\\
 (653b)& H-\beta'&-1&\beta'+z\\
 (654b)&\pm\sqrt{L(H)}-P_0&2r&\beta_0+(z+P_0)^2/\kappa
 \end{array}                                                  \tag{657}
$$
末行可在 $U^{-1/2}$ 开根域工作，首系数域为 $\mathbb C(z)$，因为 $Z$ 的首项已给出 $\pm\sqrt{L(H)}$，其余项按二次方程递推得到。前两行首系数域是 $\mathbb C(H)$。因此 $t-\gamma\sim x^{-M}T(z)$，$T$ 有理，$M$ 为正整数或半整数。

在任一非零有限 $a$，取 G656a 的测试函数 $U,\ H-H(a)$，后者指 $H$ 减去表中相应常数。横向零阶允许为二。由 $S=b+1>1$，$T$ 无零点或极点，故 $T\propto z^\nu$，$\nu\in\mathbb Z$。

## G657b　成对测试两个目标

用 G656b，其中 $R=M$。$H$ 的最高 $z$ 次项要求 $E=(b+1)\nu-M\rho>0$。$U,V$ 的首项又分别要求
$$
                \nu/E,\quad (b\nu-M\rho)/E
                     \in\mathbb Z_{\ge0}.
$$
两数之和为一。如果 $\rho>0$，则 $\nu=0$ 不可能，故 $b\nu=M\rho$。如果 $\rho=-1$，则 $b\nu+M>0$，故 $\nu=0$。所得首项为
$$
 t-\gamma\sim C U^{-M}
    \begin{cases}
        (H-\beta)^{M/m},& (653a),\\
        1,&(653b),\\
        (\pm\sqrt{L(H)}-P_0)^{2M/m},&(654b).
    \end{cases}                                               \tag{657a}
$$
显示的指数都是整数。最后一行的两种符号来自同一个有理函数，$M,\gamma$ 因而相同。若 $j$ 奇，开根旋转还要求 $2M/m$ 与 $2M$ 奇偶相同，此时 $P_0=0$。
