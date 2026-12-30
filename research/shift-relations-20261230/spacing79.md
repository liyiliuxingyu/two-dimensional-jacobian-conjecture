# 线性乘子保持负根的间距

## G4934a　将对数导数写成递减函数

设 $F$ 的全部根为 $-r_1,\ldots,-r_l$，且
$$
            0<r_1<\cdots<r_l,\qquad r_{i+1}\ge \rho r_i,\quad \rho>1 .
$$
系数乘以 $\gamma+j,\ \gamma>0$，得到 $\gamma F+X F'$。在 $X=-x$ 处除以 $F(-x)$，根条件为
$$
              H(x)=\sum_{k=1}^l \frac{x}{x-r_k}=-\gamma .
$$
每个开段 $(r_{i-1},r_i)$ 内 $H$ 严格递减，因各导数为 $-r_k/(x-r_k)^2$。取 $r_0=0$，第一段从零降至负无穷，后面每段从正无穷降至负无穷。每段有唯一解 $s_i$，已给出全部根。

## G4934b　相邻两段直接配对

固定 $1\le i<l$。若 $\rho s_i\le r_i$，则 $\rho s_i<s_{i+1}$。否则 $r_i<\rho s_i<r_{i+1}$。对 $1\le k<l$，
$$
         \frac{\rho s_i}{\rho s_i-r_{k+1}}
                                \ge\frac{s_i}{s_i-r_k}.
$$
确实 $r_{k+1}/\rho\ge r_k$，而两分母同号。$k<i$ 时同正，其余同负。剩下左边第一项为正，右边末项为负。故 $H(\rho s_i)>H(s_i)=-\gamma$。在第 $i+1$ 段由严格递减性仍有 $\rho s_i<s_{i+1}$。
