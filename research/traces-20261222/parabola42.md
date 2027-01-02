# 从四重根处换回有理图

## G1489a　一张图足够

令
$$
         s=t-b,\qquad w=Z-s^2/\gamma .
$$
这是原 $t,Z$ 平面上的多项式换元。固定一般 $w$，取 $x=\sqrt{w+s^2/\gamma}$ 满足 $x\sim s/a$。则 $t=ax+b+O(x^{-1})$，由 G1488b 在 $k=2$ 处 $E=1$ 及根的乘积估计，$P,Q$ 的 $s$ 次数至多三、二。这里任何有界的末系数均给出上界，并不要求取纤维上的根。

写成
$$
 P=D(w)s^3+d_2(w)s^2+d_1(w)s+d_0(w),\qquad
 Q=H(w)s^2+F(w)s+E(w).
$$
此处 $H,E$ 只表示二次式的系数。外积给
$$
       [P,Q]_{s,w}=\lambda(s^2+\gamma w)^2,\quad
           2D'H-3DH'=-\lambda,\qquad\lambda\ne0.              \tag{1489}
$$

## G1489b　系数的次数

给 $s,w$ 权一、二。换元前 $t,Z$ 按同一对权取最高项正是 G1488a 的总次式，将 $x^2$ 写回 $Z$。换元后公共底的最高权部分变为 $s(-\gamma w)^4$。故
$$
             \deg D=12,\qquad\deg H=8,\qquad
                          \deg F,\deg E\le8 .
$$
最后一个界还用到 $w^9$ 在最高权式中不出现。
