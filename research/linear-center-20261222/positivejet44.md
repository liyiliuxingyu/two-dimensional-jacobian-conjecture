# 最高项化成一个正数

## G1608a　三个有理数

在 (1606) 逐层取 $w^r$ 系数，花括号贡献
$$
 (A_0-zA_0')(B+zB')+z^2 A_0'B'
           =A_0 B+z(A_0B'-A_0' B).
$$
代 $A_0=B^{-N}$，令 $b=1-N(p+2)$。由 (1605a) 得
$$
       B^b+(N+1)z B^{b-1}B'\equiv(1+z)^{p+1}\pmod{z^4}.
                                                               \tag{1608}
$$
记 $B=1+dz+e z^2+g z^3$。以下分母均非零，因为 $N\ge6,\ p\ge3$。逐次取系数得
$$
 \begin{aligned}
 d&=(p+1)/(b+N+1),\\
 2e&=(p+1)p/(b+2N+2)-(b-1)d^2,\\
 6g&=(p+1)p(p-1)/(b+3N+3)-6(b-1)de-(b-1)(b-2)d^3 .
 \end{aligned}
$$
特别 $v$ 为二次，首系数 $d\ne0$。

## G1608b　两个乘数的除法

令
$$
 \begin{aligned}
 c&=N+1-2e/d^2=\frac{3N(p+1)+p-3}{(p+1)(Np-3)},\\
 \delta&=\frac{2p(N+1)^2(p+3)(Np+N-2)^2}
             {(p+1)^2(Np-3)^2(Np-N-4)} .
 \end{aligned}
$$
二者均为严格正有理数。展开 $B^{x-N}$ 并用上式，有
$$
 \begin{aligned}
 P_2(x)&=\tfrac12d^2(x-N)(x-c),\\
 P_3(x)&=\tfrac16d^3(x-N)\{(x-c)(x+N-2c)+\delta\}.
 \end{aligned}                                               \tag{1608a}
$$
可将 $X=x-N$ 代入，直接以 $Xg+X(X-1)de+\binom X3d^3$ 检验第二式。尤其 $P_3(x)\ne0$ 对所有整数 $x\le-N$ 成立，因为花括号里两个因子都严格为负，且 $\delta>0$。
