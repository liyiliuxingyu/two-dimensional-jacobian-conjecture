# 截断中的每个指数都受解消树限制

## G727a　一般的两个循环阶

继续在 $b\notin\Gamma$ 使用 G726，写 $D=d_b$。按 [G245](../rulings-20261219/moving18.md) 令
$$
     J=1-N,\qquad \chi(Y)=\sum_{j>J}v_jY^j,\qquad
         h_\chi=\gcd(N,\{j>J:v_j\ne0\}).
$$
这些系数都是复常数，$h_\lambda\mid h_\chi\mid B_t$，后一个整除性来自 $p B_t$ 也在支撑中。则
$$
     \boxed{\quad h_b\mid d_b\mid h_\chi,\qquad
           \delta_b=N/d_b,\qquad B_t/h_\chi\mid K_i .\quad}  \tag{727}
$$

在 $\widetilde Q$ 处用 $Y=1/x$。在 $x=0$ 的不同一般点，$\chi$ 要容许 $N$ 次单位根旋转。旋转不改变支撑。由高次向下看某个非零项 $j>J$，设所有更高项已证在此局部芽内有相同系数，统一记为 $c_k$。考虑
$$
                  x^j\Big(V-\sum_{k>j}c_k x^{-k}\Big).
$$
它在 $x=0$ 之外正则，因为两个投影共用这一截面。沿 $x=0$ 每个素分量的一般点也正则，故由正规性全纯。在每条分量上取非零常数，故在 $\widetilde Q$ 处的取值也非零且给出统一的 $c_j$。已证各更高指数均被 $D$ 整除，所以稳定子在所示函数上乘 $\epsilon^j$，$\epsilon^D=1$。它固定 $\widetilde Q$，必有 $D\mid j$。首项开始的归纳证明了 (727)，其中最后的整除性还用了 (725)。

## G727b　变化项下降到截面上

同一论证在 $j=J$ 给出正则函数
$$
             w=x^{1-N}\Big(V-\sum_{k>J}c_k x^{-k}\Big).
$$
这次 $w$ 在稳定子下乘 $\epsilon$，但在 $x=0$ 上一般非常值。用 $f$ 表示底参数。沿截面的各张图，
$$
             w^N=\left(-\frac{R}{N\lambda}\right)^N .          \tag{727a}
$$
旋转已经被消去。若右边在 $b$ 非零有限，则 $D=1$。这时 (726) 给 $S$ 为光滑 Cartier 曲线，故曲面也光滑。事实上局部环的极大理想由曲线的方程和底参数生成。特别当 G245 的 $R$ 次数至少二时，$t=\infty$ 处必光滑，另见 G246c。这次的推导并未要求存在辅助余式。
