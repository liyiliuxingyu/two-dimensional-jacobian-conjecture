# 化为同一个整数微分方程

## G1757a　系数精度

仍设 G1756 的条件，并假定
$$
                    K\le (2^e-2)(e-2)+1 .
$$
取 $\lambda=-6/\mu_1$，于是 $\nu(\lambda)=e$。置
$$
                b_i=\lambda^i\mu_i/(2i+1)! .
$$
有 $b_1=-1$。记 $s_2(i)$ 为二进数字和，则 $\nu((2i+1)!)=2i-s_2(i)$，由 G1756 得
$$
 \nu(b_i)\ \ge\
 \begin{cases}
 (i-1)(e-2)-1+s_2(i),&2\le i<2^e,\\
 (i-1)(e-2)-K+s_2(i),&i\ge2^e .
 \end{cases}
$$
两个下界都至少为 $e-2$。

## G1757b　再核对一次缩放

按 [G1683](../odd-moments-20261222/resonance45.md) 选取自由项 $a_c$，其他下标不变。置 $v=c^2\lambda t,\ \mathcal C(v)=1+c F(t)$，$E=t\partial_t$。在 [G1684b](../odd-moments-20261222/pull45.md) 的三角递推中，系数是 $c,b_i$ 的整系数多项式。取模 $2^{e-2}$ 可令 $c=0$，只留 $b_1=-1$。因而
$$
 \frac{(c^2\lambda)^j}c a_j\equiv [t^j] f(t)\pmod {2^{e-2}}
         \quad(1\le j\le2c-1,\ j\ne c),
                                                               \tag{1757}
$$
其中 $f\in t\mathbb Z[[t]]$ 逐次唯一，由下式给出，
$$
             H=(1-Ef)^{-1},\qquad f=H E(tH) .
$$
确实右边只用更低次。这里二进同余指差的赋值至少为所列指数。没有除以特征二下的偶数。
