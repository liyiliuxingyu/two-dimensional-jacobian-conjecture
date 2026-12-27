# 端点数的最大公因数公式

## G2136a　开根后再除以商阶

在 G2135 的假设下，置
$$
                  E=eF,\qquad A_*=w+aF B_* .
$$
对 $\Gamma$ 的普通部分，按 (2133) 所指的 $x$ 极限取全部端点。第一行暂时保留原直线，第二行也保留 $y=0$ 直线。则
$$
 \boxed{\quad
      \#\{Q\}=\gcd(E,A_*),\qquad
      m_Q=\frac E{\gcd(E,A_*)},\qquad
      -\operatorname{ord}_Q T=\frac{A_*}{\gcd(E,A_*)}.
             \quad}                                           \tag{2136}
$$
并且 $\operatorname{ord}_Q(Z-Q_{\rm tr}(1/T))=B_*m_Q$。此处 $Q_{\rm tr}$ 指 (2133a) 的截断多项式，借下标与端点区分。

**证明。** 在分数幂域内取 $\lambda=\lambda_0 t^{w/(aF)}(1+o(1))$。将
$$
             \rho=t^{-A_* /(aE)}\sigma
$$
代入 (2134)、(2135)。$\rho^e\lambda$ 为 $t^{-B_*}$ 乘有界函数。除掉公因子，首方程为
$$
         \omega\sigma^e=c_2,\qquad
             c_2=\frac{e D_0 c_1}{\epsilon a\lambda_0}\ne0 .
$$
每个根单纯，G2134 给出每个首根的唯一解析提升。$aF$ 个 $\omega$ 给 $aE$ 个不同的 $\sigma$ 首值，即 $\sigma^{aE}=c_2^{aF}$。回到原平面 $T$ 的首系数是 $\sigma^{-a}$，恰给 $E$ 个不同值。相同首值的 $a$ 个解由
$$
              (\rho,v)\longmapsto(\theta\rho,\theta^{-e}v),
                  \qquad\theta^a=1
$$
互换，因为截断不变且 $\theta^{-e}\in\mu_{aF}$。由唯一性它们给同一实际解。故得到 $E$ 个不同的普通解，且 $Z\to0$。按 (2122) 此处总数恰为 $E$，没有其他端点。这里第一行中原线若出现，作为普通解已经包含在内。

## G2136b　端点与共轭根的区别

$T$ 的首系数是一个常数乘全体 $\mu_E$，首指数是 $A_*/E$。全部解由首系数区分，故绕 $t=\infty$ 一周的置换为乘 $\exp(\pm 2\pi\mathrm i A_*/E)$，每个轨道恰有 $E/\gcd(E,A_*)$ 个元素。一个轨道就是一个正规化端点，给出 (2136)。末一个阶数由 $\rho^e v$ 的首项非零得到。
