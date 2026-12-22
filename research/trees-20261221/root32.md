# 一棵不预设为链的无穷远树

## G717a　每个底值都有同一个截面

继续 G716。$\mathcal W$ 是对两条射影直线之积的有限正规化。$U=\infty$ 的约化原像只有一个截面 $S$，作为除子
$$
                          (U)_\infty=N S .
$$
因为一般 $t$ 的函数域曲线上 $U$ 是 $y$ 的 $N$ 次多项式，只有一处极点，剩余次数一。有限映射不可能把另一条曲线压在 $(\infty,b)$ 一点，且 $S$ 有限双有理到正规底，故同构。$\omega=dt\wedge dy$ 沿 $S$ 阶为 $-2$。

给定任一 $b\in\mathbb P^1_t$，取光滑射影解消，沿 $Q_b=S\cap\{t=b\}$ 取极小解消。若 $Q_b$ 已光滑，为统一记号在该点吹起一次。在有奇点时记这一点的例外树为 $\mathcal T$，在光滑时 $\mathcal T$ 就是新吹起的一条曲线。由 G708a 的独立证明，所有这些分量为光滑有理曲线且构成树。连通性用正规曲面点解消的纤维连通性。以 $o$ 标记严格变换 $S$ 所过的顶点。截面与纤维总交数为一，故只横截一条重一分量，不能过交叉点。

$\mathcal Y$ 的 $t=b$ 各分量 $C_i$ 是互不相交的仿射直线，在完备化上只能补进 $Q_b$。其严格变换各横截 $\mathcal T$ 的一个分量 $E_{a(i)}$ 一次。$U$ 在 $\mathcal Y$ 正则，故有限区的解消不添极点。取 $G$ 为 $\mathcal T$ 的负交矩阵，记 $c_j$ 为 $E_j$ 的自交数的相反数，$d_j$ 为其在 $\mathcal T$ 内的邻点数。$G$ 正定，可在 (710) 的负交矩阵中去掉不属于 $\mathcal T$ 的分量。若 $Q_b$ 奇异，极小性给 $c_j\ge2$。

## G717b　极阶向量与横向阶向量

令
$$
  \alpha=G^{-1}{\bf e}_o,\qquad
   v_j=1+\operatorname{ord}_{E_j}\omega,\qquad
   u_i=\deg(U|_{C_i}),\qquad \lambda_i=\operatorname{ord}_{C_i}\omega .
$$
在 $U,V$ 有限区域的真轴上 $\lambda_i\ge1$，普通分量上为零，新增的 $V$ 极线上 $\lambda_i=-d_i^{\,V}-1$，其中 $d_i^{\,V}$ 是 $V$ 极阶。为免混淆，$d_j$ 始终只指树内邻点数。则
$$
 \begin{aligned}
       -\operatorname{ord}_{E_j}U&=N\alpha_j,\qquad
                           u_i=N\alpha_{a(i)},\\
            Gv&=(2-d_j)_j-2{\bf e}_o
                             +\sum_i\lambda_i{\bf e}_{a(i)} .
 \end{aligned}                                                \tag{717}
$$
第一行由 G717a 的截面极阶取交数，注意 $U^{-1}$ 在这一点的邻域正则，$U$ 的零点不会经过这里。第二行由伴随公式，如 (712b)，额外计入 $S$ 的二阶极点。式中的 $S$ 指严格变换。
