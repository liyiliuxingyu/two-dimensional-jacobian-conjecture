# 归一化和符号变换

## G4741a　选用只含一次和零次的两列

取 $N=6T^2-1,\ h=1/(2T-1),\ b=3/h$。令
$$
       F(x,y)=\sum_{i,j} f_{ij}x^i y^j,
          \qquad f_{ij}=(-1)^{i+j}d_{ij}/h,\quad Z=(1-x-y)^2 .
$$
只在所需的下降量上递推。由 G4717，若 $k=2i+Dj$，则
$$
 [x^i y^j]\big((1-2N+k)F^2+2bZF+(3/h^2)Z^2\big)=0 .
$$
取 $f_{00}=1$，允许在分母非零时把这条形式递推延长到 $k\ge N$。那时不再用 G4717b 恢复 $P$ 的系数。

## G4741b　显式保留头部

按 $y$ 的零次和一次写
$$
\begin{split}
   F_0&=1-(2+\delta)x+(1+\delta+\eta)x^2-\sum_{i\ge3}G_i x^i,\\
   F_1&=-(2+\zeta)+(2+\zeta+\mu_*)x-\sum_{i\ge2}H_i x^i .
\end{split}
$$
这里 $F_j=[y^j]F$，$G_i=-f_{i0},\ H_i=-f_{i1}$。$\mu_*$ 是 $f_{11}-2-\zeta$，与 G4717 的输入系数 $\mu$ 无关。取 $\Delta A_i=A_i-A_{i-1}$，二阶差按同一方向再取一次。
