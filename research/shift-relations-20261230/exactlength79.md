# 局部自由模给出精确长度

## G4961a　结果式和原点

消去 $X$ 得
$$
          P=\operatorname{Res}_X(AX-D,3hX^2+2rX+k)
                    =kA^2+2rAD+3hD^2=A^2p .
$$
这是非零多项式，次数为 $4j+\kappa$。按 $w-\alpha$ 局部化 G4959 的左边，设底环为 $O=K[w]_{(w-\alpha)}$。若 $\alpha=0$，模 $w$ 时 $U_X=k(0)\ne0$，局部长度为零。此处局部模有限，因而可用 Nakayama 引理。对应 $P$ 在原点恰有二阶零点。

若 $A(\alpha)\ne0$，令 $X=D/A$ 即得商 $O/(p)$，长度正是 $\operatorname{ord}_\alpha P$。

## G4961b　两系数同时为零的纤维

若 $\alpha\ne0,\ A(\alpha)=0$，则 $3h$ 是单位。令 $u=1/(3h)$，$O[X]/(U_X)$ 是以 $1,X$ 为基的秩二自由模。乘以 $AX-D$ 的矩阵及其行列式为
$$
             \begin{pmatrix}-D&-kuA\\ A&-D-2ruA\end{pmatrix},
               \qquad D^2+2ruAD+kuA^2=uP .
$$
其余核恰是所求局部商。由离散赋值环上的初等因子分解，长度为行列式的赋值，含 $D(\alpha)=0$ 的情形。

有限维模按互异特征值分解为乘 $w$ 的广义特征空间，剩余域均为 $K$，所以局部长度相加就是维数。减去原点的两阶后得到
$$
                               \deg g=\kappa+4j-2 .
$$
