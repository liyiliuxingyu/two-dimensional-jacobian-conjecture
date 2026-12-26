# 两个原函数再合成一次

## G1882a　首项与矩的微分联系

仍在 G1870 的剩余域内，置
$$
 \begin{gathered}
     H(t)=\sum_{u=1}^{h-1}\frac{\overline D_u}{u}t^u,\qquad
     H^*(t)=\sum_{u=1}^{h-1}\frac{\overline D_u}{h-u}t^u,\qquad
     W(t)=H(t)+H^*(t),\\
     E=t\,d/dt,\qquad
     EH=J,\quad (h-E)H^*=J,\quad EW=hH^* .                   \tag{1882}
 \end{gathered}
$$
在 $t_y=\bar y^{-P}$，$H$ 的值为 $\overline{A_y}$。$H^*$ 的值为 $A_y$ 的复共轭再约化，因为共轭将每个 $D_u$ 换成 $D_{h-u}$，同时把 $y^{-Pu}$ 换成 $y^{Pu}$，再换求和下标即可。由 G1881b，这两个值均为零。

## G1882b　另一个零点增加一阶

由 G1870b 的 $J\ne0$ 及 $h<P$，$H,H^*,W$ 都非零。设 $H^*$ 在 $t_y$ 的零阶为 $v\ge1$。因 $t_y\ne0$ 且次数小于特征，$(h-E)H^*$ 的零阶恰为 $v-1$，于是 $v=j_y+1$。再因 $W(t_y)=0,\ EW=hH^*$，$W$ 在该点的零阶恰为 $j_y+2$。

各点互异，且 $W(0)=0$、$\deg W\le h-1$，故
$$
                  \boxed{\quad\sum_{y\in Y}(j_y+2)\le h-2 .\quad}       \tag{1882a}
$$
只考虑 $H$ 会少算每个点的一阶。这里用的是两次反演得到的两个零值，未要求 $Y$ 在取逆下保持不变。
