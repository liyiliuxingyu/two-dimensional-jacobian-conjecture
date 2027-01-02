# 固定顶点时保留一个重二纤维

## G6711a　把二次式本身开方

现在令 $A=b$ 恒定。改用 $\rho^2=C$，$Y=\rho(w-\beta)$，于是 $z=b+Y^2$。在 $\mathcal E=\mathbb C(T,\rho)$ 上，$u$ 是 $Y$ 的奇有理函数。令 $M=2Yu$，则
$$
            M\in\mathcal E(z),\qquad
            dM\wedge dY=du\wedge dz=\rho^{-1}dY\wedge dT.
$$
固定 $Y$ 得 $\partial_T M=-1/\rho$。故 $M=H+G(z)$，其中 $H\in\mathcal E,\ H'=-1/\rho$，$G\in\mathbb C(z)$。可取一般常数 $z_*$，令 $H=M(z_*)$，再用导数的常数域。

## G6711b　先不假定开方在原域内

把 $Y,H$ 作为两个独立变量，代入
$$
                z=b+Y^2,\qquad u=(H+G(z))/(2Y).
$$
那么 $U,V$ 先属于 $\mathbb C(Y)[H]$。又在 $\mathcal E[Y]$ 中它们正则，因为 $w=\beta+Y/\rho$。若某系数在有限 $Y_0$ 带极，乘最小的清极幂后取剩余，会得非零多项式作用在 $H$ 上等于零。$H'\ne0$ 给矛盾。故 $U,V\in\mathbb C[Y,H]$ 且 $dU\wedge dV=dH\wedge dY$。此处还没有证明 $Y,H$ 都属于 $J$。
