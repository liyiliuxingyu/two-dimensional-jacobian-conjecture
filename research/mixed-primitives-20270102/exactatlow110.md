# 所有正的整数特征在低重根正则

## G7443a　微分与原函数

由 [G7438](circlederiv110.md) 和 [G7442](residueineq110.md)，对全部 $l\ge1$、全部 $a\in J$，
$$
        \operatorname{ord}_a(N^l a_{lk+1})\ge0,\qquad
               \operatorname{ord}_a(\omega_{lk+1}/dx)\ge0 .
$$
恒零的系数按无限阶理解。此时 $\theta^{1-j}$ 本已属于 $\mathbb C(x)$，[G7412](mixedform110.md) 的原函数取平凡特征即可得到有理原函数。在低重根处若有极点，求导将使极阶增加一，与正则性矛盾。

尤其 $l=1$ 时，[G7417](cancelpair110.md) 的 $W/h^3$ 在所有低重根正则。又 $W$ 在其他有限点正则。故
$$
                  Q\in\mathbb C[x],\qquad 0\le\deg Q\le D+1 .
$$
最左边用到了 $Q$ 在每个高重根的值都不为零。

## G7443b　只靠这一项得到的整数界

于是 $D\ge-1$，即 $T\le R+k$。当 $D=-1$ 时 $Q$ 为非零常数。若 $D=0$，它为次数至多一的多项式。上述结论对低重根的个数和各轨道的分裂方式都没有附加限制。

这里没有断言 $\omega_k$ 的原函数也在低重根正则。相应幂为 $(k-1)/(3vk)$，[G7439](lowmasses110.md) 的 $n_i$ 一般不再是整数，部分分式论证无法直接沿用。
