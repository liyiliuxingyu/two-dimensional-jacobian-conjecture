# 换回仿射直线纤维化

## G655a　两种不同的次数

令 $\mathcal Z$ 为目标 $(U,V)$ 在 $F$ 中的正规化，删去真分歧轴 $D_i$ 得 $X^\circ$。使用 [G547a](../vertical-20261220/axes28.md) 的一般边界输入及 [G241](../rulings-20261219/ruling18.md)、[G243](../rulings-20261219/hamilton18.md) 和 [G244](../rulings-20261219/axis18.md) 的仿射直线纤维化 $t$。如 G594a 选取满足 (244) 的投影。平面情形仍可用 G552a 的源矩形归约，因为真轴在目标上的次数比为 $q:p$。记 $y$ 为一般纤维上的仿射坐标，$\omega=dU\wedge dV=dt\wedge dy$。于是
$$
      \mathcal D f=\frac{dt\wedge df}{\omega}=\partial_y f
$$
对 $X^\circ$ 上任意正则函数局部幂零。记 $K_i=\deg(H|_{D_i}),\lambda_i=\operatorname{ord}_{D_i}\omega$。同 G547b，仅用 G527b 的共同无穷值及一般截面的有限分歧，改用 (536) 得
$$
 \begin{gathered}
   K_i>0,\qquad \deg(U|_{D_i})=qK_i,\quad \deg(V|_{D_i})=pK_i,\\
               \sum_i\lambda_iK_i=b_1+b_2+j .                 \tag{655}
 \end{gathered}
$$
这里 $b_1,b_2$ 包括可能的零标记。由 G244d 和 G245a，写 $R_i$ 为 $t$ 在极轴上的极阶，置
$$
        B_t=\sum_{t(D_i)=\infty}R_iK_i,\qquad
           \deg_y U=qB_t,\qquad\deg_y V=pB_t .
$$
最后一式用两首系数的正幂成比例，所以 (244) 对 $V$ 同样成立。$B_t$ 与 (528) 的多项式 $B$ 区分。代入 $\mathcal P$ 比较 $y$ 次数得 $\deg_y H\le B_t$，因权界 (524b) 与 $H$ 首一。下面独立确定其次数。

## G655b　在一般 H 纤维上看无穷端

倒置 $B(H)$ 后，$\mathcal Z$ 就是 $Z^2=D(U,H)$ 的对应开集。事实上 $H,Z$ 整，$V=(E Z-A)/(2B)$，而平方自由判别式给出正规双覆盖。后一性质由超曲面及奇点至多有限得到。在固定一般 $H$ 的完备曲线上，仿射部分所缺的只有 $U=\infty$ 的点。

按 (653a)、(653b)、(654b)，在每个这样的端，用 $U$ 作大变量，$V$ 的首项为 $U^{b_i}$ 乘非常值代数函数。开根后取 $U$ 极阶 $d\in\{1,2\}$，$\omega$ 的极阶为 $1+d(b_i+1)$。由 (243a–b)，$t$ 在该处不能有极点或非常数剩余，因为 $d<q B_t d(b_i+1)$。故该端有有限常数底值 $\gamma$，不同端暂不假设相同。

由此在一般 $H$ 纤维上，$t$ 的全部极点只在极轴。极阶合计恰为 $B_t$，包括一般曲线在开根前的全部点。故
$$
                        \deg_y H=B_t .
$$
如 G598b，$U,V$ 的首系数是某个多项式 $P(t)$ 的 $q,p$ 次幂乘常数，代入最高权部得到 $[y^{B_t}]H\propto P(t)$。确实将 $[y^{B_t}]H/P(t)$ 代入的常系数方程首一，因而这个比值为常数。
