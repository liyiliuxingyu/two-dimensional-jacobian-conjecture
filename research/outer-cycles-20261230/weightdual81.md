# 完全交对偶的特征标

## G5092a　差商行列式的权

用 [G1962](../slice-differences-20261226/pairing48.md) 的两坐标差商矩阵，第一列除以两份 $z$ 的差，第二列除以两份 $v$ 的差。两个分子都是不变元，故行列式 $\Delta$ 在同时作用下的权为
$$
                             c=e-1\pmod j .
$$
由该章，对偶到 $B$ 的同构为 $\Theta(u)=(1\otimes u)\Delta$。令 $\beta=\Theta^{-1}(1)$。则 $(a,b)\mapsto\beta(ab)$ 完美。若 $u$ 只读权 $\ell$，则 $\Theta(u)$ 属于权 $c-\ell$。分解 $\beta$ 并用 $\Theta$ 的单射性可知，$\beta$ 只读权 $c$。因此 $B_\ell$ 与 $B_{c-\ell}$ 完美配对。

## G5092b　只在轴块上取对偶

在一般纤维中两个块正交。用 $\beta$ 在 $M$ 上的限制配对。对 $H_{c-\ell}$ 取整值对偶，所得恰为
$$
    H_{c-\ell}^{\sharp}
       =\{x\in M_\ell:(x,0)\in B\}\subset H_\ell .
$$
事实上 $x$ 在 $H_{c-\ell}$ 上配对整值，等同于 $(x,0)$ 在 $B_{c-\ell}$ 上配对整值。由完美性即得。投影到普通块满射给
$$
                    \ell_O(H_\ell/H_{c-\ell}^{\sharp})
                       =\tau_\ell .
$$
所以在 $H_\ell,H_{c-\ell}$ 两组基上配对矩阵的行列式阶为 $-\tau_\ell$。无需假设商图下方的局部环也是完全交。
