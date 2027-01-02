# 下标是小整数与素数幂的积

## G4433a　拟证的参数结论

记 $(A)_j=A(A+1)\cdots(A+j-1)$，取
$$
          H_M(A,C;X)=\sum_{j=0}^M\binom Mj
                                          \frac{(A)_j}{(C)_j}X^j.
$$
设 $\pi\ge5$ 为素数，$\nu=\operatorname{ord}_\pi$，$\nu(0)=+\infty$。置
$$
   P=\pi^b,\quad b\ge1,\quad g=(\pi-1)/2,\qquad
   M=cP,\quad 1\le c\le g,\quad n=2M+\epsilon,\quad C=\tfrac12+\epsilon ,
$$
其中 $\epsilon=0,1$。设 $A,A'$ 为不同有理数，$\nu(A)=-s<0,\ \nu(A')\ge-s$。目标是证明两个 $H_M$ 在复数域中无共同根。这里的 $c$ 与上面的指数、曲线常数无关。

## G4433b　为何需要超过一条下边的论证

当 $c=1$，[G4362](../quartic-support-20261230/primepower71.md) 与 [G4363](../quartic-support-20261230/strictedge71.md) 证明第一个多项式在有理数域不可约。复核因子下标时，令各因子的最低权下标各取两端。乘积两端分别是对应下标之和，因为达到该最小或最大下标的最低权项对唯一。总式两端为 $0,M$，故每个因子的常数项和最高次项都达到最低权。

当 $c>1$，下边两端的横纵差有公因数 $c$。上述论证只能使因子次数被 $P$ 整除。因此这里直接研究共同因子，不要求各自不可约。
