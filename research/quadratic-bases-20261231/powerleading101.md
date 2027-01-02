# 从余一类的最高系数直接提取根

## G6744a　只用有理函数域

由 G6743，$v_1\ne0$。取最大的 $j$ 使 $v_{aj+1}\ne0$，记 $q=aj+1,\ f=v_q$。将 $i=q$ 代进递推，
$$
          q C'f=a C f',\qquad (f^a/C^q)'=0.
$$
故 $f^a=c C^q$，$c\in\mathbb C^*$。于是 $(f/C^j)^a=c C$。乘以一个适当的复常数，即得 $\lambda\in\mathbb C(T)$ 满足 $\lambda^a=-C$。$C$ 是多项式，故 $\lambda$ 也为多项式。

## G6744b　用最高项逐次降阶

取 $r=\lambda t$，$z=A-r^a$。由面积得到
$$
             (\partial_r+a r^{a-1}\partial_A)u
                         =1/(\lambda A').
$$
如 G6732，逐次减掉常数乘 $\int_0^r(z+s^a)^i ds$。每次最高项由 $A$ 导数为零给出复常数，减去的核只含余一类幂次。故
$$
     u=\sum_{i=0}^j p_i\int_0^r(z+s^a)^i ds,\quad
       p_j\ne0,\qquad
                   \lambda A' \sum_i p_i A^i=1 .
$$
首项非零也可以从核首系数的定号积分直接看出。即使 $j=0$，上述各式仍有效。
