# 只插值两个常数就足够

## G7283a　有限底值所需的近似阶

设 $c=c_i$，$\tau=x-c$。G7281 的正中心 $b$ 在 $z$ 坐标变为 $b_z=h^3(b-\overline y)$，在此正则，且因 $r=1$ 其幂次全是整数。原尺度满足
$$
           \rho=1+S/u=2+v/u,\qquad
                 \beta=3-\rho=1-v/u\in(0,1).
$$
故 $z=b_z+\tau^\beta Y$ 是同一正盘，单位因子可吸收到自由变量中。此盘上 $F,G$ 的极指数分别为 $1,v/u$。取唯一次数不超过一的多项式 $z_*(x)$，在两根分别取 $b_z(c_i)$。其差 $z_*-b_z$ 的零阶至少一，已足以进入每个正盘。

## G7283b　沿截面计算三个有理函数

暂记 $\widetilde F(x,z)=F(x,\overline y+h^{-3}z)$，$\widetilde G$ 同理。沿 $z=z_*(x)$，$\widetilde G$ 在两根的整数极阶至多 $v/u<1$，故无极，在无穷也无极，其他底值直接正则，因而是常数。$\widetilde F$ 在两根都至多简单极。对正盘展开关于 $Y$ 求导再除以 $\tau^\beta$，得 $\widetilde G_z$ 沿截面极阶至多 $v/u+\beta=1$。因此有多项式 $A_1,B_1$ 使
$$
        \widetilde F(x,z_*)=A_1/h,\qquad
        \widetilde G(x,z_*)=\text{常数},\qquad
        \widetilde G_z(x,z_*)=B_1/h .
$$
末式只用有限极点控制，不需要在无穷规定 $B_1$ 的次数。
