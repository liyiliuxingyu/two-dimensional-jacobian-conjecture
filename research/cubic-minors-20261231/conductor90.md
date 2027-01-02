# 导子给出准确等号

## G5810a　最大整闭包理想

对 $c\in K$，有
$$
 cB\subset R\quad\Longleftrightarrow\quad
 cR^\vee\subset B^\vee
 \quad\Longleftrightarrow\quad
 c/\Phi_X\in (T')^{-1}B .
$$
第一步把迹配对中的乘数移到另一侧，再用两次对偶。第二步用 $1\in R\subset B$ 及 G5809。因此
$$
                  (R:B)=\frac{\Phi_X}{T'}B\subset R .
$$
左边是包含在 $R$ 中的最大 $B$ 理想。特别地生成元本身是 $u$ 的多项式。这给 [G5758](../trace-interpolation-20261231/polarlagrange89.md) 的插值乘积，并同时说明对全体多项式乘子而言没有更大的允许理想。

## G5810b　整除条件的充分性

对 $h\in R$，若 $T'\mid h(x')^2$ 在 $B$ 中成立，则由 $\Phi_T T'=-\Phi_X x'$，
$$
                 h\Phi_T^2/\Phi_X
              =\frac{\Phi_X}{T'}\frac{h(x')^2}{T'}\in (R:B).
$$
故提升到 $A[X]$ 得 $h\Phi_T^2\in(\Phi,\Phi_X)$。反过来该整除只说明商落在 $R$，无权先断言它属于整个导子。单个商的充分条件和最大理想的等号涉及不同的量词。
