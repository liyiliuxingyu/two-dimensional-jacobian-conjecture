# 两个较高开根阶的共同方程

## G1207a　只有两种尺寸

本节至 G1215 只取 $(u,h)=(3,2),(4,1)$，所以 $M=2(h+1)$，$(u-2)h=2$。用 G1185、G1193b 的 $D,L,J_j,\gamma_0$，把 $J_j$ 定义到 $u+2$。记
$$
 \begin{gathered}
     \xi=D/L,\quad E=(D^u-L^{u+1}F')/F,\quad
       v=E/L^u,\quad p_0=L\xi'/\xi,\quad w=\gamma_0\xi^{u-2}/L^2,\\
             \xi^u=LF'+vF,\qquad \deg E\le u .
 \end{gathered}                                                \tag{1207}
$$
$E$ 为多项式，因为 $\xi(b)=\beta_b,\ \beta_b^u=L(b)F'(b)$。当 $u=4$ 时另记
$$
      E_3=(D^3-L^3 J_3)/F,\quad \deg E_3\le2,\qquad
                                v_3=E_3\xi/L^3 .
$$
同理 $E_3$ 为多项式。$u=3$ 时不用 $E_3$，将 $v_3$ 置零。

## G1207b　保留全部一阶变量

在沿 $F=0$ 的局部环内，$L,D,\xi$ 皆可逆。定义
$$
        P_j=\frac{J_j-\xi^j}{F\xi^{j-u}}\pmod F .
$$
于是 $P_2=-w$，若 $u=4$ 则 $P_3=-v_3$。再由 (1185) 得
$$
       P_u=a-v,\qquad P_{u+1}=-v-\frac uB(L'+p_0).
$$
这里不能把 $P_2$ 置零。前卷只给出了特化的值，(1193a) 说明偏差除以 $F$ 后仍然非零。
