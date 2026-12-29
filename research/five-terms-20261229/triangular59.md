# 由三角形面控制整个方程

## G3331a　假设和记号

沿用 [G3330](../contracted-lines-20261229/boundaries58.md) 的问题。设 $P,Q\in\mathbb C[x,y]$ 满足 $[P,Q]=P_xQ_y-P_yQ_x\in\mathbb C^*$。设
$$
 K=\mathbb C(P,Q),\quad E=\mathbb C(x,y),\quad w\in E\setminus K,
 \qquad F(P,Q,w)=0 .
$$
在目标环面 $(s,z,W)\in(\mathbb C^*)^3$ 上记
$$
 F=\sum_i Z_i,\quad Z_i=c_i s^{a_i} z^{b_i} W^{k_i},
 \qquad u_i=(a_i,b_i,k_i)\in\mathbb Z^3,\quad c_i\ne0 .
$$
合并同类项。先假设 Newton 多面体 $\Delta=\operatorname{conv}\{u_i\}$ 满三维，每个二维面在支撑中恰含三个点，每条棱两端的 $k$ 不同。允许任意多个严格内部项。记 $h(n)=\min_i\langle n,u_i\rangle$，以取最小值定义内法向量。除显式撤去假设的段落外，先在这些条件下推导。

## G3331b　每个面多项式不可约

在 Laurent 环中除去单项式，用整可逆换元把一个三角形的两个指数差写成 $(r,0,0),(l,t,0)$，其中 $r,t>0$。可先取第一差的本原方向，再在商格中取第二差的本原方向。面多项式化为
$$
                         1+A X^r+B X^lY^t .
$$
取 $1+A X^r$ 的任一非零单根，在相应离散赋值环上对 $Y$ 用 Eisenstein 判别。首项系数是单位，原多项式在 $\mathbb C[X^{\pm1}]$ 上本原，故在 Laurent 环不可约。增添第三个自由变量不改变结论。

若 $F$ 分解，每个面的初式是各因子初式的乘积，故恰有一个因子在此面上有非单项式初式。邻面共享一条棱。再沿该棱取初式，两个端点都出现，故两个面选出同一因子。三维凸多面体的面邻接图连通，所以在所有面上都是同一因子。剩下因子在每个面的初式均为单项式。细化到棱和顶点，它在相邻顶点贡献同一指数，于是所有顶点都贡献同一指数。每一一般方向取到的都是这个指数，故其 Newton 多面体为点。由此 $F$ 不可约。
