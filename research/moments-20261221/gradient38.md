# 作为梯度的矩映射

## G1094a　最小次数的模型

现在取一般的
$$
 \begin{gathered}
 n=rd,\quad m=kd,\quad d,r\ge2,\quad k\ge1,\quad (k,r)=1,\\
   H(T)=H_0(T^d),\qquad H_0(Y)=\sum_{j=1-r}^k h_j Y^j,\quad h_k\ne0 .
 \end{gathered}                                                \tag{1094}
$$
仍满足 G1084 的截断下界。这里特别假设 $d=\gcd(n,m)$ 也是所有支撑的公因子。定义
$$
 \begin{aligned}
    G(X)&=\sum_{j=1-r}^k \frac{r h_j}{r+j}X^{(r+j)/r},\\
    F_b(w)&=w^r+\sum_{j=0}^{r-2} b_j w^j,\qquad
    \phi_l(b)=[w^{-l}]G(F_b),\quad \phi=\phi_1 .
 \end{aligned}
$$
因 $G'(X)=H_0(X^{1/r})$，$\partial_{b_j}\phi=[w^{-1-j}]H_0(F_b^{1/r})$。所以 $\phi$ 的临界点就是这套 $r-1$ 个矩同时为零的解，包含最后一个矩。给 $b_j$ 权 $r-j$，则 $\phi_l$ 最高权至多 $r+k+l$。

## G1094b　原来的大矩

同样取 $\mathcal L(U)=[v^{-1}]G(U)$。由于 $H(U^{1/n})=H_0(U^{1/r})$，有
$$
                 d\mathcal L=\sum_{i=0}^{n-2} M_i\,du_i .
$$
因而按 (1084) 取指定的 $\tau$ 时，条件正是 $d\mathcal L=\tau\,du_{n-2}$，作为系数空间上该点的余切向量相等。此处不是沿一条曲线求导。
