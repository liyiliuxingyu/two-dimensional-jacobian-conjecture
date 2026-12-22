# 在第一条边上选取共同截断

## G416a　多条像和两种重合数

采用 [G366](../orbits-20261220/group21.md)，只假设原矩形的 $[y^{pB}]U$ 有唯一不同根 $c_0$，并取相应循环商，允许群阶 $d=1$。记
$$
  \begin{gathered}
  X=x-c_0,\quad t=X^d,\quad w=X(y-H_0(X))/d,\\
  \Delta=(A-B)/d,\quad \alpha=\Delta/B,\quad N=pB,\quad Q=qB .
  \end{gathered}
$$
有 $dU\wedge dV=(dt/t)\wedge dw$，两目标属 $\mathbb C[t,t^{-1},w]$。以相反倍数缩放两目标使
$$
                  [w^N]U=t^{p\Delta}=t^{N\alpha}.
$$
$W$ 为商正规化，$M$ 为其到目标的次数。$t$ 取有限非零值时整个曲面为柱面，因为原层的其他底值没有补轴。记 $t=\infty$ 上各轴为 $C_i$，到目标的横截指数为 $e_i\ge1$，到像正规化次数为 $f_i$，像的两个本原次数为 $pK_i,qK_i$，置 $R_i=-\operatorname{ord}_{C_i} t$。允许多轴同像和不同像，另一方向也可以有真分歧。由 G366，
$$
                          B=\sum_i R_i f_i K_i .
$$

取 $U=\eta^{-N}$，$\eta\to0$。在普通 $t$ 处按 $w\sim\eta^{-1}t^{-\alpha}$ 选根，写
$$
       V=\sum_{j\ge -Q} c_j(t)\eta^j,\qquad
          h=\gcd(N,\{j<N-1:c_j\ne0\}),\qquad b=B/h .
$$
由 [G245a](../rulings-20261219/moving18.md)，$j<N-1$ 时 $c_j$ 为常数。这也可直接从固定 $U$ 时 $\partial_t V=-1/(t U_w)$ 得到。与原 $y$ 方向的参数只差首根选择，因为开根后两者给出同一个 $U$ 的 $N$ 次根。其余 $w$ 根将 $\eta$ 换为 $\zeta\eta$，$\zeta^N=1$。绕 $t=0$ 一周使 $t^{-\alpha}$ 乘 $e^{-2\pi i\alpha}$，而常数项逐一不变。故
$$
              h\mid B,\qquad m=h\alpha\in\mathbb Z_{>0},
           \qquad n_i=K_i/b\in\mathbb Z_{>0}.                 \tag{416}
$$
第一式用 $c_{-Q}\ne0$，最后一式由 [G360b](../orbits-20261220/split21.md)。进一步，每个长边方向像在每一种截至 $N-2$ 的截断上有 $n_i$ 条高度，按本原参数计。证明是 $N/h$ 个截断在旋转下传递。以下将一个这样的截断称为细截断。

取原平面 $X=0$ 第一条边，斜率 $\sigma$，整数 $l$ 如 [G251](../rulings-20261219/edges18.md)。由 [G255a](../rulings-20261219/link18.md)，
$$
   2\le l<B,\qquad c_{N-l}\ne0,\qquad
   H=\gcd(N,\{j\le N-l:c_j\ne0\}),\qquad h\mid H\mid l .
$$
截至 $N-l$ 为粗截断，一个粗截断包括 $H/h$ 个细截断。由 [G365a](../orbits-20261220/separate21.md)，另一方向任何补轴的像都有 $K'<B/l$。若其某一高度有相同粗截断，则 $N/H\mid pK'$，不可能。因此不管另一方向上有多少条分歧像，在粗截断处已经分开。

## G416b　第一条边必使重合数真降

若 $H^-=\gcd(N,\{j<N-l:c_j\ne0\})$，则
$$
     H=\gcd(H^-,l),\qquad H^- >H .                            \tag{416a}
$$
确实 G255a 说明对第一面公共底 $F$ 的每个根重数 $\mu$，都有 $B\mid H^-\mu$。若 $H^-\mid l$，则 $F^{l/B}$ 可取为多项式。它正是 G251b 微分方程的齐次解。由首项相消可将一个 $l$ 次特解改为次数更低的特解，但每个特解都须有至少两个不同根，故次数恰是 $l$。这给出矛盾。取最大公因数时必须分别对严格早于和包括 $N-l$ 的项进行。并未断言 $H=h$。

## G416c　柱面系数的支撑

写 $U=\sum a_{ij} w^i t^j$，记
$$
           \gamma=\frac{\sigma-1}{d}=\frac{\alpha l}{l-1},
                        \qquad \kappa=\frac{l-1}{\alpha}.
$$
则每个非零系数都有
$$
             j-\alpha i\ge-\frac{N-i}{\kappa}.                \tag{416b}
$$
事实上 [G399a](../ramification-20261220/count22.md) 所用的平均只需原层的第一面和循环作用。按 $X$ 计，任一零线上的 $Xy$ 的极阶至多 $\sigma-1$，原线也有此界。函数 $d\cdot w$ 是群下 $Xy$ 的平均。故 $XH_0(X)$ 也满足同一界。代入 $w=t^{-\gamma}z$ 使 $X^\sigma y$ 为 $z$ 的非退化仿射式，系数有界。第一面给 $U$ 关于 $t$ 的极阶至多 $N(\gamma-\alpha)$。对自由变量 $z$ 逐项比较即得 (416b)。
