# 固定第一坐标后消去共同幂

## G5062a　无穷处开根

在 $w=\infty$ 取 $\sqrt A\sim\Delta w^j$，它是整数 Laurent 级数。定义
$$
        \xi=\sqrt A\,Y,\qquad R=h/A^{3/2},\qquad
                     K=Ap/h-3F/2 .
$$
由 [G4957](../shift-relations-20261230/centerreview79.md) 有 $R'=-w/(2A^{5/2})$，故 $R=R_0+O(w^{-\mu})$ 且 $R_0\ne0$。由 [G4963](../shift-relations-20261230/fourdenom79.md)，
$$
            \deg_\infty(v/A)=s-\mu,\quad
            \deg_\infty K=2s-\mu,\quad
            \deg_\infty e=3s-\mu .
$$
准确地，
$$
     V=F+\xi^2,\qquad
     U=e+(v/A)\xi^2+ R\big(\xi^3+(3F/2+K)\xi\big).
$$

## G5062b　令 $w=TW$ 且 $W$ 趋于非零常数

解第一式得到两种符号。在临界参数上 $\xi\sim\nu T^s$，故 $U^\circ\sim R_0\nu^3 T^{3s}$。相反符号给出相反首项，不能满足第二式。因此取
$$
                \xi=\nu T^s\sqrt{1-L},\qquad L=F/(aT^N).
$$
$L$ 的 $T$ 次数为 $-\mu/2$。上式的三次项与线性项中含有
$$
            \xi^3+\tfrac32F\xi
             =\nu^3T^{3s}(1+L/2)\sqrt{1-L}
             =\nu^3T^{3s}(1-\tfrac38 L^2+O(L^3)).
$$
一次修正恰好消失，使首项之后的比较必须到 $3s-\mu$ 次。
