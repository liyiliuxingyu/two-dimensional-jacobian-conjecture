# 每个有效极点给一个零点

## G880a　导数无留数的用法

取 $h$ 的任一有限极点 $\xi$，写 $x=X-\xi$。由 (879a)
$$
 \begin{aligned}
     h&=H/x+K+O(x),\qquad H=-\phi(\xi)/2\ne0 ,\\
    \frac{2K}{H}
       &=\left(\left(2-\frac4{p+1}\right)\frac{\phi'}{\phi}
                                   +\frac{P''}{P'}\right)(\xi) .
 \end{aligned}                                                \tag{880}
$$
因为 $G=C-P h^2$，有 $G=-P'(\xi) H^2/x+O(1)$，所以 $a=G'/h^2$ 正则，$a(\xi)=P'(\xi)\ne0$。$L=(P'-a)/P$ 也正则。微分 $P'=a+PL$ 得
$$
                   \frac{P''}{P'}(\xi)
                         =\left(\frac{a'}a+L\right)(\xi).
$$
取 $G'=a h^2$ 的 $x^{-1}$ 系数，得 $a'(\xi)/a(\xi)+2K/H=0$。于是有理函数
$$
          M=L+2\frac{a'}a+
                     \left(2-\frac4{p+1}\right)\frac{\phi'}\phi
                                                               \tag{880a}
$$
在全部 $t$ 个点都正则且取零。

## G880b　还须保证不是恒零

在无穷点由 (878) 得 $a\sim-g_1 \lambda^{-2}X^{-2s-2}$，所以
$$
      M=\left(2d-\left(2+\frac4{p+1}\right)(s+1)\right)X^{-1}
                                                   +O(X^{-2}).
$$
括号至少为 $s+1>0$。因此 $M$ 非零，且无穷点本身也是一个零点。下一步需给其有限极点数一个严格上界。
