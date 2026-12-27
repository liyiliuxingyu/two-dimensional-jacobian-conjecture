# 两图系统中每一条伴随曲线的闭包

## G2054a　不要求剩余曲线不可约

取 [G317](../contact-20261220/cover20.md) 的全部条件。特别
$$
  \begin{gathered}
  N\ge4,\quad d(n+1)=N-2,\quad m=N-d,
      \\
  T=1/L,\quad w=T^m Z-\Phi(T),\quad \Phi(T)=T^N R(1/T).
  \end{gathered}
$$
这里的 $m$ 是过渡式中的固定整数，与前章的轴参数局部次数记号分开。曲面 $\mathcal S$ 上的有限映射 $F=(X,Y)$ 有次数 $M$，临界除子为 $n\mathcal D$，$\mathcal D=\{Z=0\}$。另一条直线为 $\mathcal A=\{L=0\}$，记 $\mathcal V=\{T=0\}$。临界像 $\mathcal B$ 与 $\mathcal A$ 的像 $\mathcal E$ 不同，两参数都是正规化，见 [G319](../contact-20261220/contact20.md)。

对 $\gamma=\mathcal B,\mathcal E$ 分别令 $\sigma=N,1$。沿像的参数线取图，在一般点分别去掉 $n+1$ 重的 $\mathcal D$ 和一重的 $\mathcal A$。取 [G325](../contact-20261220/ends20.md) 的任意一条剩余不可约分量。因目标正规化一般一对一，在 $\mathcal S$ 上投影到的曲线与它双有理。记该曲线为 $C$，光滑完备模型的亏格为 $g_C$。以下均在开根之前计算。

## G2054b　两个次数与两个交点

将纤维坐标 $w,Z$ 均补上无穷点，过渡函数为仿射一次，在两边的无穷点相容，得光滑直纹面 $\overline{\mathcal S}$。无穷截面记 $J_\infty$，闭包记 $\overline C$。置
$$
     P_C=\deg(L|_C),\qquad B_C=\overline C\cdot J_\infty,
                  \qquad h=mr+1 .
$$
$u_C,v_C$ 是近、远无穷点的个数，$A_C,V_C,D_C$ 是在有限参数处与 $\mathcal A,\mathcal V,\mathcal D$ 的交数。[G325–326](../contact-20261220/balance20.md) 给
$$
 \begin{aligned}
       P_C&=A_C+u_C=V_C+\sigma r v_C,\\
       B_C&=Nu_C+\sigma h v_C,\\
       \ell_C&=(N/\sigma)u_C+v_C,\qquad
       D_C=d V_C+\sigma(Nr+1)v_C .                            \tag{2054}
 \end{aligned}
$$
首式对 $L$ 数零与极。至少有一个无穷点，且在那里 $L$ 有正阶的零或极，故 $P_C>0$。近支在 $(L,1/w)=(0,0)$，$1/w$ 有 $N$ 阶。远支在 $(T,1/Z)=(0,0)$，$T$ 有 $\sigma r$ 阶，$w$ 有 $\sigma$ 阶极，$Z=T^{-m}(w+\Phi(T))$ 有 $\sigma h$ 阶极，给第二式。$\ell_C$ 是到参数线的次数。
