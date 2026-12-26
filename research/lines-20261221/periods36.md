# 不动端点与移动端点

## G938a　沿三条截面作差

令 $H$ 为 $U,V$ 的任意常系数多项式，取一形式 $\alpha=F(U,V)dV$，$F_U=H/\kappa$。于是
$$
           d\alpha=W^{-m-1}H(W,Q)(Q^2-a^2)^m\,dW\wedge dQ .
$$
这里 $H(W,Q)$ 表示代入结果。在任意两条有理截面 $q_i(W)$ 上有
$$
   \left.\alpha\right|_{q_2}-\left.\alpha\right|_{q_1}
    =d\left(\int_{q_1}^{q_2}\alpha_Q\,dQ\right)
     -W^{-m-1}\int_{q_1}^{q_2}H(W,Q)(Q^2-a^2)^m\,dQ\ dW .     \tag{938}
$$
这里 $\alpha_Q$ 表示 $dQ$ 项的系数。直接用两端求导公式即可证明，两处积分只取 $Q$ 多项式的原函数差。

在 $q=\pm a$，由 G937a，$\alpha$ 的限制为多项式一形式。在 $q=h$ 时它在无穷处正则。于是在 (938) 取无穷处留数，得
$$
  \boxed{\quad [W^m]\int_{q_1}^{q_2}H(W,Q)(Q^2-a^2)^m\,dQ=0,
       \qquad q_1,q_2\in\{-a,a,h\} .\quad}                   \tag{938a}
$$
系数在 $W=\infty$ 读取，不在 $h$ 的有限极点读取。

## G938b　两个最低次条件

先取 $H=1,\ q_2=h$，再取 $H=U$ 及两固定端点。由奇次项积分为零和二次矩比 $a^2/(2m+3)$ 得
$$
 \begin{aligned}
 \mathcal B&=[W^m]\sum_{i=0}^m\binom mi(-z)^{m-i}
                                      \frac{h^{2i+1}}{2i+1}=0,\\
 \mathcal C&=[W^m](P h^2+z P/(2m+3))=0 .
 \end{aligned}                                                 \tag{938b}
$$
二者按 G936 的权分别为 $m+1,m+4$。
