# 给终点首次不同的层数一个上界

## G1845a　某一层必有指定的项

取实际初差中 $X^{kq-b}$ 的系数。按 (1844)，它在 $\Delta A$ 中给出非零的 $u^{h_*}Y^{kq-b}$ 项，其中
$$
 \begin{aligned}
       0\le h_*&=nd-\tau b\\
           &\le nd-\tau(2n+\ell+1-i)\\
           &=iL-jr_0-(\ell+1)\tau<iL .
 \end{aligned}                                                 \tag{1845}
$$
这不等于说该项在 $u$ 的次序中仍是首次差异。恰好相反，只需得到一个可用的上界。

## G1845b　同时约束所有更早的差

若 $0\le h\le h_*$，则在 $\Delta A$ 中这一层的每一项都有 $a\ge n$。所以
$$
     I=kq+(h-da)/\tau\le kq-b.
$$
记 $D_h=[u^h]\Delta A,\ T_h=[u^h]\Delta B$，由 G1406 的同阶性，统一得到
$$
                \deg D_h\le kq-b,\qquad \deg T_h\le kp-b .    \tag{1845a}
$$
若 $h_*=0$，两端第一首式已不同。若 $h_*>0$，只能保证首次不同在 $h_*$ 以前或恰在这一层。
