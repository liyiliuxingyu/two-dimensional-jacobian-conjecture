# 六次首系数的二次式

## G1509a　零和无穷

由 G1508，归一后
$$
 \begin{gathered}
     Q=w^6 T^2+F(w)T+E(w),\qquad
      \deg F,\deg E\le6,\qquad F(0)=0,\\
            [P,Q]_{T,w}=c(T^2/\gamma+w+d_0),\quad c\ne0 .
 \end{gathered}
$$
在 $w=0$ 上，$P(T,0)$ 次数至多二。故 $P_T(T,0)(F'(0)T+E'(0))$ 要达到二次，必有 $F'(0)\ne0$。

在 $X=0$ 取 $Q=v$ 的两条有限支 $Y_i(X)$，它们存在且不同，因为 $B_0=1$ 且 $v$ 一般。它们满足
$$
     T=-b-\kappa/Z+Y_i(1/Z)/Z^3,\qquad Z=w+T^2/\gamma+d_0 .
$$
在 $w=\infty$ 的极限根 $T=-b$ 处，第一式移项后对 $T$ 的导数趋于一。由此得两个不同的根 $T_i$，差为 $O(w^{-3})$。于是
$$
               E-F^2/(4w^6)=v-w^6(T_1-T_2)^2/4=O(1).
$$

## G1509b　有理换元保持非零常数

置 $x=1/w$，初取 $H=-x^6F(1/x)/2,\ T=H+x^3u$，故 $Q=u^2+E(1/x)-x^{-6}H^2$。$H$ 恰五次。将 $T,H,u$ 同除以 $H$ 的首系数，$Q$ 相应除以其平方，沿用原字母。由无穷处有界和 $E$ 的多项式性，再平移 $Q$ 的常数后有
$$
       Q=u^2-U(x),\qquad U=x^4+A x^3+B x^2+C x,\qquad
                  H^2=x^6 U+D,\quad \deg D\le6 .
$$
这里 $A,B,C$ 是局部系数。由 $dT\wedge dw=x\,dx\wedge du$，缩放 $P$ 后
$$
                 [P,Q]_{x,u}=k+l x+x(H+x^3u)^2,\quad k\ne0 . \tag{1509}
$$
非零常数来自原来的 $w$ 一项。$P$ 可含 $x$ 的负次幂，但对 $u$ 仍是多项式。
