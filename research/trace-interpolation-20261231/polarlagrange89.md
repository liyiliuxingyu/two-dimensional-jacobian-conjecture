# 用共轭直接证明整除

## G5758a　一个落在原坐标环的乘积

记 $R=\mathbb C[T(u),x(u)]\subseteq\mathbb C[u]$。对任意多项式 $p(u)$ 有
$$
               p(u)\,\frac{\Phi_X(x(u),T(u))}{T'(u)}\in R .
$$
事实上取 $T(u_i)=t$ 的全部一般根，记 $x_i=x(u_i)$。考虑
$$
   \sum_i\frac{p(u_i)}{T'(u_i)}
                 \frac{\Phi(X,t)}{X-x_i} .
$$
末一商的每个系数是 $x_i,t$ 的多项式。任意 $\sum_i q(u_i,t)/T'(u_i)$ 等于 $q$ 对 $T(u)-t$ 的余式中 $u^{m-1}$ 系数除以 $T$ 的首系数，这是 Lagrange 插值。故整个和在 $\mathbb C[t,X]$ 中。在 $X=x_i$ 代入即可，因一般点上 $x_i$ 互异。

## G5758b　平方消掉所有有限重合点

沿参数求导有 $\Phi_T T'=-\Phi_X x'$。把 G5757 的 $H$ 代入，得到
$$
  H(T)\frac{\Phi_T^2}{\Phi_X}
       =\frac{H(T)(x')^2}{T'}\,\frac{\Phi_X}{T'}\in R .
$$
从而 $H\Phi_T^2\in(\Phi,\Phi_X)$。更一般地，若 $h(X,T)$ 使 $T'\mid h(x(u),T(u))(x')^2$，则可将 $H$ 换成 $h$。这里用到代入核由首一最小方程生成，未将整闭包中的正则性误作在 $R$ 中的正则性。
