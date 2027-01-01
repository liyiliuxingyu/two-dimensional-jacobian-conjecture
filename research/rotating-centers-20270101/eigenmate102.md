# 同时把另一个目标坐标化为旋转特征

## G6771a　旋转产生的误差只在底上

因 $\sigma$ 在原平面分式域上将 $dw\wedge dT$ 乘以 $\zeta$，有
$$
               d(\sigma v-\zeta v)\wedge dz=0.
$$
由 G6770，$\sigma v-\zeta v=h(z)$。左边属于 $\mathbb C(T)[w]$。若右边有非恒定分母，取分母的任一有限根，$z(T,w)$ 在代数闭包上取到该值，分子不为零，矛盾。故 $h\in\mathbb C[z]$。

## G6771b　取平均迹不会带入分母

令 $u=v-h(z)/(1-\zeta)$，则
$$
       u\in\mathbb C[T,w],\quad
       du\wedge dz=dw\wedge dT,\qquad \sigma u=\zeta u .
$$
此平移唯一。它正是 [G6692](../quadratic-bases-20261231/centertrace101.md) 的去迹平移，因为 $\sigma$ 固定 $\mathbb C(T,z)$，迹保持不变而 $\zeta\ne1$。因此同一坐标 $u$ 也对 G6769 的全部旋转同时按斜率变换。$u$ 关于 $w-\beta$ 只含模 $e$ 为一的幂次，特别 $u(T,\beta(T))=0$。
