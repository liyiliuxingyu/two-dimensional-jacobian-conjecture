# 将收缩项的次数分成两部分

## G691a　在正规化曲线上计零点

下文的下标 $0$ 单指 $C_0$，即使收缩中心本身有数值零，也用中心下标 $c$ 另行记账。令 $d_0,d_c$ 为 $t$ 限制到相应完备曲线上的次数，$f_0,f_c$ 为 $t-\gamma$ 在该曲线的仿射正规化上零阶的总和。曲线上 $t$ 非恒定，由 (662a)。在 $C_c$ 唯一的无穷点由 (687) 得零阶 $L$，而 $C_0$ 的无穷点由 (688a)、(690a) 得
$$
 \begin{aligned}
    d_c&=L+f_c,\\
    d_0&=L(m-a)+L\sum_c n_c+f_0=L(m-\sum_c k_c)+f_0 .
 \end{aligned}                                                \tag{691}
$$
在一般 $t$ 的仿射纤维上，$H$ 的零阶总和等于 $B_t$。于是
$$
                 N_*=B_t-mL=f_0+\sum_c k_c f_c .             \tag{691a}
$$
在 $C_0$ 上计算无穷贡献时要计入没有收缩分量而 $n_c>0$ 的那些点。

## G691b　有符号项的必要不等式

置 $l_c=k_c-z_c$，暂不判断符号。按 (683)、(689a)、(691)，有
$$
       Q=\frac{D_\psi}2+\frac{m-j}{2}L+\sum_c l_c f_c .
$$
令 $\varepsilon=A_*-B_t/m>0$。由 (683) 的下界，
$$
    Q\ge B_t+\frac j2\varepsilon
                   -\frac{m-j}{2m}N_*+\sum_c l_c f_c .        \tag{691b}
$$
若额外假设 $ed=2$，合并 (679) 得
$$
 \boxed{\qquad
      (b+j/2)\varepsilon
              \le\frac{m-j}{2m}N_*-\sum_c l_c f_c .
       \qquad}                                                \tag{691c}
$$
在 $\operatorname{in}_\psi D$ 为非零常数时，以上两个不等式都严格。由于 $A_*=\sum_{\epsilon^N=1}d_\epsilon/B_t$，且这些差次数在同首项的 $B_t$ 个旋转中均为整数，$B_t A_*$ 必为整数。不能仅凭这个事实断言 $A_*$ 本身为整数。
