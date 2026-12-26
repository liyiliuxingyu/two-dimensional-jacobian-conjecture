# 正奇次项与二次精度

## G167d　排除中间赋值

沿用 [G167c](eta12.md) 的尺度、假设与字母。可以加强为
$$
             a>1,\qquad m\ge1,\qquad
             \operatorname{supp}\bar B\subset 3+8\mathbb Z.
$$
另外 $\overline{S/2}$ 只能为零或 $\bar B(1+\bar B)$。下文的整除和次数比较都在剩余域的普通多项式环中。

记 $Z=\theta B-3B$，则 G167c 给出 $\nu(Z)>1$。因 $a\ge m>1/2$，有 $\nu(r)=h+2a>2$，而 $X$ 的正偶部也有赋值至少 $2s-\nu(\eta)\ge1+2a>2$。故在 [式 (160a)](../abel-20261215/general11.md) 中只需代入 $Q=1+B$ 作为 $X$。以下等式模赋值严格大于二的项。令
$$
     L=3S-Q\theta S,\quad
     L_0=3C-\theta C-B\theta H,\quad
     L_1=3H-\theta H-B\theta C ,
$$
下标零、一分别为偶、奇部。则 $\nu(L_1)\ge m+1$，且
$$
\begin{aligned}
 F&\equiv QL+Q^3 Z-2\delta wQ^2-3S^2+\delta wS,\\
 F_1+B F_0
 &\equiv 2B L_0+(1+B^2)L_1+(1+6B^2+B^4)Z-2\delta w(1+3B^2)\\
 &\qquad -6CH-3B(C^2+H^2)+\delta w(C+BH).
\end{aligned}                                                       \tag{167e}
$$
第一行舍去的 $2S\theta S,-2QS Z$ 均有赋值严格大于二。

若 $m\le1$，则按第一行在赋值 $m$ 的层有 $C_*=\bar B H_*$，其中星号表示该层的约化，故 $H_*\ne0$，且 $\nu(L_0),\nu(C+BH)>m$。若 $m<1$，在第二行只有含 $Z$ 项和 $-3B(C^2+H^2)$ 可能有赋值不超过 $2m$。后二次项在此层非零，故 $\nu(Z)=2m$。取与 $H_*$ 相应的归一因子的平方将 $Z$ 化为 $Z_*$，在余式中约去 $1+\bar B^2$ 得
$$
             (1+\bar B^2)Z_*=\bar B H_*^2.
$$
由于 $2m<2$，$Z_*$ 只含下标 $1\bmod4$ 的项。右边下标也全为 $1\bmod4$。但左边 $\bar B^2 Z_*$ 非零且下标全为 $3\bmod4$，矛盾。故 $m\ge1$。

## G167e　精度二的剩余多项式

由 (167e) 第二行，$\nu(Z)\ge2$。写
$$
     H'=\overline{H/2}=H_1'+H_3',\qquad
     \overline{C/2}=\bar B H',\qquad
     d=\overline{\delta/2},\qquad Z'=\overline{Z/4}.
$$
这里及本节余下的下标表示模四的幂次类。$\overline{L_1/4}=H_1'+\bar B^2 H_3'$，因为 $(3-\theta)H/4$ 选出第一类，而 $\theta C/4$ 选出 $\overline{C/2}$ 的第二类 $\bar B H_3'$。将 (167e) 第二行除四后约化，注意 $\nu(L_0),\nu(C+BH)>1$，再约去 $1+\bar B^2$，得
$$
     (1+\bar B^2)Z'=H_1'+\bar B^2H_3'+dw+\bar B(H')^2.           \tag{167f}
$$
右边只含下标 $1\bmod4$，所以 $Z_3'=\bar B^2 Z_1'$。但 $Z_3'$ 的支集包含于 $\bar B$ 的支集，因为这些下标的 $(i-3)/4$ 是整数。因此若 $Z_1'\ne0$，右边的次数严格大于 $\deg\bar B$，矛盾。于是 $Z'=0$，$\bar B$ 的每一个非零下标均为 $3\bmod8$。

若 $\deg H'>\deg\bar B$，则 (167f) 右边最后一项有唯一最高次，故 $\deg H'\le\deg\bar B$。因 $\deg\bar B\equiv3\bmod4$，$H_1'+dw$ 的次数严格较低，又被 $\bar B$ 整除，故 $H_1'=dw$。代回剩下
$$
                  (H_3')^2+\bar B H_3'=d^2w^2.
$$
左边被 $w^6$ 整除，故 $d=0$，即 $a>1$。且 $H_3'$ 不是零便为 $\bar B$，即得前述 $S$ 的两个可能。故若存在解，必有某个 $i\equiv3\bmod8$ 满足 $\nu(e_i)<\nu(\eta)-i(h+1)$。这里尚不能排除有这样负赋值系数的分支。
