# 在固定辅助变量上看第一项变化

## G599a　另一种展开

用 [G551a](../vertical-20261220/plane28.md) 的函数
$$
   T=\{U,w\}/Z=-2/(L_0 J),\quad
   \operatorname{div}T=\sum_j l_j E_j-\sum_i\lambda_iD_i .
$$
混合型 $l_{E_0}=0,\ l_c=k_c$，奇重型 $l_c=\lfloor k_c/2\rfloor$。置
$$
   N=\deg_y T=\sum_j l_j d_j,\qquad D=B-N-1 .
$$
取一般 $t$ 即得次数公式，此时 $T$ 在仿射线上正则，其零点恰来自各条特殊线。由 (597) 有 $N\ge aL$。混合型 $B-N=d_{E_0}\ge(a+1)L$，奇重型 $B-N=\sum_j(k_j-l_j)d_j\ge(a+1)L$，故 $D\ge1$。

在 $\mathbb C(t)$ 上取 $W^B=w$，并在 $y=\infty$ 反解，选 $\lambda^B=P_B$ 使 $y\sim W/\lambda$。$Y$ 也是有理函数，故有展开。固定 $w$ 求导，由 $J\,dw\wedge dY=dt\wedge dy$ 得
$$
        \left.\partial_t Y\right|_w=-1/(Jw_y).
$$
$J$ 关于 $y$ 的带符号次数为 $-N$，$w_y$ 次数为 $B-1$。在同一展开中比较次数得
$$
      Y=\psi(W)+c(t)W^{-D}+\cdots,\qquad
               \psi(W)=\sum_{j>-D} c_j W^j ,\quad c'(t)\ne0.   \tag{599}
$$
这里 $c_j$ 均为常数，$c(t)\in\mathbb C(t,\lambda)$。并且 $c(t)\lambda^{-D}\in\mathbb C(t)$，因为以 $W/\lambda$ 为首一变量反解即可。这里没有先规定 $\psi$ 的幂次，也允许它为空。

## G599b　有理逆使同一组内无重复

置
$$
      h=\gcd\big(B,\{j:c_j\ne0\}\big),\qquad g=B/h ,
$$
空集时取 $h=B$。$W$ 的 $B$ 次单位根旋转给出 $g$ 个不同的 $\psi$，每组有 $h$ 个旋转。在一组内置
$$
                     Y=\psi(W)+z W^{-D}.                     \tag{599a}
$$
把有理函数 $t=t(w,Y)$ 代入并取 $W=\infty$ 首项。它的 $W$ 指数必为零，剩余为非常值有理函数 $t_0(z)$。事实上把 $z$ 改成 $c(t)+O(W^{-1})$，每个非零有理首系数在非常数 $c(t)$ 上仍非零，结果恰为 $t$。故 $t_0(c(t))=t$。同样 $J=W^{-N}(J_0(z)+\cdots)$，$J_0$ 是非零多项式，由 (593) 中的多项式性得到。

$h$ 次旋转保持 $\psi$，故 $t_0(\xi^{-D}z)=t_0(z)$ 对 $\xi^h=1$ 成立。更强地
$$
                   c(t)^h\in\mathbb C(t).
$$
对每个非零 $c_j$，同一首一变量给 $\lambda^j\in\mathbb C(t)$，故 $\lambda^h\in\mathbb C(t)$，用上段 $c(t)\lambda^{-D}$ 即得。于是 $z\mapsto z^h$ 是 $t_0$ 的有理函数。若 $h,D$ 有公因子，则还须排除同首项的进一步分裂，下一节单独处理。
