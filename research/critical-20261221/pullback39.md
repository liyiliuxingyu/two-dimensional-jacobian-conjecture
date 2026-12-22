# 直接在多项式环内拉回两次

## G1171a　首项矩阵的逆也有多项式系数

略去下标 $i$，(1170) 的首项给
$$
                pP'R-2PR'=\kappa_* .
$$
存在唯一展开
$$
       X=x+\phi/s+\psi/s^2+\cdots,\qquad
       T=s+g+h/s+\cdots,\qquad U=P(X)T^2,\quad V=R(X)T^p .
                                                               \tag{1171}
$$
所有系数在 $\mathbb C[x]$ 内。确实将两式各除以最高 $s$ 次幂，待求的是 $(X,T/s)$，初值为 $(x,1)$。每次的新系数左乘
$$
             \begin{pmatrix}P'&2P\\ R'&pR\end{pmatrix},
$$
其行列式恒为 $\kappa_*$。由唯一性， $X,T$ 在 $(x,s)\mapsto(-x,-s)$ 下同时变号，$\phi$ 为偶式，$\psi,g$ 为奇式，$h$ 为偶式。

## G1171b　雅可比的第二项

按链式法则
$$
     T^{2m}(X_x T_s-X_s T_x)=s^{2m}(1-s^{-2})^{2m+1}.
$$
比较相对一、二阶系数，得到
$$
 \begin{aligned}
    &\phi'+2mg=0,\qquad
      ph+\psi'+\phi g'+m(2m-1)g^2+2mg\phi'=-(2m+1).
 \end{aligned}                                                \tag{1171a}
$$
令 $J=\psi+g\phi$。于是
$$
                       h=mg^2-\frac{J'+2m+1}{p}.
$$
这些恒等式不需要在 $P$ 的零点除以 $P$，也未对两端作相同规范化的假设。
