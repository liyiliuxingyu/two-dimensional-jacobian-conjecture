# 两个目标的最低权多项式完全相同

## G2217a　先核对输入

沿用 [G317](../contact-20261220/cover20.md) 的全部两图假设，置
$$
 \begin{gathered}
 N=d(n+1)+2,\quad m=N-d,\quad K=Nn+1,\\
        p+q-1=rK+n,\quad\beta=N(p+q-1)+1,\\
 H(L,w)=R(L)+L^Nw,\quad R(0)=\alpha\ne0,\\
       \Phi(T)=T^N R(1/T),\quad w=T^m Z-\Phi(T).
 \end{gathered}
$$
令 $P(w)=X(0,w),Q(w)=Y(0,w)$，次数分别为 $p,q$。对非零项 $x_{ij}L^iw^j$，$i>0$，定义权 $i+N(p-j)$，最小值记 $H_X$。对 $Y$ 用 $q$ 定义 $H_Y$。记 $z=L/w^r$，首式 $w^p A(z),w^q B(z)$ 中 $A,B$ 的首个非常数项次数同为 $\lambda$。由 [G327a](../contact-20261220/far20.md) 的第一段，两者均介于 $Nr+1$ 与 $\lambda(Nr+1)$ 之间，$3\lambda\le K$。因此都严格小于 $\beta$。本卷不把这组方程当作一般反例的必要条件。

## G2217b　未选根就能看见的相等

取不定元 $z$。在 $L=u z,w=-\alpha u^{-N}$ 处写
$$
 D_X(z)=
 \frac{\sum_{i+N(p-j)=H_X,\ i>0} x_{ij}(-\alpha)^j z^i}
      {p\, [w^p]P\cdot(-\alpha)^p} ,
$$
以同样方式定义 $D_Y$。两者均非常数，且常数项为零。则
$$
       \boxed{\qquad H_X=H_Y=:H_0,\qquad
                     D_X(z)=D_Y(z)=:D(z).\qquad}             \tag{2217}
$$
此处 $H_0$ 是实际最低权，以后不使用 G2182 的同名数值下界。

确实，置 $W=-u^Nw/\alpha$，用 $[w^p]P\cdot(-\alpha)^p u^{-Np}$ 及相应的另一式分别除两个目标。所得两多项式在 $W=1$ 的 $W$ 导数首项为 $p,q$。对 $z$ 的导数首项为 $pD_X' u^{H_X}$ 与 $qD_Y'u^{H_Y}$。而两者关于 $z,W$ 的雅可比行列式含因子
$$
                 u^{Np+Nq+1-N}=u^\beta ,
$$
因为 $H(u z,-\alpha u^{-N}W)=R(u z)-\alpha z^N W$ 无负幂。比较较低阶的导数，先得两权相等，再得两导数相等。零常数项给出 (2217)。这没有在某个特定代数根上除以可能为零的系数。
