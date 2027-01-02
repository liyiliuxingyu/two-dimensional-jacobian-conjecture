# 三个方向与射影根的两轴阶

## G3549a　零权由方向强迫

继续 G3548，按 G3519 的逆矩阵记 $\mathbf u,\mathbf v$。临界参数在 $0,1,\infty$ 的目标阶方向分别为
$$
                  -\mathbf u,\quad-\mathbf v,\quad\mathbf u+\mathbf v
$$
乘 $d-1$。有负坐标的向量必与 $-(p,q)$ 正比例，且至少有一处。两权都非负，故第三处不可能。前两处中只有一处，因两向量线性无关。必要时用 $1-T$ 换 $T$ 使第二处为负，得 $\rho=0,\ \tau>0$。交换目标坐标后写
$$
 \begin{gathered}
 X=cP^A Q^{-B},\quad Z=c'P^C Q^{-D},\quad M=Ap=Bq,\quad A,B>0,\\
 N=BC-AD>0,\qquad 0<C\le A,\qquad 0\le D<B .
 \end{gathered}
$$
确实 $\mathbf v=(B,A)/N$，$-\mathbf u=(D,C)/N$，再用第三处非负即可。特别 $\tau\le M$。

## G3549b　两轴各有一个整除条件

在每条 $P$ 分量上必须有 $T$ 的极点。若 $A=C$，两项的首系数比含 $Q^{D-B}$，而 $Q$ 沿分量非常数，不可能相消。故极点阶 $i=C/d$。在每条 $Q$ 分量上，若 $T$ 有极点或为单位，则 $X T^d$ 独占最低阶。故 $T$ 有零点。若 $D=0$，$1+(-1)^d Z$ 的剩余值非零，因为 $C>0$。于是零点阶 $j=(B-D)/d$。两者都是正整数，特别 $A,B\ge d$。
