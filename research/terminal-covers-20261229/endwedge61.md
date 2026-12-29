# 换一个对数坐标得到严格矛盾

## G3551a　保留两个线性式的相对变化

记 $L=T/(T-1)$，$I=X T^d,\ R=Z(T-1)^d$，$\omega_U=dU/U$。用 $I+R=-1$ 和 $J=d(I+LR)$，可得
$$
 \begin{aligned}
  \omega_T\wedge\omega_R
      &=-\frac{I}{J}\omega_X\wedge\omega_Z,\\
  \omega_{T-1}\wedge\omega_J
      &=-d L(L-1)\frac{IR}{J^2}\omega_X\wedge\omega_Z .
 \end{aligned}
$$
第一式来自 $J\omega_T=-I\omega_X-R\omega_Z$。第二式中 $\omega_{T-1}=L\omega_T$，对 $J$ 微分时 $dL$ 的项外乘后消失，$I$ 与 $R$ 留下系数 $L-1$。这里前置整数 $d$ 表示次数。

## G3551b　第二次估计分母

$L(L-1)=T/(T-1)^2$ 有次数 $2k$。由 [G3464](../axis-20261229/logarea60.md) 的对数微分次数界与非零行列式，
$$
                \tau-(d-2)k-2e\le p+q-2 .
$$
上式左端应按真实的 $\deg R=\tau-dk$ 计算。由 G3550b 可直接在该左端代回等式，得
$$
 \begin{aligned}
 d\big(\tau-(d-2)k-2e\big)
   &=2M+(d-2)(2dH-dk-\tau)\\
   &\ge 2M+(d-2)(dk-\tau)\ge 2M .
 \end{aligned}
$$
而 $A,B\ge d$ 给出 $2M\ge d(p+q)$。矛盾对 $d=2$ 同样成立。此处甚至只需 $dk\ge\tau$，无须断定 $(d-1)k=\tau$。
