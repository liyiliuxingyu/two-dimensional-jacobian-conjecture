# 在新平面上重新取矩形

## G552a　不改目标坐标

取 (551a) 及 $K=3r+1$。从 $X^\circ$ 到原目标的限制是函数域次数 $n=qmr>1$ 的 Keller 映射，源为**新的**仿射平面。这一平面的有限正规化正是 $\mathcal Z$，因为函数域未变。其完整有限边界只有 $D_1$，在目标的像就是全部非固有值集。确实有限延拓在避开该像时已是固有的，而轴上每点均能从新平面内趋近。

在新平面按 [G247a–b](../rulings-20261219/rectangle18.md) 作源坐标归约。保持原目标 $U,V$，可将新源坐标记成 $x,y$，使
$$
 \begin{gathered}
         dU\wedge dV=dx\wedge dy,\qquad A>B>0,\\
     \text{矩形顶点为 } q(A,B),p(A,B),\qquad
                    [x^{qA}]U\propto y^{qB}.
 \end{gathered}                                                \tag{552}
$$
新的 $A,B$ 不是原始的两个整数。解释为何可保持目标。G247 中正权面及单根降低先只对源操作，总次数为一会直接给逆。得到两因子首项时，即可对当前 Keller 对用 G247c 所引 [Chau 定理 1](https://www.impan.pl/shop/en/publication/transaction/download/product/85283#page=2)，在那条非固有曲线上，两坐标的次数比为现有总次数比。G547b 给出的比为 $q:p$。因而既不用减去目标整幂也不用重排目标。最后一式用 G247d 的平移。

由 [G244c–d](../rulings-20261219/axis18.md) 用 $t=x$，存在 $x$ 极轴，必为 $D_1$。记 $R=-\operatorname{ord}_{D_1} x$。于是
$$
            B=RK,\qquad \operatorname{ord}_{D_1} y=R+1,
                 \qquad y\in\mathcal O(\mathcal Z).
$$
第二式用 [G248b](../rulings-20261219/orders18.md) 及 $e_1=2$，包括留数去掉一次边界项的步骤。第三式由正规性。一般点开根
$$
               x=u^{-R},\qquad y=c_0 u^{R+1}+u^{R+2}v ,
                       \qquad c_0\ne0 .                       \tag{552a}
$$
$u,v$ 局部独立，因为外积有一阶零。

## G552b　直接求出长边

固定一般 $U=s$。在 $x=\infty$，$U(x,y)-s$ 的 $qB$ 个 $y$ 根恰由 $D_1$ 上 $qK$ 个点各给 $R$ 个根，见 G244d。开根后的 $c_0$ 仅差旋转。事实上 $x^{R+1}y^R$ 沿轴的限制在一般开集上由 (552a) 局部为常数，故在整条轴上为同一个非零值。$R$ 种旋转给恰好 $R$ 个不同首系数。每个首系数对应 $qK$ 个根。

在 (552a) 的一般 $v$ 处计算 $U-s$ 的阶，首系数 $[y^{qB}]U$ 给 $-RqA$，全部一次因子先给 $qB(R+1)$，同首系数的 $qK$ 个因子再各给一。因此
$$
                   RA=(R^2+R+1)K,\qquad R\mid K .             \tag{552b}
$$
这里相差的下一阶对一般 $v$ 均非零，因所比较的根在 $u^{R+2}$ 只有有限多个系数。这也是对 [G419a](../packets-20261220/simple23.md) 单轴公式的直接核对，不需要对 $[y^{qB}]U$ 的不同根数作假设。
