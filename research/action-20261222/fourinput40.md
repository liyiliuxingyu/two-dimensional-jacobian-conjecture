# 四个高重底值的三个必要条件

## G1314a　固定原点的幂关系

本章独立于 G1254–1313，回到 [G905](../single-20261221/many35.md) 的同时分拆。由 [G1215](../critical-20261221/between39.md) 剩下 $u=2$，$M=2,4$。先取 $M=4$。令 $k=2c-1$，$s=k-2>0$，两数均奇。由 [G1216](../critical-20261221/constant39.md) 可将一次分母的根选作原点。记四个不同的非零根为 $b_i$，$F(t)=\prod_i(t-b_i)$。由 [G912](../single-20261221/affine35.md) 有
$$
                        F'(b_i)^k b_i^s=\theta\ne0           \tag{1314}
$$
与 $i$ 无关。由 [G909](../single-20261221/equations35.md) 的零次式，存在多项式 $K$ 使
$$
                   FK'-\tfrac s2 F'K=1 .                    \tag{1314a}
$$

## G1314b　插值条件回到原图

第三个条件来自 [G1219](../critical-20261221/roots39.md)。取 $x_i=\lambda/b_i$，$\lambda\ne0$，$f(x)=\prod(x-x_i)$。直接作积和取对数导数得
$$
   f'(x_i)=\frac{-\lambda^3 F'(b_i)}{b_i^2\prod b_j},
   \qquad \lambda\,\frac{f''(x_i)}{f'(x_i)}
                 =6b_i-b_i^2\frac{F''(b_i)}{F'(b_i)} .
$$
由 (1219b) 第一式和 $\sum b_i^2/F'(b_i)=0$ 得
$$
                  \sum_i\frac{b_i^3 F''(b_i)}{2F'(b_i)^2}=0 .
                                                               \tag{1314b}
$$
未使用第二个插值和的值。下文证明三个条件不相容，对所有奇数 $k>2$ 同时成立。
