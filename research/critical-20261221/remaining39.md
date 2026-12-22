# 多底值模型的剩余整数范围

## G1193a　重新列出必要条件

在 [G905](../single-20261221/many35.md) 的全部假设下，由 G1192a 及 [G913](../single-20261221/limits35.md)，若 $M>2$ 则 $(u-2)h\le2$。再用 [G921](../single-20261221/exclude35.md) 去掉 $M=3$，结合 G1184、G1188 得
$$
 \begin{gathered}
        \boxed{\quad q\ge3,\qquad
           (u,h)\in\{(2,h):h\ge1\}\cup\{(3,2),(4,1)\} .\quad}\\
         r>0\quad\Longrightarrow\quad M\in\{2,4,6\}.
 \end{gathered}                                                \tag{1193}
$$
特别 $M>6$ 必有 $u=2,\ r=0,\ S=2c-3$。两个目标一个次数为偶数，一个为奇数。不能在此处断言较小的一个为偶数。

## G1193b　剩下两种高开根阶的临界等式

取 $(u,h)=(3,2)$ 或 $(4,1)$。恒有 $M=2h+2$。由 $J_2(b)=\beta_b^2$ 和 G1185 得
$$
             D^2-L^2 J_2=\gamma_0 F,\qquad
                         \gamma_0\in\mathbb C^* .              \tag{1193a}
$$
确实左侧次数至多 $M$ 且被 $F$ 整除。若恒为零，则 $(D/L)^2=J_2$ 迫使 $D/L$ 为次数至多 $h$ 的多项式，违反 G1192a。若 $L$ 一次，则 $D$ 在其零点非零；若 $L$ 为常数，则 $\deg D=h+1$。两条性质同样由 G1192a 得到。
