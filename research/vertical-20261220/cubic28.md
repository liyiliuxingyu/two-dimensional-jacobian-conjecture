# 三次伴随分量的一条常微分方程

## G560a　先定下两个常数项

固定 $r=1$，仍保留任意奇数 $q>1$。写 $N=d+1=(q+1)/2\ge2$，$b=b_0$，本章起 $b$ 仅为这个常数。由 (559a) 取
$$
 \begin{aligned}
       U&=wQ^2+2B(w)Q+F(w),\\
       V&=wQ^3+A(w)Q^2+C_1(w)Q+D_1(w),\\
       J&=wQ^4-bQ^3-Q^2+bQ-1 .
 \end{aligned}
$$
$A,C_1,D_1$ 是多项式系数，最后一个与前文真轴符号无关。$\deg B=N$ 且 $B(0)=-b/2$。比较 $Q^3,Q^2$ 得
$$
 \begin{aligned}
       2A+6w B'-2w A'-2B&=-b,\\
    C_1+4A B'+3w F'-2w C_1'-2B A'&=-1 .
 \end{aligned}                                                  \tag{560}
$$
第一式的常数项和一次项给 $A(0)=-b$、$B'(0)=0$，第二式给 $C_1(0)-2B(0)A'(0)=-1$。

## G560b　只取配方后的偶次项

置 $L=Q+B/w$，这是有理变换，固定 $w$ 时导数为一。写成
$$
 \begin{aligned}
     U&=wL^2+G(w),\\
     V&=wL^3+A_2(w)L^2+(D(w)/w)L+D_0(w),\\
     D&=3B^2-2AB+w C_1 .
 \end{aligned}
$$
$G,A_2,D_0$ 可有分母，$D$ 是多项式。由上节及 G559c 的权界，
$$
        D(0)=-b^2/4,\qquad D'(0)=-1,\qquad
                                     \deg D\le2N .
$$
取 $L^0,L^2$，有
$$
 \begin{aligned}
       G'D/w &= B^4/w^3+bB^3/w^3-B^2/w^2-bB/w-1,\\
       3D/w-2D'+3wG' &=6B^2/w+3bB/w-1 .
 \end{aligned}
$$
将第二式乘以 $wD$ 并代入第一式。用 $\theta=w\,d/dw$，得
$$
 \boxed{\begin{aligned}
       0={}&(3-\theta)D^2-(6B^2+3bB-w)D\\
               &+3(B^4+b B^3-w B^2-b w^2 B-w^3).
 \end{aligned}}                                                 \tag{560a}
$$
若 $\deg D<2N$，最高项只剩 $3B^4$，不可能。故记 $u=[w^N]B\ne0,\ \Lambda=[w^{2N}]D/u^2$，则
$$
                       (3-4N)\Lambda^2-6\Lambda+3=0 .         \tag{560b}
$$
(560a) 是必要条件，反向还需恢复奇次项、分母条件及几何来源。

## G560c　直接排除 $N=2$

此时 $B=u w^2-b/2$。记 $D_i=[w^i]D$。比较 $w^7$ 得 $(-8\Lambda-6)u^2D_3=0$。(560b) 排除 $\Lambda=-3/4$，所以 $D_3=0$。再比较 $w^5$，除以 $u^2$ 后得到
$$
                    5\Lambda+3=0 .
$$
代回 (560b) 仍不成立。故情形 I 中 $m=3,r=1,q=3$ 被排除。这个结论未覆盖其他因子或其他投影次数。
