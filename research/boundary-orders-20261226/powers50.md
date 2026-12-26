# 原线像也适用，且所有参数极点单纯

## G2137a　不预设原线的截断

对 G2133 的第一行取 $x=b$，第二行取 $y=0$。用 $t=T$ 参数化原线，像记 $\Gamma_*$。仍假定 $w_D=1$。置
$$
                  b_0=e-ak>0.
$$
在 (2133a) 上这条线给 $\rho=t^{-1/a}$ 和
$$
              v=-\rho^{-e}Q(1/t)\sim-\beta t^{b_0/a}.
$$
利用 G2134a 对高次单项式的界，$S\sim c(-\beta)^{D_0}t^{d_0 F b_0}$。原线限制是本原的，故 $w_*=F b_0$ 是归一化次数。选相应标号的 $\lambda$ 使 $v/\lambda\to1$。由 (2134)
$$
                S(v(t)-V^0)\sim
                   -\frac{\epsilon a\beta}{eD_0}\,t^{-k}.
$$
因此 $\Gamma_*$ 也匹配轴像的截断，差严格晚于 $Y^{-N}$。同一截断的轴像共轭唯一，所以 $\Gamma_*\ne\Gamma_D$，并得
$$
                   \mathcal B(\Gamma_*,\Gamma_D)=k .
$$
这里无须假设 $F b_0\le h$。在极端一行，原线次数较大时尤其需要这一步。

## G2137b　每个单位根给一个实际解

此时 (2136) 的 $A_*=F(e-ak)+aFk=E$，$T/t$ 的首值遍历 $\mu_E$。用原线解将其首值归一为一。由 (2134) 所有解的 $\rho^e v$ 都以 $-\beta t^{-k}$ 开头，故有
$$
 \boxed{\quad
        T/t\longrightarrow\theta,\qquad
          t^k Z\longrightarrow\beta(\theta^{-k}-1),
                   \qquad \theta\in\mu_E .\quad}               \tag{2137}
$$
每个解的参数极点都单纯，$\theta=1$ 对应原线本身，其余为不同端点。对 $\theta^k=1$ 的其他解首系数抵消，$Z$ 的阶严格大于 $k$。不可能整支 $Z=0$，因为原线参数本原，一般点只给一个解。不同端点仍可能属于同一不可约普通分量。
