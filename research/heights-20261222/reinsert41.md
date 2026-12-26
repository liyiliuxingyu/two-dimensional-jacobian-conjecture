# 在新节点逐个取出曾减去的项

## G1427a　先看严格高于临界阶的项

设 $\rho_1$ 为一个仍在严格外积区间的节点，即
$$
      E=E(\rho_1),\qquad \beta=(1-\rho_1)/E<S,
      \qquad [t^{-pE}]P=\Phi(z)=c H(z)^p .
$$
这里 $\deg H=m$，使用从旧段进入的左斜率。由 G1426b，$T_\alpha$ 在该图上极阶为 $\beta E$，其首项在无穷为一次。利用
$$
             PQ=T_\alpha+\sum_{\lambda>\alpha}
                                 c_\lambda P^{\lambda/p}
$$
从 $\lambda=S$ 向下，依次处理 $\lambda>\beta$ 的项。尚余的最大 $\lambda$ 严格占优，其首项为非零常数乘 $H^\lambda$。初始 $PQ$ 的系数有理，故这一幂必有理。将 $P$ 除以新节点的首式按 $t$ 展开，得该减项的其余各系数也有理。归纳得到
$$
       \lambda\in\Lambda,\quad\lambda>\beta
         \quad\Longrightarrow\quad
                      H^\lambda\in\mathbb C(z) .              \tag{1427}
$$
此处在无穷的 Laurent 或 Puiseux 展开中比较，再识别为有理函数。没有要求 $\lambda=\beta$ 的幂有理。

## G1427b　临界阶的系数

减毕得到 $T_\beta$。它的极阶至多为 $\beta E$，因外积非零恰有该阶。设首系数为 $F_1(z)$，它已经是有理函数。比较外积的该阶项，
$$
         F_1'-\beta\frac{H'}{H}F_1=-K/(pE) .                 \tag{1427a}
$$
有限极点不可能存在，因为最低项系数含负整数减去非负数。故 $F_1$ 为多项式。每个 $H$ 的根处它都有一个单零，比较常数项即知该根重数不能是 $1/\beta$。
