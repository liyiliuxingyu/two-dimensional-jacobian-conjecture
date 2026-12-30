# 边界为零的短区间估计

## G4124a　上界来自递推

置 $y_j=|v_j|,\ u_j=j+(C+1)/2$，于是 $l_j\le u_j$ 且 $u_j+u_{j-1}=A_j$。在 $I_1$ 上取
$$
        S=\sum_{j=L}^{M-1} y_j^2,\qquad
        E=\sum_{j=L-1}^{M-1}(y_{j+1}-y_j)^2 .
$$
两数都正。把 G4123 的下界代入 G4122 的实部和，以 $2u_j y_j y_{j+1}$ 控制每条相邻项，再展开平方得
$$
         u_{L-1} E\le\sum_{j=L-1}^{M-1}u_j(y_{j+1}-y_j)^2
                           \le D_*^2 S/A_L .
$$
两个边界处 $y_{L-1}=y_M=0$，端点的对角项仍要保留两侧的权重。

## G4124b　下界来自两端

设 $j=L-1+i$，$1\le i\le r-1$。从两端把相邻差相加，Cauchy 不等式给
$$
          y_j^2\le i E_{\rm left},\qquad
          y_j^2\le(r-i)E_{\rm right},\qquad
                      E_{\rm left}+E_{\rm right}=E.
$$
第一式乘 $r-i$，第二式乘 $i$，相加再除以 $r$，得 $y_j^2\le i(r-i)E/r\le rE/4$。总共不到 $r$ 项，所以 $4S\le r^2 E$。合并上界，有必要条件
$$
                         4u_{L-1} A_L\le r^2 D_*^2 .
$$
