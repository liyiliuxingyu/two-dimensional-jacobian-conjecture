# 不要求一个截断只给一个高度

## G2140a　保留轴像的全部共轭

仍取 (2133a)，现在允许 $w_D>1$。取任一匹配 $\Gamma$，要求首个截断以后严格晚于 $Y^{-N}$，如 G2135b。对 $S=u(t)$，在同一截断下写轴像的 $w_D$ 个不同高度 $V_j^0$。定义
$$
             B_j=-\deg_t[S(v(t)-V_j^0)] .
$$
若二者相同则记为 $\infty$。其余全为正有理数，由 G2128 及 $w_D\le h$。固定高度下的图标号仍是某个 $\mu_{aF}$ 陪集。对每个有限 $B_j$，(2134) 给出 $E=eF$ 个解，且
$$
       -\frac{\operatorname{ord} T}{m_Q}
                    =\frac{w/w_D+aF B_j}{E},\qquad
       \frac{\operatorname{ord}(Z-Q_{\rm tr}(1/T))}{m_Q}=B_j . \tag{2140}
$$
确实 $\lambda$ 的首指数现在为 $w/(aF w_D)$，积 $\rho^e\lambda$ 以 $t^{-B_j}$ 起首。其余同 G2136a。不同高度所得的解不重合，因同一实际点的提升只相差 $\mu_a$ 作用，解所在的图标号在 $\rho=0$ 延拓到同一个轴像高度。若有 $B_j=\infty$，它只占 $E$ 次厚轴。由 $\mathcal L=Ew_D$ 和 G2122，计数已满。

## G2140b　先让高度返回自身

令 $\ell=w_D/\gcd(w_D,w)$。参数 $t$ 绕行一周将这 $w_D$ 个高度按步长 $w$ 轮换，故每条轨道长度为 $\ell$。这是 $u$ 绕行 $d_0w$ 周而轴像参数在无穷处给 $d_0w_D$ 次全轮换的结果。$B_j$ 在每条轨道上相同，且 $\ell B_j\in\mathbb Z$。对一条有限的轨道令
$$
          A_j=\ell(w/w_D+aF B_j),\qquad g_j=\gcd(E,A_j).
$$
先绕行 $\ell$ 周，再按同一高度内的 $T$ 首系数作 G2136b 的计数。得到 $g_j$ 个端点，每处 $t$ 极阶 $\ell E/g_j$，$T$ 极阶 $A_j/g_j$。相同 $B_j$ 的不同轨道须分开计数。

对全部普通端点，$T$ 极阶之和为
$$
            w+aF\mathcal B(\Gamma,\Gamma_D)
                                  -\mathbf1_{\Gamma=\Gamma_D}.
$$
这里 $\sum_{B_j<\infty} B_j=\mathcal B(\Gamma,\Gamma_D)$，由 (2127a) 得到。同像时扣除 $w/w_D=1$。
