# 斜率平方的最高项

## G5249a　构造一个非零多项式

在 $w=\infty$ 选定 $\sqrt A\sim\Delta w^j$，置
$$
   R=h/A^{3/2},\quad R_0=R(\infty),\quad
   K=Ap/h-3F/2,\quad E=h^2-R_0^2 A^3 .
$$
$R_0\ne0$。由 [G5062](../ramification-traces-20261230/halfpower80.md)，$R'=-w/(2A^{5/2})$，故 $R-R_0$ 在无穷的次数恰为 $-\mu$，从而 $\deg E=6j-\mu=j+2$。

定义
$$
       M=4(U_X^\circ)^2-9R_0^2 V^\circ(V_X^\circ)^2,
         \qquad \Xi=M/g^2=4B_1^2-9R_0^2 V^\circ A_1^2.
$$
[G4959](../shift-relations-20261230/quarticcurve79.md) 给 $V_X^\circ(0)=0,\ U_X^\circ(0)=8/A'(0)$，故 $M(0)\ne0$。$\Xi$ 是非零多项式。

## G5249b　用中心平移核对消去

先不限制到临界曲线，令 $\widetilde M=4U_X^2-9R_0^2 V V_X^2$。将 $2Ap=2hK+3hF$ 代入可得
$$
 \begin{aligned}
     A\widetilde M={}&36AEY^4+48AhvY^3\\
          &+(24h^2 K+36EF+16Av^2)Y^2+16AvpY+4Ap^2 .
 \end{aligned}
$$
其中 $Y^4$ 项和 $Y^2$ 项各有一次消去。$K$ 中的常数依赖 $V$ 的平移，这里使用使 $\deg_\infty K=2s-\mu$ 的选择。
