# 单个结点能否实现

## G1020a　首式问题

给定正整数 $k_1,\ldots,k_r$，其中 $r\ge2$，置 $n=\sum_i k_i$。给定整数 $\ell>n$，记 $\theta=\ell/n$。现在只问是否存在多项式
$$
        F=\prod_{i=1}^r(z-\xi_i)^{k_i},\qquad
                  L'-\theta(F'/F)L=1,\quad \deg L=\ell,       \tag{1020}
$$
其中 $\xi_i$ 互异。另给 $D\mid\ell-1$，可要求 G1012 的 $D$ 次旋转对称。若 $D>1$，预先指定是否有一个零根及其重数，并把其余根分成若干个长度为 $D$ 的同重轨道。若此分组不可能，则所要的对称性也不可能。

取
$$
      H=\operatorname{lcm}_i\operatorname{den}(\theta k_i),
            \quad w_i=H(\theta k_i-1),\quad T=H(\ell-r).
$$
所有 $w_i$ 为正整数，和为 $T$。并且
$$
                    \gcd(w_1,\ldots,w_r,H)=1
$$
由 $H$ 的最小性可知。

## G1020b　判据

在上述分组存在的前提下，(1020) 有所要求的解当且仅当
$$
                    \boxed{\quad H(\ell-r)\ge\ell-1 .\quad}   \tag{1020a}
$$
结论包括 $D=1$。这里未指定根的位置，也未要求多个结点的解能拼成同一对正则函数。下一节先证必要性，再给出充分性使用的带权树定理及旋转商。
