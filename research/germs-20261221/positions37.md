# 用各层的中心作变量

## G1030a　根的坐标

对结点 $x$ 的每个子簇引入变量 $u_{x,i}$，加上
$$
       \sum_i k_i u_{x,i}=0,\qquad
                       u_{x,i}\ne u_{x,j}\quad(i\ne j) .
$$
先把它们当作独立于 $t$ 的参数，最后用隐函数定理取为幂级数，互异指常数项互异。对每个末梢 $l$，令
$$
      v_l=\sum_{(x,i)\ \text{通向 }l}t^{R_x}u_{x,i},
              \qquad A=\prod_l(v-v_l).
$$
分离阶立即正确，$A$ 的次高项为零。在结点 $x$ 内减去通向该结点的先前各项，将距离除以 $t^{R_x}$，记此时的坐标为 $z$，内部根的首一乘积为 $G_x(z)$。写
$$
     G_x=\prod_i G_{x,i},\qquad
        G_{x,i}(z)=t^{k_i\delta}G_y((z-u_{x,i})/t^\delta)
$$
当子簇继续至 $y$ 时如上，单根则直接取 $z-u_{x,i}$。因而 $G_x|_{t=0}=F_x=\prod_i(z-u_{x,i})^{k_i}$。

## G1030b　外部根的贡献

首结点可用所有 $j\in\mathcal J$；其余结点只用严格小于母结点指数的 $j$，记此集合为 $S_x$。令 $U_{x,j}$ 为下面递推的外部因子，首结点取一。对从 $x$ 的第 $i$ 簇进入的 $y$，在新坐标 $w$ 中取
$$
     U_{y,j}(w)=
     \left(U_{x,j}(z)\prod_{\nu\ne i} G_{x,\nu}(z)^{\alpha_j}
                   \right)_{z=u_{x,i}+t^\delta w} .            \tag{1030}
$$
各幂的取法及其正则性如下节。
