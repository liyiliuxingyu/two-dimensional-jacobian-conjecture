# 回到不限特殊分量条数的曲面

## G593a　切换假设和记号

本章起不再假设三次伴随或 $C=1$。回到[第二十八卷 G546–551](../vertical-20261220/chart28.md) 的情形 I，即 $[F:\mathbb C(U,H)]=2<q$ 且关系最高部只有一个二次因子。记 $m=2a+1\ge3,\ b=mr,\ qb=2p+r$。这里 $b$ 恢复表示次数。$w=H-\beta$，$\mathcal Z$ 为中间正规化，$\omega=dU\wedge dV$。在 $w\ne0$ 的开集用 $w,Y$ 为坐标，
$$
       L_0 U=wY^2-2\zeta Y-F_1(\beta+w),\qquad
       V\in\mathbb C[w,Y],\quad L_0\ne0 .
$$
真分歧轴 $D_i$ 及 $w=0$ 的各分量 $E_j$ 都是仿射直线，同一类中的曲线两两不交。沿用 $K_i=\deg(w|_{D_i})>0,\ e_i=\lambda_i+1$ 及 $k_j=\operatorname{ord}_{E_j}w$。由 [G547](../vertical-20261220/axes28.md) 与 [G550](../vertical-20261220/allocation28.md)，
$$
          \sum_i\lambda_i K_i=mr+1,\qquad
                       W_{E_j}>0\quad\text{对每个 }j .
$$
特别每条 $E_j$ 都遇到某条 $D_i$。不限定两类曲线中任一类的条数。

## G593b　行列式最高项与低次项无关

记 $\omega=J\,dw\wedge dY$。则
$$
 \deg_Y V=b,\qquad [Y^b]V\propto w^{ar},\qquad
                    [Y^{b+1}]J\propto w^{ar},\quad \deg_Y J=b+1 .
                                                               \tag{593}
$$
此处 $\propto$ 指相差非零常数。第一式来自 $[F:\mathbb C(w,V)]=b$。独立核对第二式。将第二十七卷的不可约关系中 $H$ 平移为 $w$，系数 $[V^2]\mathcal P$ 为非零常数乘 $w^r$，$[U^b]\mathcal P$ 为非零常数。线性项 $U^iV$ 要求 $qi+p\le qb$。若 $2i>b$，则 $q(2i-b)\le r$，单靠这条界未必足够。但把关系代入 $w,Y$ 后，$Y$ 次数严格高于 $2b$ 的最高项只能来自唯一一个最大的 $i$，故 $2i\le b$。

写 $I=[Y^b]V$。若 $b$ 为奇数，比较 $2b$ 次项立即得 $I^2\propto w^{b-r}$。若 $b$ 为偶数，$[U^{b/2}V]\mathcal P$ 关于 $w$ 的次数至多 $r/2$。将同一次项除以常数乘 $w^b$，得
$$
        Z_1^2+C(w)w^{-r/2} Z_1+c_1=0,\quad
        Z_1=I/w^{ar},\quad c_1\ne0,\quad\deg C\le r/2 .
$$
所以 $Z_1$ 是 Laurent 环中的单位。它若为非零次单项式，则 $Z_1+c_1/Z_1$ 含正次幂，矛盾。这就同时证明两种情形。最后取行列式，最高系数为 $(b I-2w I')/L_0=r I/L_0$。
