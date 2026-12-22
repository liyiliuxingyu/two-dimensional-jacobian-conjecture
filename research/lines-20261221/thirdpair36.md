# 第三次下降的相容性方程

## G993a　归一化各个幂级数

按 G942，$Y_*=6mK_3/P,\ \nu=P'/(2P),\ g=G/P$ 仍满足
$$
 \begin{aligned}
  Y_*&=L_*+p\phi^3\nu^2-4\phi J\nu-\phi g,\quad \deg L_*\le4,\\
  Y_*'-2(m-1)\nu Y_*&=2mp h^3-6m h(Z+g)-3B_j/P .
 \end{aligned}                                                 \tag{993}
$$
这里 $Y_*,L_*$ 为偶式，因 $(x,r_i)\mapsto(-x,-r_i)$ 保持两个目标，而平方根取值的符号不影响 $[Y^{p-3}]$。使用 G985 的归一化，令
$$
 \begin{aligned}
    u&=x\nu=\frac{\sum_{d=0}^k(k-d)a_{i,d}t_0^d}{a_i},
       & h^\circ&=-b_i/(2a_i),\\
    g^\circ&=C_{*,i}/a_i-(h^\circ)^2,
       & F_*^\circ&=A+e_i t_0,\qquad J^\circ=j_3+y_i t_0 .
 \end{aligned}
$$
在 $t_0^{k+1}$ 以前，$g^\circ$ 等于 $g/(h_i^2 x^2)$，平移常数尚未出现。记 $T_d=[t_0^d](Y_*/(h_i^3x^4))$，写 $[d]=[t_0^d]$。

## G993b　只取三、四两阶

对 $0\le d\le4$ 置
$$
 \begin{aligned}
   L_d&=4-2d-2(m-1)k,\\
   R_d&=[d]\Big(2mp(h^\circ)^3-6m h^\circ(z_i t_0+g^\circ)
                                      -3l t_0 b_j/a_i\Big)\\
      &\qquad+2(m-1)\sum_{r=1}^d([r]u)T_{d-r} .
 \end{aligned}
$$
$L_d$ 总为负。依次取 $T_0,T_1,T_2$ 为 $R_d/L_d$。对于 $d=3,4$ 必有
$$
 \begin{aligned}
     T_d&=[d]\big(p(F_*^\circ)^3u^2-4F_*^\circ J^\circ u-F_*^\circ g^\circ\big),\\
                 E_{i,d}&=L_d T_d-R_d=0 .
 \end{aligned}                                                 \tag{993a}
$$
这是因为 $L_*/x^4$ 对 $t_0$ 次数至多二。第三、四两项都低于常数修正所在的 $k+1$。
