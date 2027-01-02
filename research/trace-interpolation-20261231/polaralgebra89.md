# 固定秩的相切方程代数

## G5759a　先让斜率自由

先以 $C$ 为独立变量，记
$$
   J=F_Y,\quad G=F_X+CJ,\quad W=Y-CX,\qquad
   \mathcal A=\mathbb C[T,C,X,Y]/(F-T,G) .
$$
作为 $\mathbb C[T,C]$ 模，它有基 $X^iY^j$，$0\le i\le m-2,\ 0\le j\le2$。以 $X,Y$ 权 $3,m$ 先比较权，同权取 $Y$ 次数大者。$F-T$ 与 $-G/m$ 的首项分别为 $Y^3,X^{m-1}$，两者互素且首一。两种替换次序的唯一基本歧义由先同时替换这两个因子消去，因此给出唯一余式。

## G5759b　把分歧点的整除转移过来

令 $C=C(T)$，用 $\mathcal A_C$ 记代入后的同一自由模。再商掉 $B-W$ 就等于 $\mathbb C[T,X]/(\Phi,\Phi_X)$，因为 $Y=B+XC$ 后 $G=-\Phi_X$。由 G5758 得
$$
    H\big(J(B'+XC')-1\big)^2\in (B-W)\mathcal A_C .
$$
这里 $B',C'$ 为对 $T$ 求导。由于 $\Phi$ 在 $\mathbb C(T)$ 上可分，商掉 $B-W$ 后张到 $\mathbb C(T)$ 为零环，故 $B-W$ 在张量后的代数中是单位。等式因而确实给出一个无有限极点的商。即使相切方程代数本身有幂零元，上述论证仍可用。
