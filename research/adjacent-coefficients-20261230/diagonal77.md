# 对角算子的共轭公式

## G4814a　两种分母

在 $(m,H)=(M,L)$ 或 $(M-N,L-N)$ 时，令 $\mathcal L$ 为对角算子，乘子
$$
                 \lambda_k=H/(H-k),\qquad 0\le k\le m+5 .
$$
$H-k$ 的下界为正常数乘 $q$，以下用向前差分 $\Delta$。直接归纳得
$$
 q^i\Delta^i\lambda_k
         =\frac{q^i H i!}{(H-k)(H-k-1)\cdots(H-k-i)} .
$$
对 $0\le i\le4$，在所需的下标上，以上乘子为 $O(1)$，相邻差为 $O(1/q)$。

## G4814b　去掉多项式因子

记 $D_i$ 为乘子 $q^i\Delta^i\lambda_k$ 的对角算子，$T_r A=s^{-r}\mathcal L(s^r A)$。对 $0\le r\le4$ 有
$$
             T_r A=\sum_{i=0}^r(-1)^i\binom ri U^i D_i A .
$$
确实，对单项式 $A=x^k$，左边先展开 $(1-x)^r$，再对第 $j$ 项用
$$
             \lambda_{k+j}=\sum_{i=0}^j\binom ji\Delta^i\lambda_k .
$$
交换求和即得上式。超出截断次数的部分直接舍去，不会回流到低次。
