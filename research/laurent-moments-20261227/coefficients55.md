# 每个终式的全部内部留数都由同一列常数给出

## G2857a　对一个余式取常数项

在 G2856 的同一开段，对任一 $\epsilon_j=1$，提取
$$
      [s^0 w^{-1}]\, T_\zeta\, U^{-\nu_j/p}\frac{U_w}{U}.
$$
这个系数为零。按 $s$ 权一、$w$ 权 $\delta$，$T_\zeta$ 的权严格小于 $\sigma(L+m\delta)$，而其余因子权分别为 $-\nu_j(L+m\delta)$ 及 $-\delta$。总权严格小于 $-\delta$。

将 $T_\zeta$ 的 $UV$ 项代入。所得系数正是 $I_j$，因为 $s$ 的外部幂为 $E-\nu_j L=j$。其余各项中，若 $\nu\ne\nu_j$，则
$$
            U^{(\nu-\nu_j)/p}\frac{U_w}{U}
                 =\frac p{\nu-\nu_j}\partial_w U^{(\nu-\nu_j)/p}
$$
不含 $w^{-1}$ 项，即使有分数幂也成立。$\nu=\nu_j$ 时，$[s^0 w^{-1}]U_w/U=N$。

## G2857b　共同相位公式

因此在每个终式上有同一个 $\zeta^n=1$，使全部额外指标同时满足
$$
       \boxed{\quad I_j=N\,c_{\nu_j}\zeta^{B\nu_j}
          \quad\text{若 }B\nu_j\in\mathbb Z,\qquad
          I_j=0\quad\text{否则}.\quad}                         \tag{2857}
$$
不同终式允许不同相位。$U$ 的首一化只用源系数，原来目标的相位没有被逐项更改。公式解释了为何局部可以独立指定的大量参数，回到同一平面后不能再独立选择。
