# 第一族的输入和要比较的商

## G4610a　固定一条共同边

取有理参数 $A,A'$ 和整数 $M\ge1,\ \epsilon\in\{0,1\}$。置
$$
    H_M(A,C;X)=\sum_{k=0}^M\binom Mk (A)_k X^k/(C)_k,\quad
            C=\tfrac12+\epsilon,\quad n=2M+\epsilon .
$$
$\pi\ge5$ 为素数，$\nu=\operatorname{ord}_\pi,\ \nu(A)=\nu(A')=-s<0$。令 $\tau=\pi^s,\ u=\tau A,\ v=\tau A'$。本组考虑 [G4479](../digit-edges-20261230/smallbound73.md) 的同时例外
$$
                     2n+1\equiv0,\qquad u+v\equiv0\pmod\pi .
$$
以 $\bar u,\bar v$ 表示余数。仍用 G4608 的 $F,G,W,K$，$B=\gcd(F,G)$。令 $l=\nu(2n+1),\ t=\nu(u+v+2M\tau)$，允许 $t=\infty$。

## G4610b　下标记号

假设 $B$ 具有 [G4459](../digit-edges-20261230/front73.md) 的第一族下边。沿 [G4587](../punctured-graphs-20261230/digits74.md)，记
$$
 \begin{gathered}
  P_j=\pi^j,\quad D_j=(P_j-1)/(\pi-1),\quad
   N_j=\lfloor n/P_j\rfloor,\quad n_j=N_j\bmod\pi=2c_j+\delta_j,\\
  \delta_j=0,1,\qquad g=(\pi-1)/2,\quad h_j=g+\delta_j .
 \end{gathered}
$$
设边来自第 $i$ 位，$P=P_i,\ \sigma=D_i/P$，步长为 $P$。由 [G4602](../punctured-graphs-20261230/halfdigit74.md)，$i\ge l\ge1$ 且 $n_i\ne g$。设
$$
              H=\frac{W}{2T_0 FG}=\frac{\theta F}F-
                        \frac{\theta G}G+\frac{(u-v)Z}{2T_0} .
$$
