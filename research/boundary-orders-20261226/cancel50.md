# 一次相消后读出下一阶

## G2138a　用同一直线上的共轭给精确答案

沿用 G2137。设 $\theta\in\mu_E,\ \theta\ne1,\ \theta^k=1$，则 $\theta^{w_*}=1$。用 $S=u(t)$，在原线上取另一个参数 $t_\theta$，使
$$
         u(t_\theta)=S,\qquad t_\theta/t\to\theta .
$$
此标号唯一，且两支同属截断 $\psi$，因为 $w_*=\deg u/d_0$。令
$$
                b_\theta=-\deg_t\big[S(v(t_\theta)-v(t))\big].
$$
则 $\theta$ 所标的普通端点上
$$
                           \operatorname{ord} Z=b_\theta>k .   \tag{2138}
$$

先由 G2137a 将 $t$ 换成 $t_\theta$。唯一同截断的轴像共轭不变，且 $\theta^{-k}=1$，所以差在 $t^{-k}$ 的系数为零。差不能恒零，因为原线参数本原。为核对等号，在 $T=tH,\ Z=t^{-k}W$ 上考察 $U/S$。由 G2134a 对每个高次项的估计，$H$ 近 $\theta$、$W$ 近零时它解析趋于
$$
                   H^{w_*d_0}\big(1-H^k W/\beta\big)^{D_0}.
$$
这里代入 $v=\rho^{-e}(Z-Q(\rho^a))$ 即得。$H$ 导数在 $(\theta,0)$ 非零，故可在 $U=S$ 上用 $W$ 作参数。固定 $U$ 的微分为
$$
           S\,\frac{\partial V}{\partial W}
                       =\frac{\epsilon S t^{-k}}{T U_T},
$$
其中 $U_T$ 保持 $Z$ 固定。右侧除以 $t^{-k}$ 趋于非零数 $\epsilon/(w_* d_0)$。从 $W=0$ 的原线参数 $t_\theta$ 到 (2137) 给出的 $W=o(1)$ 积分，得到结论。

## G2138b　对角整数

定义 $b_\theta=k$ 于 $\theta\in\mu_{w_*}$ 且 $\theta^k\ne1$。由 G2137a，两原线高度之差在这时首项不消。把所有共轭代入 (2127a)，得
$$
     \mathcal B(\Gamma_*,\Gamma_*)=
           k(w_*-1)+
       \sum_{\theta\in\mu_{\gcd(E,k)}\setminus\{1\}}
                                    (b_\theta-k).
$$
因为 $\gcd(w_*,k)=\gcd(E,k)$。若 $(E,k)=1$，就完全不需要知道更低的展开项。
