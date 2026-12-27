# 从两条曲线转向同一条轴

## G611a　假设和记号

本卷几何部分接续[第二十九卷 G593–607](../reconstruction-20261220/determinant29.md)。保留第二十八卷的情形 I，即二次关系的最高部只有一个投影次数二的因子，$q>2$。这不包含任意投影次数。先研究前卷 (604a) 取等的情形
$$
 B=b+1=mr+1,\qquad m=2a+1,\quad a,r\ge1 .
$$
由 [G605](../reconstruction-20261220/equality29.md) 与 [G607](../reconstruction-20261220/escape29.md)，开面 $X^\circ$ 是仿射平面，$x=t-\gamma$ 是平面坐标。每条真轴 $D_i$ 都在 $x=\infty$，令其极阶为 $R_i$，体积形式的零阶为 $\lambda_i$。有
$$
    \begin{gathered}
       h=a,\quad g=B/a,\quad a\mid r+1,\quad
       A=mg,\quad R_i=\lambda_i,\quad
       \\
       K_i=\deg(w|_{D_i})=\mu_i g,\qquad
                      \sum_i\lambda_i\mu_i=a .
     \end{gathered}                                              \tag{611}
$$
特别 $\gcd(a,r)=1$。

记 $\nu=1$ 或 $2$ 分别表示混合型与奇重型。混合型记 $E'=E_0$，奇重型记 $E'=E_*$。由 G604a，后一型 $k_*=1$。故在两型中 $E'$ 均为重一线。其余特殊线记作 $E_c$，重数 $k_c=\nu l_c$，$\sum_c l_c=a$。称这些线为节点线，包括群阶 $l_c=1$ 的光滑情形。真轴条数恰为节点线条数，因为删尽真轴后 Euler 数为一，见 [G547](../vertical-20261220/axes28.md)。

## G611b　把结式等式用于每条轴

沿用前卷 [G602](../reconstruction-20261220/resultant29.md) 的向量和双线性型 $Q$。一般纤维的向量是 $n=b e+e'$，其中 $e'$ 是 $E'$ 的单位向量。记
$$
        n_i=n(D_i),\quad
        n_{ic}=\nu t_{ic},\quad N_i=\sum_c t_{ic}.
$$
各 $t_{ic}$ 是非负整数。光滑点 $w$ 的限制阶是 $k_c$ 的倍数，在节点原点则用 (548)。由 (602)、(603a)，
$$
       Q(n_i,n)=\frac{K_i}{B} Q(n,n),\qquad
                    Q(e',n_i)=-N_i .
$$
因 $Q(e,n_i)=-a K_i/m$，得到 $N_i=K_i N/B=\mu_i r$。而 $n_c=\nu l_c r$。令 $v_i=n_i-(\mu_i/a)n$，则 $v_i$ 的 $E'$ 坐标为零，并有
$$
                Q(v_i,v_i)
                   =\sum_c\frac{(t_{ic}-l_c\mu_i r/a)^2}{l_c}.
                                                               \tag{611a}
$$
此处奇重型的系数是 $\nu^2/(2k_c)=1/l_c$。
