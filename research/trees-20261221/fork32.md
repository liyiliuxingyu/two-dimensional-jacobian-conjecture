# 树的正、零、负三种判别

## G719a　正数恰对应从端点开始的链

在 G718 的一般条件下，
$$
 \begin{array}{ll}
 T_b>0
    &\Longleftrightarrow\quad \mathcal T\text{ 从根开始始终只有至多一个子结点},\\
 T_b=0
    &\Longleftrightarrow\quad \text{首次分叉恰好分出两条各仅一个 }(-2)
                                          \text{ 顶点的支},\\
 T_b<0&\Longleftrightarrow\quad\text{其余分叉情形}.
 \end{array}                                                  \tag{719}
$$
在第一行还有 $T_b=N/\det G$。若 $Q_b$ 光滑，约定的一次吹起给 $G=[1]$，所以也适用。第二行允许首次分叉就是根。这里是有根树的分叉，根有两个邻点就算分叉。

证明时记右端 (718a) 为 $\Theta(\mathcal T)$。根只带一条链时，$\Theta$ 为末点坐标，余子式或逐行消元给出 $1/\det G$。若 $Q_b$ 奇异，所有顶点权至少二，长度 $L$ 的链行列式至少 $L+1$，按两项递推即得。故每棵链的 $\Theta\le1/2$，等号恰为单个权二的点。

对根有 $k$ 个子树 $\mathcal T_i$ 的情形，$G\alpha={\bf e}_o$ 在每一子树给出其自身解乘 $\alpha_o$。因此
$$
          \Theta(\mathcal T)
               =\alpha_o\Big(1-k+\sum_i\Theta(\mathcal T_i)\Big).
$$
$\alpha_o>0$ 由正定性成立。若 $k=1$ 则保号，若 $k\ge2$ 归纳给括号至多 $1-k/2$，等零只在所述情形。这证明了三分判别。

## G719b　一次除尽的特别情形

由上述论证，若 $T_b>0$，$\det G=N/T_b$ 是整数，且
$$
                      T_b\mid u_i\qquad\text{对每个 }C_i .   \tag{719a}
$$
因为 (717) 第一行和整数余子式给出整除性。若 $b$ 有任何 $V$ 极线，则 $u_i=1$，所以正值只能为一。这时每条这样的线只能落在末点。事实上由首列的末尾余子式，沿链越往前 $N\alpha_j$ 越大。$T_b\le0$ 时不能这样作除法。

这些结论不使用二次投影。特别能在不知道 $\mathcal T$ 的情况下由次数迫使一个分叉，或识别一条链。
