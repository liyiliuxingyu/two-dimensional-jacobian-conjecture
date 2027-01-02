# 在固定第一坐标下积分

## G3848a　末端圆柱上的一致首项

在 [G630](../discriminant-20261220/criterion30.md) 的正规面 $Z_0$ 上，倒置 $S$ 后用 $S,f$。设 $T=1/S$。有
$$
 \begin{aligned}
 W&=fD(f)^2T^2+\beta D(f)T, & WQ&=fD(f)T+\beta ,\\
 U&=f+2(WQ)B_2(W)+F(W), & B_2&=(B-B(0))/W .
 \end{aligned}
$$
故 $U=f+c_2+O(T)$，$c_2=2\beta B_2(0)+F(0)$。在有界 $f$ 处能以 $u=U,T$ 作局部坐标，包括 $T=0$。

由 (623a)、(3831b)，令 $C=B_0(0,0)$，则
$$
         \left.\partial_S H\right|_u
            =\frac{J D(f)}{S^2\partial_f U}
            =C S^{e-1}(1+O(T)).
$$
确实 $J D(f)$ 可合并后取值，不必先在 $D(f)=0$ 处分除。$H$ 在这张图属于 $\mathbb C[S,S^{-1},f]$，按 $T$ 故只有有限主部。由 $e\ge1$ 得
$$
                      H=(C/e)S^e(1+O(T)) .                  \tag{3848}
$$
展开在任意有界 $f$ 上一致。

## G3848b　唯一的短端

在 (3847) 上，若 $B(0)\ne0$，则 $W=0$ 上有一点 $Q$ 有限，另一点 $Q$ 为一阶极点。若 $B(0)=0$，则只有一点，$W$ 二阶零，$Q$ 仍为一阶极点。当 $Q$ 发散时 $WQ\to\beta,\ f\to u-c_2$。一般 $u$ 下 $D(u-c_2)\ne0$，故 $S$ 有一阶极点，由 (3848) 得 $H$ 极阶为 $e$。
