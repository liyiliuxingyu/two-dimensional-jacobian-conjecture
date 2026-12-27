# 本原因子与单变量因子的乘积

## G1938a　逐行取系数

仍取 G1933 的 $c,d$。设 $\gcd(u,h)=1$。若 $p\mid j,\ q\nmid j$，且 G1937b 的 $V$ 非常数，则
$$
                        D_u C_j\notin P\mathbb Z[\mu_h].       \tag{1938}
$$
确实，$C_j=p\sum_z V(z)\beta^{jz}$。按 $\alpha$ 在 $\mathbb Z[\beta]$ 上的幂基展开 $D_u$，取两个 $x$ 行的差。由于 $Pu$ 模 $p$ 是单位，这些行只被重排。若乘积属于上式的理想，则任意行差 $H(z)=d(x,z)-d(x',z)$ 都满足
$$
   \left(\sum_z H(z)\beta^{Puz}\right)
                  \left(\sum_z V(z)\beta^{jz}\right)
                          \in P\mathbb Z[\beta].               \tag{1938a}
$$
这是先取各行与最后一行的差，再相减，且 $p$ 与 $P$ 互素。可选一个非常数的 $H$，否则 $D_u$ 为零。两和在特征零中都非零，因为 $q$ 为素数且两个下标模 $q$ 都非零。

## G1938b　两行的平移量相同

若 $U(x)=U(x')$，把这个共同常数加进 $V$ 得到 $V_0$。第二个和不变。$V_0$ 是 $c$ 的这一行，故 $|V_0|\le1$，且 $V_0 H$ 逐点为零。$|H|\le2$。按 (1934a)，(1938a) 左边的归一化范数至多
$$
   \frac{2q}{q-1}\sqrt{|\operatorname{supp}V_0|\,|\operatorname{supp}H|}
                                \le\frac{q^2}{q-1}<q+2\le P .
$$
这已经矛盾。
