# 两组多项式参数沿一条直线相同

## G6336a　一个形式反演引理

设多项式对 $U(X,Y),V(X,Y)$ 的雅可比行列式恒为一，且 $\deg_Y U=N>0$。取形式级数 $A(s,v),B(s,v)\in\mathbb C[v][[s]]$，假定
$$
      A_s B_v-A_v B_s=J(s)\in\mathbb C[[s]],\qquad
        \deg_v [s^i]A\le N\quad(i\ge0).
$$
设存在常数 $c,\alpha,\beta$，$\alpha\ne0$，使
$$
       (A,B)(0,v)=(U,V)(c,\alpha v+\beta),
                   \qquad \deg_Y U(c,Y)=N .
$$
则有唯一形式解
$$
       (U,V)(X,Y)=(A,B)(s,v),\qquad
       X(0,v)=c,\quad Y(0,v)=\alpha v+\beta
$$
在 $\mathbb C[v][[s]]$ 内。这个解满足 $X\in\mathbb C[[s]]$，$Y=a(s)v+b(s)$。

## G6336b　逐阶存在性

先只解出多项式系数。若至 $s^{i-1}$ 已有解，$i\ge1$，在第 $i$ 阶须解的线性系统系数矩阵恰为 $U,V$ 在 $(c,\alpha v+\beta)$ 的 Jacobi 矩阵。行列式恒为一，故逆矩阵的各项都是 $v$ 的多项式，解存在且唯一。每一阶的残差也是多项式，因为原方程为多项式。到此尚未控制所得系数的次数。
