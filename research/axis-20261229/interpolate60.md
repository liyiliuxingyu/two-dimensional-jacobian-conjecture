# 用一个低次插值多项式表示位移平方

## G3405a　同时计入两类较小的差值

沿用 [G3151](../projection-gap-20261228/traceshift57.md) 的位移 $A_i=-C(\lambda_i)/N'(\lambda_i)$ 和二次项 $-(R-1)A_i^2/\lambda_i$。因 $a\ge1,\ b\ge1$，$N+vC+v^2D$ 的最高次系数恒定。按对数展开，
$$
     \sum_i\lambda_i^{j-2} A_i^2=0\qquad (1\le j<b).
$$
确实 $D/N-C^2/(2N^2)$ 在无穷处有至少 $b$ 阶零，因为 $2a\ge b$。根的 $j$ 次幂和中二次项为 $j(j-e)\sum_i\lambda_i^{j-2}A_i^2/2$。这里 $e>2n/3$ 来自 $3R=m+n$ 与 $m>3$，故 $j< b$ 保证 $j<e$。这覆盖 $r=1,2$，但只取各自允许的 $j$。

置
$$
     \frac{J}{N}=\sum_i\frac{A_i^2}{\lambda_i(u-\lambda_i)} .
$$
左边即定义了多项式 $J$。上面的矩给 $\deg J\le n-b$，且各 $J(\lambda_i)\ne0$。所以有多项式 $P$ 满足
$$
              C^2=NP+uN'J,\qquad \deg P\le n-b .           \tag{3405}
$$
在每个根处代入验证整除，再以 $2a\ge b$ 核对次数即可。此 $P$ 与单前缀条件中的 $P(x)$ 无关。

## G3405b　恢复整个二阶多项式

令 $\dot f=u f'$。有
$$
                         2D=P+\dot J+eJ .                    \tag{3405a}
$$
事实上对数的二次项在 $u=\lambda_i$ 的主部为
$$
      -\frac{A_i^2}{2(u-\lambda_i)^2}
          +\frac{(R-1)A_i^2}{\lambda_i(u-\lambda_i)} .
$$
它与 $(\dot{(J/N)}+eJ/N)/2$ 的主部相同，因为 $e-1=2(R-1)$。两函数都在无穷处消失，故恒等。代入 (3405) 得所求公式。
