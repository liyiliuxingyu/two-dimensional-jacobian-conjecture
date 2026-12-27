# 两种次数共同限制所有 Laurent 负幂

## G2256a　按层估计比值

在 G2254 的解中，
$$
                 \boxed{\qquad \nu(U-\zeta)\ge0,\qquad
                                 \nu(V-1)\ge H_0 .\qquad}     \tag{2256}
$$
将第二式方程改为 $G(\eta/V,zU/V^r)=G(\eta,z)$，与原第一式同用。第一式保证 $P$ 不变，因为在 $(\eta,z)=(0,0)$ 取同一单位根，$\zeta$ 不改变 $A(0)$。后续恒等式在 $\mathbb C((z))[[\eta]]$ 中逐层理解。固定 $\eta$ 次数时，代入 $zU/V^r$ 的通常正幂级数可按 $z$ 的阶收敛，因所用正层系数的负幂各有有限下界。

给定第 $l\ge1$ 层以前的解满足 (2256)，暂将后续层置零。则第一行误差的权至少为 $H_0$，因为所有含 $z$ 项均满足此界，纯 $\eta$ 项的变化含 $V-1$。第二行误差的权至少 $\beta$，由 G2255。第 $l$ 层只用首层导数矩阵。对 $U,V$ 两列，矩阵各项的权下界依次为
$$
          \begin{pmatrix} H_0 & 0\\ \beta & \beta\end{pmatrix}.
$$
左下项权恰为 $\beta$，右上项权恰为零，由 $G(0,z)$ 的首项与 $pA(0)\ne0$。故行列式权恰为 $\beta$。用 Cramer 法则求整项 $\eta^l(U_l,V_l)$，两列的权下界分别为零和 $H_0$，归纳得证。按层取系数时两端均保留 $\eta^l$ 的权。

## G2256b　允许的单项式

结合 G2254b，写 $\eta^l z^{-b}=T^b w^{-c}$，其中 $b\ge1,\ c=l-rb$。则
$$
 \begin{array}{c|cc}
                  & c & b\\ \hline
        U-\zeta   & c\ge1 &1\le b\le Nc\\
        V-1       & c\ge1 &1\le b\le Nc-H_0 .
 \end{array}                                                  \tag{2256a}
$$
权直接化为 $Nc-b$。所以这两个级数在 $T,1/w$ 中无负幂，对每个 $1/w$ 次幂只需有限个 $T$ 次幂。
