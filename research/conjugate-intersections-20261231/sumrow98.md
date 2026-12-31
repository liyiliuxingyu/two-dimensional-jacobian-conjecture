# 纵次数是交数矩阵的一个行和

## G6451a　不使用截面的既约性

对任意中间域 $F$，记 $r_F$ 为 $x$ 的首一式系数在源平面最小公共分母的纵次数。取一般 $c$，在 $x=c$ 完备化上，系数映射拉回 $\mathcal O(1)$ 的次数为 $r_F$。按 [G6386](../companion-contacts-20261231/selfdegree97.md)，公共零点至多有限，而无穷处首个分母坐标不消失。此处只使用 [G6294](../conjugate-traces-20261231/weightpair96.md) 的纵次数界，不需要 $F$ 有二维系数像。

同时消去 $X$ 到原平面紧化 $\mathbb P^1_x\times\mathbb P^1_y$ 的不定点，得到次数 $h$ 的态射。把 $x=c$ 的整个纤维推到原平面，得到 $h$ 倍这条直线。故由 G6450a 和投影公式，
$$
     h r_F=A_o\cdot\sum_{i\in B_F}A_i,\qquad
                  \boxed{\quad r_F=\sum_{i\in B_F}d_{oi} .\quad}
$$

## G6451b　包括零值

由 $H_F$ 在 $B_F$ 上传递，每行在该块的行和都为 $r_F$。因此
$$
        \left(\sum_{i\in B_F} A_i\right)^2=hk_F r_F .
$$
若 $F\cap\mathbb C(x)\ne\mathbb C$，[G6314](../conjugate-traces-20261231/depblock96.md) 给整块代数依赖，所以 $r_F=0$。反向由 G6449 也成立。若 $r_F>0$，再用 G6450b 得 $\mathscr A_F^2=r_F$。这提供了 [G6386](../companion-contacts-20261231/selfdegree97.md) 的另一条证明路径。
