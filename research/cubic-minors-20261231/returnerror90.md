# 先删去不属于底多项式的余项

## G5849a　一个只含 $S$ 的比较式

继续假设 $d=4e$。令 $R_0=A(S)$，取 G5844 的 $R=R_0+D$，置 $\epsilon=D/R_0$。它的次数 $v-4e$ 为负且不被 $e$ 整除。令
$$
 \phi_0=\frac{SA'(S)}{A(S)},\qquad
 \Delta_0=\frac{(e^2S^2+c_1S+c_0)S^2}{R_0}
                           \mathcal E(S,R_0,\phi_0).
$$
这里 $A'$ 对其自变量求导。由 G5847 的次数界，$\Delta_0\in\mathbb C((S^{-1}))$。不假设删去 $D$ 后仍有参数或多项式整除。因为 $\Delta$ 是常数，若差 $\Delta-\Delta_0$ 非零，则其在 $t$ 上的最高次数必被 $e$ 整除。

## G5849b　比较导数比

有精确公式
$$
         \phi-\phi_0=\frac{S}{S'}\frac{\epsilon'}{1+\epsilon}
             =(v/e-4)\epsilon+o(\epsilon).
$$
每个 $n\ge1$ 项的变化都是 $o(\epsilon)$。确实 $(1+\epsilon)^{-n}-1$ 与两种 $\phi$ 的幂之差都至少有 $\epsilon$ 的零阶，另有 G5847b 的严格负次数。该上界随 $n$ 趋向负无穷，故可逐项比较。第零项中带有 $s^{-1}$ 或更低次幂的系数同样只产生 $o(\epsilon)$ 的变化。
