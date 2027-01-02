# 改从平移后的乘积式独立检查

## G5184a　重新保留最高系数

仍取 G5168 的 $A,h$。这一次不把 $R=\sum_{i=0}^z r_iw^i$ 首一化，令 $t=r_z\ne0$。允许 G5169 的 $L$ 自由变化。取 $L=1$ 包含原来所有待查的坐标。置
$$
 T=C'R-CR'/2,\quad M=w^3T^2,\quad P=C^2p,\quad Q=C^2F' .
$$
依 [G5151](../outer-cycles-20261230/centerlow81.md) 的推法，
$$
 \begin{aligned}
    (C+5wC')P-2wCP'+3hQ &=6M-4LC^2,\\
       P Q &=w^5T^4-4Lw^2C^2T^2-4L Q(0)C^4 .
 \end{aligned}
$$
第二行已经用了 $P(0)=-4L$ 去掉 $c$。有 $\deg P=n=2z+8,\ \deg Q=m=2z+5$。

## G5184b　尚可自由的部分

因 $F=G-M/C$，必有
$$
         Q=C^2 g+\operatorname{rem}(MC'-M'C,C^2),
                            \qquad\deg g=2z-1.
$$
$g$ 是 $F'$ 的多项式部分。此处用 $g_i=[w^i]g$。把各 $r_i$ 赋权一，把 $L$ 与各 $g_i$ 赋权二，$w$ 只作系数指标。则 $Q$ 的各系数权二，第一行解出的 $P$ 的各系数同样权二。第二行的所有系数均是权四的齐次式。
