# 外积定位第一个非常系数

## G3571a　在固定源坐标下对方向求导

用 G3570 的任一实际逆支。记 $S_*=p+q$。由 $dx\wedge dy=dU\wedge dV$，
$$
       -k s^{k-1}y_a
         =a^{\alpha+\beta-1} b^{p+q-1} b_s .
$$
这里对 $a$ 求导时固定 $s$。故在 $y$ 的 Laurent 展开中，高于 $S_*l-k$ 次的全部系数为复常数，恰在该次的系数 $w_0(a)$ 具有导数
$$
             w_0'(a)=-\frac lk a^{\alpha+\beta-1}B(a)^{S_*}
                                      \ne0 .
$$
把较高的有限截断记为 $C(s)$。以自由变量 $w$ 代入
$$
                    x=s^k,\qquad y=C(s)+s^{S_*l-k} w .
$$
允许 $S_*l-k$ 非正，$C$ 也可以是 Laurent 多项式。

## G3571b　首方程没有舍掉其他项

在上述代入中，$U,V$ 均为 $s$ 的有限 Laurent 和，系数是 $w$ 的多项式。任何非零首多项式代入非常数 $w_0(a)$ 都不恒零。与原支比较，必有
$$
 \begin{gathered}
    U=s^{pl}(H_1(w)+O(s^{-1})),\qquad
    V=s^{ql}(K_1(w)+O(s^{-1})),\\
    H_1(w_0)=a^\alpha B^p,\qquad K_1(w_0)=a^\beta B^q .
 \end{gathered}
$$
在自由变量 $s,w$ 中再比较外积，得
$$
                 pH_1K_1'-qH_1'K_1=k/l .                   \tag{3571}
$$
因现在 $x=s^k$，右侧的符号和 [G3473](../terminal-covers-20261229/allterminal61.md) 中 $x-c=s^{-kg}$ 的情形相反。
