# 去掉底坐标的线性假设

## G4068a　保留分母支撑

回到[G4000](../conjugate-axis-20261230/onepole67.md)和[G4043](../conjugate-axis-20261230/puncture67.md)，仍设分母只有一个素因子
$$
                   f=b^k w+g(b),\qquad
              k\ge2,\quad g(0)\ne0,\quad\deg g<k .
$$
这次 $x$ 是任意平面坐标，$\mathbb C[b,w]=\mathbb C[x,u]$。保持 $g(0)=-1$ 的归一化。由[G4043](../conjugate-axis-20261230/puncture67.md)，用 $\nu=-\operatorname{ord}_{B_1}$ 取极阶，
$$
          \nu(b)=B\ge1,\quad\nu(f)=1,\quad
                   \nu(w)<0,\qquad R=\nu(x)>0 .
$$
这里 $R$ 暂为补线极阶，微分方程的非一次条件保持不变。第一行的一般纤维计算从未要求 $x$ 线性，因为两组平面坐标的外积只差非零常数。

## G4068b　极阶的比较

由[G4005](../conjugate-axis-20261230/chains67.md)，从 $b$ 到 $x$ 取最短链。若 $R<B$，则全部内点极阶严格小于 $B$。否则链内正的最大值会被至少二次的多项式再次放大，违反两邻点给出的等式。第一邻点形如 $c w+P(b)$，$c\ne0$。其极阶小于 $B$ 迫使 $P$ 为常数。它不能就是 $x$，因为 $R>0$。下一顶点形如非零常数乘 $b$ 加上 $w$ 的多项式，极阶恰为 $B$，仍矛盾。因此
$$
                                  R\ge B .
$$
若 $x$ 与 $b$ 同顶点，则极阶直接相等。
