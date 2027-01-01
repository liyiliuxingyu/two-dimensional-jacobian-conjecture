# 在辅助二次式上精确计算面积

## G6882a　先保留导数

令 $D_0=s+A$，于是 $T=s D_0+C$。模 $T$ 有
$$
 \begin{aligned}
  P_w&=A'+f T_w,&\qquad P_s&=1+f T_s,\\
  R_w&=A'+g T_w,& R_s&=1+g T_s.
 \end{aligned}
$$
故 G6878 的面积左边等于
$$
         (A'+fT_w)D_0+e s(g-f)(A'T_s-T_w)
                         \pmod T .
$$
特别两个乘积中的 $fgT_s T_w$ 完全抵消。这里 $P$ 的常数 $a$ 不参与微分，$R$ 却没有相应的自由常数。

## G6882b　取唯一余式

有 $T_w=A's+C',\ T_s=2s+A$，所以 $A'T_s-T_w=A'D_0-C'$。再用 $sD_0=-C$，得到面积左边除以 $T$ 的余式为
$$
      (A'+fC')(s+A)-A'C\{f+e(g-f)\}
                          -e s(g-f)C' .
$$
因为 $T$ 关于 $s$ 为首一二次式，常数和一次系数可以在 $\mathbb C[w]$ 中独立比较。无需代入 $T$ 的两根或除以判别式。
