# 交叉式的非齐次项

## G4585a　一个给定的精确权

令 $\theta=Z\,d/dZ,\ T_0=1+\tau Z$，沿 [G4468](../digit-edges-20261230/cube73.md) 和 [G4480](../digit-edges-20261230/identity73.md) 写
$$
 \begin{aligned}
 W&=2T_0((\theta F)G-F(\theta G))+(u-v)ZFG,\\
 K&=(u-v)Z\big(2n+1+(u+v+2M\tau)Z\big),\\
 2T_0(\theta+C-1)W
   &+(u+v-2\tau(M+C))Z W=KFG .
 \end{aligned}
$$
有 $B^3\mid W$。设 $\sigma$ 为分母含 $\pi$ 的边权，故 $0<\sigma<1$。记
$$
 l=\nu(2n+1),\quad t=\nu(u+v+2M\tau),\qquad
                 \lambda=w(K)=\min(l+\sigma,t+2\sigma).
$$
两数有限时不同，因为 $\sigma$ 非整数。故 $I(K)$ 必是非零单项式，$W$ 也不恒零。

## G4585b　带任意减项的四重整除

给任意 Laurent 多项式 $L$，有
$$
       B^4\ \mid\ K F^2G-6T_0 W(\theta F-LF)
                         \quad\text{于 }\mathbb Q[Z,Z^{-1}] .
$$
确实将上段方程乘 $F$，含 $FW$ 的项已经够四重。其余为 $2T_0(F\theta W-3W\theta F)$。写 $F=Bf,\ W=B^3 w_1$，两项中涉及 $\theta B$ 的部分相消，即得。这里 $B(0)\ne0$，因而倒置 $Z$ 不损失共同根。
