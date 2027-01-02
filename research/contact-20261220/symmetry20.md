# 任意反例的函数域自同构可由一个坐标读出

## G346a　只用最高次系数的刚性

本章继续用 G343a 的 $p,q,A,B$ 和 $L=\mathbb C(x,y),\ K=\mathbb C(U,V)$。不作任何最小性假设，也不使用 G343b 的中间纤维化。令
$$
              N=pB,\qquad U=\sum_{j=0}^N L_j(x)y^j,\quad
              D=\deg L_N=pA>N .
$$
则 $\Gamma=\operatorname{Aut}_K L$ 为循环群，且每个元素在 $x$ 上都是仿射一次变换。

**证明。** 任一 $\sigma\in\Gamma$ 保持目标坐标环在 $L$ 中的整闭包，故延为有限正规化 $S$ 的自同构。由 [G248b](../rulings-20261219/orders18.md)，$x$ 的每条极曲线均真正分歧。$\sigma$ 保持横截指数，所有真分歧曲线都不遇原平面，因此 $T=\sigma(x)$ 在原平面没有极曲线，是多项式。这里没有对 $\sigma(y)$ 假定同一事实。

由 $dU\wedge dV=dx\wedge dy$，$\sigma$ 保持二形式，故保持括号。对 $D_T H=\{T,H\}$ 有
$$
            D_T^N U=\sigma(D_x^N U)=N!\,L_N(T).
$$
若 $m=\deg_y T>0$，与 G344c 相同的次数估计给 $mD\le N+N(m-1)=mN$，矛盾。故 $T\in\mathbb C[x]$，对 $\sigma^{-1}$ 同样成立，所以 $T$ 为一次。写 $T=\lambda x+\delta$，则 $\sigma(y)=\lambda^{-1}y+R_\sigma(x)$。若 $T=x$，有限阶性给 $R_\sigma=0$。因此在 $x$ 上作用忠实。

## G346b　共同中心与单个分量的检验

令
$$
 \begin{aligned}
 c&=-\frac{[x^{D-1}]L_N}{D[x^D]L_N},\qquad X=x-c,\\
 H(X)&=-\frac{L_{N-1}(X+c)}{N L_N(X+c)},\qquad Y=y-H(X),\\
 U(X+c,Y+H(X))&=\sum_{j=0}^N C_j(X)Y^j .
 \end{aligned}
$$
由 $U$ 不变，比较 $y^N$ 得 $L_N(\lambda x+\delta)=\lambda^N L_N(x)$。根多重集的重心 $c$ 固定。再比较 $y^{N-1}$，等价于纤维多项式各根重心的变换，得
$$
               \sigma(X)=\lambda X,\qquad
               \sigma(Y)=\lambda^{-1}Y .
$$
故 $\Gamma$ 忠实嵌入乘法群，是有限循环群。

仅取 $U$。对每个 $C_j\ne0$ 作既约分解
$$
        C_j(X)=a_j X^{v_j}M_j(X)/N_j(X),\qquad
        M_j(0)=N_j(0)=1,\quad a_j\ne0,\quad v_j\in\mathbb Z .
$$
令 $d$ 为下列所有整数的非负最大公因数。
- $v_j-j$，其中 $C_j\ne0$。
- 每个 $M_j,N_j$ 中所有实际出现的正指数。

则
$$
                         \boxed{|\Gamma|=d.}                  \tag{346}
$$
首先 $d>0$，因为最后一项 $j=N$ 为多项式，$D-N>0$ 可由所列整数相加得到。对乘子 $\lambda$，保持 $U$ 等价于对所有 $j$ 有 $C_j(\lambda X)=\lambda^j C_j(X)$。在零处先看首项，再由常数项归一的既约分式唯一性，可知恰好是 $\lambda^d=1$。

还要证明每个这样的乘子自动保持 $V$。所给有理变换 $\tau$ 在 $X,Y$ 上对角，因 $dX\wedge dY=dx\wedge dy$，它保持二形式，且阶有限。于是 $dU\wedge d(\tau V-V)=0$。下节证明这迫使 $\tau V-V\in\mathbb C(U)$。它被 $\tau$ 固定，沿有限轨道相加得 $\tau V-V=0$，从而 (346) 确实只需一个分量。对另一个分量作同样处理，结果必相同。

## G346c　中心化所用的相对代数闭性

若 $G\in\mathbb C(x,y)$ 且 $dU\wedge dG=0$，则特征零下 $G$ 在 $\mathbb C(U)$ 上代数。考虑函数域 $\mathbb C(U,G)$ 的光滑完备曲线。取一般仿射直线使 $U$ 限制非常值，且避开 $G$ 的恒无定义情形。该直线给出到曲线的支配有理映射，延成从射影直线的非常值态射。由 Riemann–Hurwitz，曲线有理。所以 $\mathbb C(U,G)=\mathbb C(Z)$，$U=f(Z)$。

经分式线性换元可设 $f$ 在无穷有极。写 $Z=A_1/B_1$ 为既约分式。若 $B_1$ 非常数，沿其任一素因子 $Z$ 有极，$U$ 也有极，与多项式性矛盾。故 $Z$ 是非常数多项式，取遍复数，$f$ 不得有有限极点。若 $\deg f>1$，在其导数任一根的原像上 $dU=0$，违反 Keller 条件。故 $f$ 一次，得 $G\in\mathbb C(U)$。

## G346d　直接识别被迫遗漏的直线

设 $d>1$，仍取上述中心。任意非平凡 $\lambda^d=1$ 给
$$
              \sigma(y)=\lambda^{-1}y+
                          H(\lambda X)-\lambda^{-1}H(X).
$$
此处的平移项在 $X=0$ 必有极点。否则变换在直线 $x=c$ 附近正则，限制为斜率 $\lambda^{-1}\ne1$ 的一次变换，有不动点。在该点 $F$ 局部可逆，$F\sigma=F$ 会迫使 $\sigma$ 的芽为恒等，矛盾。特别简单极项会自动相消，故实际极阶至少二。

原直线 $x=c$ 在 $S$ 内已闭，因为它的平面像是非常值多项式参数曲线，参数对某个非常值坐标整。各非恒等像必是不同的原边界。确实 $x=c$ 直线的一般点经该自同构不能还在原平面，上述极点已经排除这种可能。若两个像相同，商变换会保持原直线。各像的 $x-c$ 阶为一，横截指数一，在目标的次数与原直线相同。由 G248c–d，$A_c>B$ 且 $dB_c<B$。再将 $U,V$ 两个首项系数在中心及无穷的乘子关系分别比较，利用 $p,q$ 互素，得
$$
                   d\mid(A-B),\qquad d\mid(A_c-B).
$$
这些约束独立复核了 [G345](cyclic20.md) 在循环层上的结论，并适用于非极小的反例。

有理系数的计算可直接调用 [symmetry20.py](symmetry20.py) 中的 centered_order。它依次给出群阶、中心及平移函数，返回的 $H$ 用输入符号 $x$ 表示已平移的 $X$。[测试](symmetry.log) 使用人为构造的多项式，核对有限阶对角对称和约分。它们未被假定为 Keller 坐标，程序也不根据一个输入多项式断定是否存在搭配的第二坐标。
