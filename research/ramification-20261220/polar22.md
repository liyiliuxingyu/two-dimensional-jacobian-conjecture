# 任意横截次数的局部交数

## G381a　先选单支方程

沿用 [G368](../orbits-20261220/crossing21.md) 的有限中间正规化 $h:W\to Y=\mathbb A^2$。固定一条真正分歧的轴 $C\subset W$，横截指数 $e>1$，到目标曲线 $B$ 的正规化次数 $f$。在 $P\in C$ 固定像的一个参数 $\alpha$，只取由此给出的那条约化分析支 $B_\alpha$。记

- $r$ 为此支重数，$\delta_\alpha$ 为单支的正规化余长，不含和任何其他支的交数；
- $k$ 为 $C$ 的参数到 $B$ 的正规化参数在 $P$ 处的局部次数；
- $j$ 为 [G53](../levels-20261214/quarter6.md) 光滑循环统一化的阶，原点外作用自由。

取一般第一坐标 $x$，像支在坐标 $x,y$ 下有本原参数 $x=\tau^r,\ y=Y(\tau)$。设 $F(x,y)$ 是关于 $y$ 的首一 Weierstrass 方程，次数为 $r$。有
$$
                 \operatorname{ord}_\tau F_y(\tau^r,Y(\tau))
                               =2\delta_\alpha+r-1 .           \tag{381}
$$
可直接在完备离散赋值环 $\mathbb C[[x]]$ 上计算。支环以 $1,y,\ldots,y^{r-1}$ 为基，正规化以 $1,\tau,\ldots,\tau^{r-1}$ 为基。两组基的过渡矩阵行列式的 $x$ 阶恰为 $\delta_\alpha$，由初等因子分解和剩余域相同得证。迹配对的行列式相差此行列式的平方。前一判别式等于 $F_y$ 的范数乘符号，后一由 $T^r-x$ 得到阶 $r-1$。取范数的 $x$ 阶即原来的 $\tau$ 阶，因为 $\tau$ 本身的范数为 $x$ 乘单位。这一证明也给出 $r=1$ 时的零阶。

## G381b　先扣掉本轴

只在 $P$ 的邻域写
$$
                        h^* B_\alpha=e C+T_\alpha .
$$
$T_\alpha$ 有效且不含 $C$。交数用有理 Cartier 交数，或在 $j$ 重图上计算后除以 $j$。则
$$
       \boxed{\quad (C\cdot T_\alpha)_P
                 =2 k\delta_\alpha-k+1/j .\quad}             \tag{381a}
$$

在光滑图上以 $z=0$ 表示轴，沿轴参数为 $v$，用 $X,Y_1$ 表示两目标的拉回。图到轴上参数的次数为 $j$，横截指数为一。故 $X(0,v)$ 的首阶为 $jkr$。复合 Jacobian 为 $z^{e-1}$ 乘单位，原因是离轴不分歧且沿轴一般点的指数为 $e$。写
$$
                F(X,Y_1)=z^e Q(z,v),\qquad Q(0,v)\not\equiv0 .
$$
取微分并与 $dX$ 外积，比较恰好 $z^{e-1}$ 的系数，得
$$
          e Q(0,v)X_v(0,v)
                =\text{单位}\cdot F_y(X(0,v),Y_1(0,v)).
$$
代入 (381)，得到 $Q(0,v)$ 的阶为 $jk(2\delta_\alpha-1)+1$。在图上 $C$ 的除子拉回是约化轴，$T_\alpha$ 的拉回是 $Q=0$。局部投影公式给出 (381a)。这个计算没有用秩一，也没有要求轴到像一般一一。

特别若 $B_\alpha$ 光滑，则 $1/j-k\ge0$，故 $j=k=1$ 且剩余逆像在此处为空。若 $\alpha'$ 是同点另一支，不能也从它的逆像扣去 $C$，而是有
$$
      (C\cdot h^*B_{\alpha'})_P=k I(B_\alpha,B_{\alpha'}) .
                                                               \tag{381b}
$$
这是将另一个方程直接限制到轴上。两式的区别在同一全局不可约像自交时也必须保留。

## G381c　整条轴的修正数

记
$$
      \Delta_C=e\sum_{P\in C}(k_P-1/j_P)
               =e\Big(f-1+\sum_{P\in C}(1-1/j_P)\Big),\qquad s_C=ef .
$$
因为两个正规化都是仿射直线，参数多项式导数的总零阶为 $f-1$，第二个等号成立。记 $\delta_{\rm br}=\sum_\alpha\delta_\alpha$，$\delta_0$ 为不同有限分析支间的无序交数和，$\delta=\delta_{\rm br}+\delta_0$。则
$$
 \begin{aligned}
        0&\le \Delta_C\le 2 s_C\delta_{\rm br},\\
        e\sum_{P\in C}
          \big(C\cdot (h^*B-e C)\big)_P&=2s_C\delta-\Delta_C .
 \end{aligned}                                                \tag{381c}
$$
第一式只汇总 (381a)，第二式再按两个次序加入 (381b)。这些和仅计有限点，不断言任意紧化上各严格变换在无穷处分离。若 $e=2$，则 G369c 给 $f=j=1$，有 $\Delta_C=0$。对一般 $e$，即使全部像参数光滑，也只由此得到 $f=j=1$，并不能推出 $e=2$。
