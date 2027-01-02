# 保留低重因子的首一反演

## G7409a　用较小目标的纵根

记 $m=vB$，取一般常数 $\lambda$，把 $G(x,y)-\lambda$ 的全部纵根记为 $y_i$。令
$$
 \bar y=\frac1m\sum_i y_i,\qquad
 S_0=-h^3\bar y,\qquad t=h^3y+S_0,\qquad t_i=h^3y_i+S_0 .
$$
均值是 $x$ 的有理函数。代入 $y=h^{-3}(t-S_0)$ 后的目标记为 $\widetilde G$。因为 $3\mu v-3m=-3v$，首一式为
$$
          \mathcal P=\left(\frac hN\right)^{3v}
                        (\widetilde G-\lambda)=\prod_i(t-t_i).
$$
在 $J$ 上 $\mathcal P$ 的系数不预设正则。

## G7409b　两个展开变量

令 $\theta^k=h/N$，取 $Z=\mathcal P^{1/m}$ 使其在 $t=\infty$ 的首项为 $t$。以相容的形式根 $Y=(\widetilde G-\lambda)^{1/m}$，有
$$
           Z=\theta Y,\qquad
           t=Z+\sum_{j\ge2}a_j Z^{1-j}.
$$
$a_j$ 在本卷为反演系数，参数 $a_0$ 仍只用于目标次数。因 $\sum t_i=0$，没有 $Z^0$ 项。比较 $\log(Z/t)$ 的逐次反演，$a_j$ 是归一化幂和的权 $j$ 多项式，特别属于 $\mathbb C(x)$。参见 [G7330](../root-jets-20270102/inversechange109.md)。将标量系数 $N$ 遗漏，会把后面低重根的阶数整个改变。
