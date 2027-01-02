# 不必为复根选择素数上的嵌入

## G4439a　反设有共同因子

设 $R_u,R_{u'}$ 有共同复根，则在 $\mathbb Q[T]$ 中生成的理想不是单位理想。记非零有限维代数
$$
                 \mathcal B=\mathbb Q[T]/(R_u,R_{u'}).
$$
$T$ 在此可逆，因 $r_0=1$。对 $\lambda\in\mathbb Q$，以 $F^\lambda$ 表示由有穷个权至少 $\lambda$ 的项 $aT^k$ 的和在 $\mathcal B$ 中所成的加法子群，允许 $k\in\mathbb Z$。权为 $\nu(a)-kD/P$，故
$$
                F^\lambda F^\mu\subset F^{\lambda+\mu}.
$$
乘任意单项式会精确平移这一过滤，因为其逆的权相反。记属于 $F^\lambda$ 为 $O_\lambda$。此记号只表示代数过滤，不涉及渐近估计。

## G4439b　正权不能含一

由 G4435 至 G4436，$R_u$ 常数项和最高次项权均为零，其他项权非负。用最高项向下降次或用常数项消负幂，均不会降低权。因此每个 $F^\lambda$ 中的元素可用次数 $0,\ldots,M-1$ 且各项权至少 $\lambda$ 的多项式表示。

取 $\mathbb Q$ 线性泛函 $\ell$ 满足 $\ell(1)=1$。有限多个 $\ell(T^k)$ 的非零值的赋值有共同下界，所以 $\ell(F^\lambda)$ 在 $\lambda$ 足够大时只含阶严格为正的数及零。若 $1\in F^\delta,\ \delta>0$，取幂得 $1\in F^{n\delta}$ 对每个 $n$ 成立，矛盾。故正权层不含一。
