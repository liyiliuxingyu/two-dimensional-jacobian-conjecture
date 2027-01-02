# 在固定底圆读出更细截断

## G2905a　下标与相位

置 $n_y=pB,\ u=Y^{n_y}$，用 G245 的纵向展开，记
$$
 \begin{aligned}
 D_\zeta&=\sum_{j>1-n_y}v_j(\zeta Y)^{n_y+j},
                                 &&\zeta^{n_y}=1,\\
 h_v&=\gcd(n_y,\{j>1-n_y:v_j\ne0\}),&& b=B/h_v .
 \end{aligned}                                                  \tag{2905}
$$
这里 $v_j$ 在 $j>1-n_y$ 为常数。这些中心称为细中心，与 G2876 的 $pd$ 个粗中心区分。由最高项和互素性有 $h_v\mid B$，且 $d\mid b$。共有 $pb$ 个细中心，两两距离除以 $|Y|$ 趋于无穷。每个细中心落在相应粗盘的内部，因为 $T=Y^B$，G2876 所取 $\beta$ 避开支撑，且 $\beta>1/B$。

用 $P^{h_v/n_y}$ 为多项式得 $b\mid A_c$，故 $b\mid\alpha,\phi_c,\phi_\infty$。取 $R$ 为 G245 的辅助多项式，则
$$
   R'-\frac{P'}{n_yP}R=1,\qquad R(c)=0,\qquad
        R'(c)=(1-A_c/B)^{-1}.
$$
特别 $A_c\ne B$。

## G2905b　各个根的首项

任选普通底点的相位，取 $\lambda=P(x)^{1/n_y}$，使 (2894) 为 $\zeta Y/\lambda$。按 G245a，
$$
   \Omega=uV=D_\zeta+Y\zeta f(x)+O(1),\qquad
                   f(x)=-\frac{R(x)}{n_y\lambda}.              \tag{2905a}
$$
该估计在避开 $P$ 的根的任一固定紧圆环上成立，在有限开根上理解。用 $Y^{-1}=0$ 处的单根解，无穷逆级数在稍大环带内一致收敛，故切向导数的误差也是 $O(1)$。围绕 $c$ 延拓，首项相位改变 $-pA_c$ 步，因 $b\mid A_c$，所属细中心不变。
