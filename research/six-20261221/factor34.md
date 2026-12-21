# 由一次因子产生的矛盾

## G827a　回到二次多项式

沿 G826，置
$$
       Z=z+\alpha,\qquad E=D-\beta/2,\qquad J=H+\gamma .
$$
代入 (826a) 得
$$
                  E^2-JZ=\delta+\beta^2/4-\alpha\gamma .
$$
在 $\mathbb C[s,z]/(Z)\simeq\mathbb C[s]$ 中，$E$ 的平方为常数，所以其本身为常数 $e$，允许为零。故存在次数二的多项式 $B_2$，满足
$$
             E=e+ZB_2,\quad J=2e B_2+Z B_2^2,\qquad
               \text{$B_2$ 的二次齐次部为 }L .
$$
第二式用整环中消去 $Z$。由 (826)，$U,V$ 均为 $B_2,Z$ 的多项式。

## G827b　行列式不能成立

在 $s,z$ 上，$\partial_s B_2$ 是非恒定一次式，因为 $L$ 中 $s^2$ 系数为 $a_1a_2\ne0$。它是 $(B_2,Z)$ 的雅可比，按链式法则整除 $C s^2$。所以 $\partial_s B_2=c s,\ c\ne0$，给出
$$
                B_2=c s^2/2+b(z),\qquad
                          U,V\in\mathbb C[s^2,z] .
$$
于是 $U_sV_z-U_zV_s$ 是 $s$ 的奇多项式，不能等于 $C s^2$。这排除 $(2,2,1)$。在最后一步没有把 $E$ 的常数余数假定为非零，也未使用一般双覆盖的分类。

连同 G821、G825，得到
$$
        \boxed{\quad B_t=5\quad\Longrightarrow\quad
                \text{只有 }(4,1)\text{ 仍待排除。}\quad}    \tag{827}
$$
结论依赖 G660、G716 以及 G786–788 的输入。它将上一卷的 G789–791 提升为五次参数下必经的多项式检验。
