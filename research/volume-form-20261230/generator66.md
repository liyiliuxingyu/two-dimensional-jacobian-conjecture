# 变化系数的幂恰是一次分式

## G3956a　撤去开根

令 $\lambda^w=[y^w]W$。形式变量 $u=Y_0/\lambda$ 满足 $u=y+O(1)$，且 $u$ 关于 $y$ 的展开及其逆展开都定义在 $\mathbb C(t)$ 上。故
$$
           \lambda^j\in\mathbb C(t)\quad([Y_0^j]\psi\ne0),
                    \qquad c_I\lambda^I\in\mathbb C(t).
$$
用 Bézout 恒等式得 $\lambda^{h_0}\in\mathbb C(t)$。它的 $w/h_0$ 次幂是 $[y^w]W$，由 G3895 的局部幂零导数公式属于 $\mathbb C[t]$，故 $L=\lambda^{h_0}\in\mathbb C[t]$。因此 $R_0=c_I^{h_0}\in\mathbb C(t)$。

## G3956b　次数一

由 G3955 得
$$
             \boxed{\quad\gcd(h_0,I)=1,\qquad
                     R_0=c_I^{h_0}=\frac{at+b}{ct+d},
                     \quad ad-bc\ne0 .\quad}                 \tag{3956}
$$
这里用到有理函数所生成的子域指数等于分式次数。特别在 $v=I$ 时，$\gcd(w,v)=1$，而不只是不超过二。若 $v>I$ 且 $v$ 是 $\psi$ 的唯一幂，则 $\gcd(w,v,I)=1$。若有别的幂，必须把它们也放入最大公因数中。

改变 $Y_0$ 的根，只会将 $R_0$ 乘一个非零常数。此结论适用于初始图以及 G3936 产生的每一张图。
