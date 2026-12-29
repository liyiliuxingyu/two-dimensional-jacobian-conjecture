# 不经开根曲线重建全部有限轴

## G3138a　回到两个第一边高度

以下保留 G3111 的假设，使用 G3112 的唯一正中心。取 $b=3$，$P(x)$ 只有零点零，且 $x=\infty$ 只有一个有限值末组。现在允许 $W=3,6$ 和一切 $r=p-q>0$。仍记
$$
 \begin{gathered}
       L=W/3,\quad B=m+Ln+z_4,\quad m=W+d,\qquad
       \Delta=\gcd(B,W),\quad R=B/\Delta,\quad K=W/\Delta,\\
           s=1/x,\qquad g=x^3y-\beta x-\alpha,\qquad e=2R-K .
 \end{gathered}
$$
由 G3052，$3\mid B$，故 $(\Delta,K)$ 只有 $(3,1),(6,1),(3,2)$。又 $R>K$。这里没有假定所有负标记都是原线。

把 G3111 的无穷图写成
$$
      s=l^R,\qquad g=l^{-K}\eta,\qquad
          (l,\eta)\longmapsto(\zeta l,\zeta^K\eta),\quad\zeta^R=1 .
$$
$U,V$ 都是 $l,\eta$ 的不变多项式，因为 $s^j g^i$ 只在 $Rj\ge Ki$ 时出现。取整张商图 $X_\infty=\mathbb A^2/\mu_R$，在 $l\ne0$ 上坐标环恰为 $\mathbb C[s,s^{-1},g]$。轴 $D_\infty$ 为 $l=0$ 的像，坐标为 $T=\eta^R$。原点像记为 $O$。有
$$
            dU\wedge dV=-R l^{e-1}dl\wedge d\eta .           \tag{3138}
$$
这里 $\gcd(R,K)=1$ 使群在原点以外作用自由。

## G3138b　有限底值的图

在每条负标记处取一张 $\mathbb A^2_{x,t}$。未分歧标记在原坐标中为 $y=C_i(x)+t$，横截四次为 $y=C_i(x)+x^3t$，$C_i$ 采用 G3051 的全部已有前缀，原线 $C_i=0$。依 G3069 的自由代入，两个目标都在图上正则。其外积分别为 $dx\wedge dt$ 和 $x^3dx\wedge dt$。限制到 $x=0$ 的参数次数分别为 $(Lp,Lq)$ 和 $(p,q)$，来自本标记对两个一般目标的根数。

沿公共开集 $x\ne0$ 与上述商图的 $l\ne0$ 粘合，得正规曲面 $\mathcal X$。投影到底 $\mathbb P^1_x$ 可用来检验分离性。不同有限图在 $x=0$ 的两点不可能是同一赋值的两个中心，因为正则函数 $x^3y$ 趋于不同的常数。同图已分离，且无穷图只补在 $x=\infty$，故整个粘合分离。
