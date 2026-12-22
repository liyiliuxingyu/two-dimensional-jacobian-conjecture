# 同一水平线族的三个次数

## G1334a　归约与记号

设 $F=(P,Q)$ 为复平面常非零雅可比映射，雅可比记作 $K$。反设它不可逆，采用 [G247](../rulings-20261219/rectangle18.md) 的矩形归约，写
$$
    a=pA,\quad b=pB,\quad a'=qA,\quad b'=qB,\qquad
    A>B>0,\quad p>q>1,\quad (p,q)=1 .
$$
两个目标的矩形顶点分别是 $(a,b),(a',b')$，并令 $[X^a]P=Y^b$。本卷以 $D$ 记 $F$ 的一般次数。水平线像的首一方程采用 [G1243](../critical-20261221/image39.md) 的 $H(S,u,v)$，其中 $u,v$ 是目标坐标，$S$ 是这条线的高度。它对 $v$ 的次数为 $a$，对 $S$ 的次数为 $D$。

## G1334b　投影

任意非对角不可约分量 $Z$ 由 $F(X,Y)=F(R,S)$ 给出。按 [G1245](../critical-20261221/factors39.md)，对应的既约因子 $B_Z(X,Y,S)$ 有三个次数
$$
 \begin{aligned}
 n_Z&=\deg_X B_Z=[\mathbb C(Z):\mathbb C(Y,S)],\\
 d_Z&=\deg_S B_Z=[\mathbb C(Z):\mathbb C(X,Y)],\\
 M_Z&=\deg_Y B_Z=[\mathbb C(Z):\mathbb C(X,S)]
                      =m_Z+|E_Z| .
 \end{aligned}                                                \tag{1334}
$$
第三式由 (1245a) 限制每列的总高度次数，再看首列中 $Y^{M_Z}$ 的系数非零得到。三个域等式都用 $R$ 可从 $X,Y,S$ 有理恢复。特别 $d_Z\le M_Z$。若 $Z$ 是有理自对应图，则 $d_Z=1$。
