# 第一个可变低次系数的次数界

## G3086a　只有一个可能失去重数的高度

仍取 $r>W$。令 $j=k_1,\ h=H_1$。若非常数 $G\in\mathcal R_j$，则
$$
       \deg_y G\le h B/W,\qquad H_c(G)\le h
                                        \quad(A_c>B) .          \tag{3086}
$$
因为 $j=1+\lfloor r/W\rfloor\le r$，G3083 给 $H\le W-1$。由 G3073b，终式取整值小于 $mH/W$ 必须有
$$
                         H+r u(H)\le Wj=h+r .
$$
因 $1\le H<W$ 且 $r>W$，须 $u(H)=1$。模 $W$ 再用 $mH\equiv1$，恰得 $H=h$。其余正高度给出严格的 $D>BH/W$。若 $D>hB/W$，则高重根处处严格小于 $WD/B$，违反 G3071b。代回即得第二个上界。

## G3086b　局部计数的必要条件

至少在一处高重根，某个终式有非零的首项。该处 $H_c=h$，由 G3072
$$
   a_1 t_c+\left\lceil h/3\right\rceil n_c+
                       \left\lceil h/6\right\rceil z_c
                          \le D\le hB/W.
$$
因 $Wa_1=mh-1$，
$$
       t_c\ge \big(W\lceil h/3\rceil-hL\big)n_c+
                          \big(W\lceil h/6\rceil-h\big)z_c .
$$
$h=1$ 时右边为 $2L n_c+(W-1)z_c$。$h=W-1$ 时为 $L n_c+z_c$。只要求有非零首项的底值满足此条件，尚未证明所有底值都能同时取到该项。
