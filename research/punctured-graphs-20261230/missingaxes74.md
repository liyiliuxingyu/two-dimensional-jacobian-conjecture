# 不假定外积正则商为常数

## G4563a　共同补线迫使一个交换坐标有极

假如 $\mathcal D$ 中有一条补线 $D$，则 $S,T$ 至少一个沿 $D$ 有极。否则它们给出 $D$ 的局部离散赋值环到 $\mathcal W$ 的态射，再复合到 $Z$。它和本来的态射在一般点相同，由分离性在闭点也相同，违反 $D$ 与 $\mathcal W$ 不交。

必要时交换 $D$ 和 $\iota D$，可设 $S$ 有 $s>0$ 阶极，且 $T$ 的极阶不超过 $s$。因 $D$ 及其像都为补线，$\eta$ 和 $\iota^*\eta$ 的阶都至少一。若 $D$ 逐点固定，它们的阶都至少二。后一个断言因为普通线不能逐点固定，见 [G3943](../volume-form-20261230/fixed66.md)，真轴还要加上 $l_i\ge1$。

## G4563b　从微分本身取阶

设 $\Omega$ 沿 $D$ 的阶为 $\epsilon=0$ 或 $1$。有 $\operatorname{ord}_D\eta\ge1+\epsilon$。由 G4561、$e=1$ 及 $\operatorname{ord}_D(T-S)\ge-s$，
$$
                  \operatorname{ord}_D w\ge1-s .
$$
又由 $\partial_T w=c S^4$，
$$
       \operatorname{ord}_D(dS\wedge dw)
             =-4s+\epsilon-\operatorname{ord}_D(T-S)
             \ \le\ -3s+\epsilon .
$$
另一方面，对两个函数的外积，至多法向导数降低一阶，故此阶至少 $-s+(1-s)-1=-2s$。当 $\epsilon=0$ 立刻矛盾。固定情形尚须排查 $s=1$。
