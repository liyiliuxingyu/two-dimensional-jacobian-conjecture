# 用终式的相邻边重新读取全局指数

## G2932a　每条外端所见的权函数

回到 G2832。为避免与原 $X=x-c$ 混用，将该章的 $X$ 写成 $Z$，即 $x=c+Z^{-a}$，$y$ 为固定 Laurent 截断加上 $Z^{a+d_0}(\eta z+\beta')$。$d_0$ 为该端的 $V$ 极阶。外积为 $\gamma Z^{d_0-1}dZ\wedge dz$。在 $z=Z^r w$ 下取权，置
$$
     W(r)=\deg_r U/p,\qquad
           \tau(r)=\frac{d_0+r}{W(r)},\qquad D=pd_0/q .
$$
由 G2833、G2853，$r>D$ 时两目标极阶正比为 $p:q$，$\tau$ 严格递减，自 $S_*=p+q$ 趋于 $1/B$。记 $\Lambda$ 为 G2853 中 $c_\rho\ne0$ 的全体下标。

取任一 $r_*>D$ 处 $U$ 首式至少有两个不同根，称之为分裂位置。置 $W_*=W(r_*),\ \nu=\tau(r_*)$。按外积取首项得两目标共同底 $H$，首式是 $H^p,H^q$ 的常数倍。令 $M=\deg H$。实际相邻边 $r_1$ 必为分裂位置。因为 $D<r<r_1$ 上 $U$ 的首项为常数乘 $Z^{pW(r)}w^{pm}$，换边时再出现更高幂，故既有零根又有非零根。

## G2932b　要证明的结论

下面直接在 $Z,z$ 图证明
$$
 \nu\in\Lambda,\qquad H^\nu\notin\mathbb C(w),\qquad
       \rho\in\Lambda,\ \rho>\nu\Longrightarrow H^\rho\in\mathbb C(w).
                                                               \tag{2932}
$$
G1428 从 $y$ 底沿重根递推给出类似结论。本次改用取所有相位的乘积，尤其可以处理同一前缀经过多个移心后的相邻边。
