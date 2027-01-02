# 混合导数恰为单项式

## G1271a　常雅可比给出逆元

保持 $Y$ 固定，对 $X$ 求导。由 $F(X,Y)=F(R,S)$ 和行列式 $K$，有
$$
       \partial_X S
       =\frac{P_X(R,S)Q_X(X,Y)-Q_X(R,S)P_X(X,Y)}K .
$$
它在 G1270b 的环 $k[u,u^{-1}]$ 中。再按 $z$ 求导，保持 $u$ 固定，
$$
                          X_z\,\partial_X S=u^e .              \tag{1271}
$$
故 $X_z$ 是 Laurent 环的单位，从而
$$
                 X_z=b(z)u^{-h},\qquad 0\le h<e,
                    \qquad b(z)\ne0 .
$$
这一步也说明系数不能仅由任意首一方程的次数条件得到。若右边的逆微分含分母，就不能这样限制次数。

## G1271b　其余幂次全部分离

令 $j=e-h$。对 $i\ne j$，(1270a) 中 $\frac i e c_i-zc_i'$ 为常数。先减去一个常数，再解齐次方程得
$$
              c_i=A_i+B_i z^{i/e},\qquad A_i,B_i\in\mathbb C .
$$
置 $\xi^e=z,\ v=\xi u$。把第 $j$ 项单独提出，得到
$$
 \begin{aligned}
       X&=\phi(u)+u^{-h}A,\qquad
             R=\psi(v)+v^{-h}B,\\
     \phi(u)&=\sum_{0\le i<e,\ i\ne h}a_i u^{-i},\qquad
     \psi(v)=\sum_{0\le i<e,\ i\ne h}b_i v^{-i} .
 \end{aligned}                                                \tag{1271a}
$$
这里 $A,B$ 是 $k$ 中的非常数函数，与前面的首系数记号分开。由 $dX\wedge dY=dR\wedge dS$ 有 $dA=\xi^j dB$。以下用 $A_0(x)$ 记原来的纵首系数。
