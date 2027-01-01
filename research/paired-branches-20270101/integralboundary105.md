# 判别式余量的整数修正

## G7082a　恰好多出的偶数

记
$$
    c(N,\lambda_*)=\#\{j:1\le j<N,\
                    U(j)=\lfloor j\lambda_*\rfloor<j\lambda_*\}.
$$
因为 $\lfloor j\lambda_*\rfloor\le U(j)\le j\lambda_*$，只有在上式的下标才有 $\lceil U(j)\rceil=\lceil j\lambda_*\rceil-1$，其他下标两个向上取整相同。故
$$
\begin{aligned}
    a_{P,O}+\Lambda_O&\ge \mathcal B(N,\lambda_*),\\
    \mathcal B(N,\lambda_*)&=
       N-2\sum_{j=0}^{N-1}\{-j\lambda_*\}+2c(N,\lambda_*).
\end{aligned}
$$
第一部分正是 G7079，第二部分是此前没有保留的整数修正。公式对负高度也成立。

## G7082b　一个严格改进的例子

取 $N=2,\ \lambda_*=1/3$。三点的纵坐标都是零，$U(1)=0$，所以 $c=1$。单靠 G7079 只有 $2/3$，本章给 $8/3$。取两个不同非零常数根时，恰得两个轨道点和 $2/3$ 的有序根差损失。

若 $\lambda_*$ 的分母 $s$ 整除 $N$，上下端点都在直线上，整个上凸壳等于直线，$c=0$。若 $N\equiv1\bmod s$，到 $N-1$ 的部分仍等于直线，故 $c$ 也为零。这涵盖原目标的两类点数，符合 G7046。
