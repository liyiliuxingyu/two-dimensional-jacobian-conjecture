# 两个横坐标不能总成比例

## G1289a　变量分离的方程

保留 G1285 的零极限，暂设在 $k(C)$ 中 $R=c(z)X$，$c\in k^\times$，且 $d_Z>1$。若 $c$ 为常数，行列式给 $S=Y/c+\eta(X)$，用纵首两项如 G1258 得 $\eta$ 有理，违反 $d_Z>1$。所以 $c$ 非常数。

由 $dX\wedge dY=dR\wedge dS$，在独立变量 $t,z$ 中
$$
              (1-zc)X_z=zc'X-ctX_t .
$$
若 $c=1/z$，则 $tX_t=-X$，违反零高度极阶严格小于一。令 $T=t(1-zc)X$，则
$$
                 T_z=-\frac{c}{1-zc}\, t T_t .              \tag{1289}
$$

## G1289b　缩放因子本身代数

在 $t=0$ 的一处取 $T=b(z)t^\rho+\cdots$，$b\in k^\times$。因 $tX$ 在这里为零，$\rho>0$。比较 (1289) 首项，取 $A=b^{-1/\rho}$，有 $A'/A=c/(1-zc)$。令 $s=t/A$，则固定 $s$ 对 $z$ 求导得到 $T$ 的导数为零，故 $T$ 在 $\mathbb C(s)$ 上代数。确实若 $T$ 超越，则 $s,T$ 代数独立，导子在二者上为零就只能是零导子。

置 $H=T/s$，$B=zA$。于是有两个独立的单变量函数域，分别在 $z,s$ 上代数，且
$$
       X=fH,\quad Y=As,\quad R=gH,\quad S=Bs,\qquad
          f=\frac1{A(1-zc)},\qquad g=cf .                    \tag{1289a}
$$
$f,g,A,B$ 都在 $k$ 内，$H$ 在 $\mathbb C(s)$ 上代数。
