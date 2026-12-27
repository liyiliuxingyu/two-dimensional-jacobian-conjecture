# 四次首式与一次增长的中心

## G1636a　第二个代数命题

设
$$
 \begin{gathered}
  P=s^3D+s^2A+sB+C,\qquad Q=s^2H+sF+E \quad\text{属于 }\mathbb C[s,w],\\
 \deg_w D=6,\quad\deg_w H=4,\quad D,H\text{ 首一且均在零消失},\\
 [P,Q]_{s,w}=\lambda(w s^4+e s^3+d s^2+c s+a),\qquad\lambda\ne0,\\
 F(0)=eH'(0),\qquad \deg F\le5,\quad\deg E=6,\quad
                       \deg A\le7,\quad\deg B\le8 .
 \end{gathered}                                               \tag{1636}
$$
则不存在这样的多项式。这里 $a,c,d,e$ 均为复常数。这个情形的平方完成余项只须满足
$$
                     E-F^2/(4H)=O(w^2).                      \tag{1636a}
$$
事实上这已由条件推出。若左边次数 $h>2$，则 $h\le6$。照 G1635b 取 $\rho=h/2-2\le1$，外积右边次数至多 $5+\rho$，而 $L+h-1\ge5h/2-1>5+\rho$，同一个半整数重数矛盾成立。故必有 $\deg F=5$。

## G1636b　最高项

设 $H=w^4+u w^3+h_2w^2+h_1w$。有 $3DH'-2D'H=\lambda w$，故 $h_1\ne0$。伸缩 $w$ 并重新首一化使 $u=0$ 或十二。此操作保留 (1636)，因为若换 $w=\alpha w'$，新的 $e$ 为 $e/\alpha$，而新 $F(0),H'(0)$ 分别除以 $\alpha^4,\alpha^3$。
