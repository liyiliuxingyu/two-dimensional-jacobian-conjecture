# 从高次参数的分量回到直线

## G1151a　代入纯幂

对任意 G1135 的数据，在 $D\ge1$ 下有闭嵌入
$$
       j_D:\mathcal W\longrightarrow\mathcal W_D,\qquad
                           U(w)\mapsto U(v^D) .
$$
由标记开根的选取，$V$ 及 Laurent 展开也正好以 $w=v^D$ 代入。故 $\sigma_D\circ j_D=\sigma$，并且
$$
          g_D\circ j_D=(D-1)+D\deg\gcd(U_w,V_w) .             \tag{1151}
$$
这由两个导数共同提出 $Dv^{D-1}$ 及互素多项式在代入后仍互素即得。G1045 表明 (1151) 的右边小于 $D$ 恰好对应 $\mathcal D\ne0$。

## G1151b　任一固定参数次数下的等价问题

固定 $D\ge1$。二维雅可比猜想等价于对所有 G1135 中 $h\ge3$ 的数据成立如下陈述
$$
 \begin{gathered}
      Z\text{ 是 }\mathcal W_D\text{ 的连通分量},\qquad
          Z\cap j_D(\{\tau=0\})\ne\varnothing\\
     \Longrightarrow\quad
            Z\cap\big(\{\sigma_D=0\}\cup\{g_D\ge D\}\big)
                                                 \ne\varnothing .
 \end{gathered}                                                \tag{1151a}
$$
确实若有反例，(1150) 的分量违反这个条件，因为取 $f=g=v^D$ 时来自 G1137 的 $t=0$。反过来，若某个分量违反此条件，在 $\mathcal W$ 选相应的 $\tau=0$ 点及其连通分量。它在 $j_D$ 下的像连通，故全在 $Z$ 内。由 (1151) 得到 (1142)，从而有反例。这里并不需要先识别高次分量的同构型。
