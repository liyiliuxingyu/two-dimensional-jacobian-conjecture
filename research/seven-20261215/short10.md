# 剩余四次参数的一对短式

## G147a　以重根组为中心的次数界

只处理 [G146c](heavy10.md) 余项。保留 $p=3b+1,\ q=2b+1,\ b\ge1$。在 [G141a](top10.md) 的有限 $z$ 多项式图上，$X,Y$ 关于 $t$ 次数为 $4p,4q$，总次数也分别为 $4p,4q$，因为顶权 $\lambda=1$。

G146a 的重三根组的平均中心在绕 $z$ 一圈后不变，故它在无穷为整数幂的 Laurent 级数。取其多项式部分 $h(z)$，次数至多一。置 $T=t-h(z)$。被丢掉的部分为 $O(1/z)$，严格低于 G146c 的 $-b/p$ 次幂，故 $T=z^{-b/p}\xi$ 下的两首式不变。即
$$
          X\sim z A_0(\xi),\qquad Y\sim z^{q/p} B_0(\xi)
$$
按一般 $\xi$ 读取首项。$A_0,B_0$ 次数为 $3p,3q$，前者在零非零，后者在零恰一次消失。这里用到 (146) 的简单根与旋转。令 $T^i z^k$ 为换元后的任一非零项，分别有
$$
 \begin{array}{c|cc}
 &\text{总次界}&\text{重根组的界}\\ \hline
 X & i+k\le 4p & pk-bi\le p\\
 Y & i+k\le 4q & pk-bi\le q .
 \end{array}
$$
同权的不同项在变动 $\xi$ 上不会抵消。由两界得 $X,Y$ 关于 $z$ 次数恰为 $p,q$，这两个最高次项分别为非零常数乘 $T^{3p}z^p,T^{3q}z^q$。非零性也由 $A_0,B_0$ 的次数给出。$X$ 有非零 $z$ 项，$Y$ 有非零 $Tz$ 项，二者分别对应 $A_0(0),B_0'(0)$。

## G147b　倒数坐标与平移

先置 $W_0=T^3z,\ V=1/T$。上述单项式变为 $V^{3k-i}W_0^k$，当 $k\ge1$ 时
$$
\begin{aligned}
     3k-i&\le 3-\lceil(k-1)/b\rceil\quad\text{对 }X,\\
     3k-i&\le 2-\lceil(k-1)/b\rceil\quad\text{对 }Y.
\end{aligned}
$$
当 $k=0$ 时只给 $V$ 的非正幂。由 G147a，最高的 $V$ 幂为三和二，系数都为 $W_0$ 的非零常数倍。为去掉负幂，利用顶单根组给出的仿射分量 $C$。

由 [G144](leaf_extra10.md) 及 $r=1,\lambda=1$，在 $C$ 附近有
$$
        T=c_1 z+c_0+c_{-1}/z+c_{-2}/z^2+u/z^3 ,
                 \qquad c_1\ne0 .
$$
$u$ 限制到 $C$ 为仿射参数。这里 $c_1$ 是顶单根与顶重三根之差。令 $u$ 固定，按 $T$ 反解 $z$，可写成
$$
       T^3z=\Phi(T)+\kappa u+\kappa_0+O(1/T),\qquad
       \Phi(T)=\alpha T^4+\beta T^3+\delta T^2+\eta T .
$$
其中 $\alpha=1/c_1$，$\kappa=-c_1^2\ne0$。确实固定 $T$ 对 $u$ 求导给出 $\partial_u z=-z^{-3}/(c_1+O(z^{-2}))$。故
$$
         W=W_0-\Phi(T),\qquad
         z=V^3W+\eta V^2+\delta V+\beta+\alpha/V
$$
使 $(V,W)$ 成为 $C$ 一般点的局部坐标，$C$ 在此为 $V=0$。把 $W_0=W+\Phi(1/V)$ 代入，所得 $X,Y$ 是 $V$ 的 Laurent 多项式，系数为 $W$ 的多项式。由 $C$ 上一般点处正则，所有负幂均消去。因平移式只含 $V$ 的严格负幂，$V$ 的最高次项中 $W_0$ 只需换成 $W$，且各个非负次系数的次数上界仍由上面的界给出。

为避免与曲线记号混淆，以下 $P,Q,B,C_2,E$ 都表示单变量 $W$ 的多项式。分别将两个目标函数乘非零常数，便得到
$$
\begin{aligned}
       X&=P+V B+V^2 C_2+V^3 W,\\
       Y&=Q+V E+V^2 W,\\
       &\deg P=3b+1,\qquad \deg Q=2b+1,\\
       &\deg B\le2b+1,\qquad \deg C_2,\deg E\le b+1 .
\end{aligned}
$$
等号的两个次数由 G142b 及 $W$ 在 $C$ 上为仿射参数给出。

## G147c　四条系数方程

$dt\wedge dz=dT\wedge dz=-V\,dV\wedge dW$，故 $X_VY_W-X_WY_V$ 为非零常数乘 $Vz$。直接比较 $V^4$ 的系数 $W$，该常数为一。于是
$$
           X_VY_W-X_WY_V=V^4 W+\eta V^3+\delta V^2+\beta V+\alpha .
$$
比较余下四个系数，撇号均指 $W$ 导数，得
$$
\begin{aligned}
 BQ'-EP' &=\alpha,\\
 BE'+2C_2Q'-2WP'-EB' &=\beta,\\
 B+2C_2E'+3WQ'-2WB'-EC_2' &=\delta,\\
 2C_2+3WE'-2WC_2'-E &=\eta .
\end{aligned}
$$
特别 $\alpha\ne0$ 保证 $(P,Q)$ 为浸入对。最后一式逐次确定 $E$，若 $C_2=\sum c_i W^i$，则
$$
       E(0)=2c_0-\eta,\qquad
       [W^i]E=\frac{2(i-1)}{3i-1}c_i\quad(i\ge1).
$$
中间两式依次给 $Q',P'$ 的表达式，除以 $W$ 时须保留在零处的整除条件。第一式还须是非零常数。该系统是对任意 $b$ 的必要条件，尚未由它排除 G146c 的剩余族。
