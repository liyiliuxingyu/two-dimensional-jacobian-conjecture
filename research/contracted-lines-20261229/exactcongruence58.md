# 不改变根指数的全部整数差

## G3316a　一个恰好成立的同余条件

记 $\Gamma_0=\{(a,b):(a,b,0)\in\Gamma\}$。因第三坐标的像为 $r\mathbb Z$，在 (3315) 中先按第三坐标取商，得 $[\mathbb Z^2:\Gamma_0]=m$。取 G3315 的投影群，其全部元素恰为 $(\zeta^d,\zeta^e)$，其中 $\zeta^m=1$。故 $\Gamma_0$ 包含于 $da+eb\equiv0\bmod m$ 的解格。因 $\gcd(d,e)=1$，后者指数也是 $m$，所以
$$
     \boxed{\Gamma_0=\{(a,b): da+eb\equiv0\bmod m\},
                         \qquad(e,-d,0)\in\Gamma .}           \tag{3316}
$$
若取 $(a_0,b_0,r)\in\Gamma$，则 $(a,b,j)\in\Gamma$ 当且仅当 $r\mid j$ 且
$$
                 da+eb\equiv(j/r)(da_0+eb_0)\pmod m .
$$
此处用整数线性组合，不保证原支撑中有两项的指数差本身就是 $(e,-d,0)$。

## G3316b　根指数的公因数

将 $F$ 写为 $F_0(s,z,W^r)$，则 $F_0$ 关于末变量在 $K$ 上不可约，否则代回复合即分解 $F$。所以 $[K(w^r):K]=n/r$。由 G3202b，$w^r\notin K$。再由 G3310b，
$$
                               n/r\ge3 .
$$
特别最小方程有公共根指数时，约去此公因数仍须留下至少三次。以上限制与方程的项数无关，也不依赖 G3263 的分类。
