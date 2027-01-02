# 不靠局部开根的全局延拓求次数

## G7253a　只对一个系数反演

令 $w=\tau^{-rf}$，$M=rfugE$、$A=rf(d-1)$ 均为正整数。取 $\xi=(F/c_F)^{-1/M}$，则 $\xi=\tau L^{-ug/M}(1+O(\tau))$。在有理函数系数域上，$\xi L^{ug/M}$ 的逆展开是以它自身为首项的整幂级数，故 $[\xi^{M-A}]G$ 属于
$$
                          L^{ug(M-A)/M}\mathbb C(Y) .
$$
对 $dF\wedge dG$ 比较 $\xi^{-A-1}d\xi\wedge dY$，如 [G7138](../graded-sections-20270101/directnode106.md)、[G7139](../graded-sections-20270101/formalone106.md)，此系数作为 $Y$ 的函数，其导数为非零常数乘 $L^{-ugA/M}$。因为 $ugA/M=(d-1)/E$，乘适当常数后再乘 $L^{(d-1)/E}$，得到一个有理函数 $R$ 满足
$$
               R'-\frac{d-1}{E}\frac{L'}{L}R=1 .
$$
该推导在 $M-A$ 为零或负数时也适用。根只在代数函数域中为比较这一项临时选取。

## G7253b　整数次数

有限极点的最低幂系数乘上负整数减非负有理数，不可能消失，故 $R$ 为多项式。$L$ 的每个不同根都是 $R$ 的零点，且 $\mu_a(d-1)\ne E$，否则常数项不合。因至少有两个不同根，比较最高次幂得到
$$
         \ell=\deg R=\frac{D(d-1)}{E}\in\mathbb Z,\qquad
                  \ell\ge\#\{a\}\ge2 .
$$
这在局部质量已除以 $g$ 的坐标下重证 [G7142](../graded-sections-20270101/multipliers106.md)。$u g$ 与 $v g$ 不一定互素，论证只使用已给出的两首式。
