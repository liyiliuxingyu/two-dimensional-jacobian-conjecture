# 竖线导子的实际次数

## G2505a　一般竖线的无穷参数

仍取 $w$ 一般且非零，令 $L\to\infty$。$X(z,w)=X(L,w)$ 的全部根按 $z/L\to\zeta$ 编号，$\zeta^a=1$，由简单首根唯一提升。对于 $\zeta\ne1$，定义
$$
 j_\zeta=\operatorname{ord}_{1/L}
       \left(L^{-b}(Y(z_\zeta,w)-Y(L,w))\right).
$$
由一般竖线本原，这些数有限，且 $\zeta^b\ne1$ 时为零，$\zeta^b=1$ 时至少为一。每个 $D_Y(z_\zeta)$ 的增长阶是 $b-1-j_\zeta$。由 G2504 得
$$
         \deg_L G_1=(a-1)(b-1)-\sum_{\zeta\ne1}j_\zeta .       \tag{2505}
$$
特别，对所有 $r$ 都有 G2502 的整数上界，且取等号恰当 $\gcd(a,b)=1$。

## G2505b　第一处下降

置 $c=X_{a-1}/w^i,\ e=Y_{b-1}/w^j$。一次比较给
$$
        z_\zeta=\zeta L+(\zeta-1)c/a+O(1/L).
$$
若 $\zeta\ne1,\ \zeta^a=\zeta^b=1$，则 $L^{b-1}$ 项的差除以 $w^j$ 为 $(1-\zeta^{-1})(bc/a-e)$。故若 $bc-ae\not\equiv0$，总损失恰为 $\gcd(a,b)-1$。这里的 $c,e$ 是关于 $w$ 的函数，不能只从两个首式的相邻系数相消就断言总损失更大。
