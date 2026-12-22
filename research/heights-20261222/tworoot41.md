# 分裂情况下的一次系数和常数项

## G1393a　沿原仿射直线反演

在 (1389)，仍选一般 $Q=v$ 在 $X=0$ 的两支 $Y_i(X)$。当 $X\to0$ 时
$$
        T=-\gamma-\kappa X+X^3Y_i,\qquad
            w=T^3/X-\Delta T^2-\beta T .
$$
$\gamma\ne0$，故可用 $1/w$ 在两支各自反演，得到 $s\to-1/\gamma$。两支给出不同的 $s$，因为 $s,w$ 唯一确定 $X,Y$。由
$$
  \frac1s+\gamma+\frac{\kappa}{s(\Delta+\beta s+w s^2)}
                =\frac{Y_i}{[s(\Delta+\beta s+w s^2)]^3}
$$
左端在 $1/w=0$ 处对 $s$ 的导数非零，右端为 $O(w^{-3})$，故 $s_1-s_2=O(w^{-3})$。因此
$$
      -F/(2G)\longrightarrow-1/\gamma,\qquad
      E-F^2/(4G)=v-G(s_1-s_2)^2/4=O(1).
                                                               \tag{1393}
$$
只要知道 $F,G$，$E$ 便由 $F^2/(4G)$ 的多项式部分确定至多差一个常数。

## G1393b　由一次系数恢复 $F$

由 $\deg G=6,\deg F\le6$，(1391) 给 $S_1'=O(w^{-11})$，故 $S_1$ 减常数并乘 $G^2$ 后次数至多二。因 $G(0)=d_3(0)=0$，这个分子的常数项为零。写
$$
                  S_1=C+\lambda(Aw^2+B w)/G^2 .
$$
微分并比较得到
$$
       (2Aw+B)G-2(Aw^2+B w)G'=2w F-\beta G .
$$
由 $F(0)=\beta G'(0)$ 和 $G'(0)\ne0$，比较 $w$ 项得 $B=-\beta$。故
$$
       \boxed{\quad F=A G+(\beta-Aw)G',\qquad A\ne0 .\quad}    \tag{1393a}
$$
非零性由 (1393) 和 $\deg G=6$ 得到。这里 $A$ 是本节的常数，并非矩形长边。
