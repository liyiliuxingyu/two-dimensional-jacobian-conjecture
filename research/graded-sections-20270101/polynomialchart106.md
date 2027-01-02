# 两轨道情形的仿射坐标环

## G7106a　全部低项同时写成两个多项式

沿用 G7100 至 G7102。$1,P$ 和全部 $Q_i$ 构成 $W$ 的基。独立性可在一般曲线上按各个不同的简单极检验，维数见 G7088。由 G7102，$V,T_0$ 均在 $W$ 中，故 $\mathbb C[V,T_0]\subseteq\mathbb C[W]$。

反向，$P$ 与 $U$ 已由 G7101 表示。对 $\mathcal A$ 的其余点，G7100 给
$$
         U_k=\frac{V f(V)}{V-b_k}T_0+
                        \frac{Vh(V)+\lambda_0-\lambda_k}{V-b_k}.
$$
两系数均为 $V$ 的多项式，后一项使用 $h(b_k)=a_k$。每个 $U_k$ 只是在 $Q_k$ 上作常系数可逆仿射变换，$U,V$ 同理。因此
$$
                       \mathbb C[W]=\mathbb C[V,T_0].
$$
这是两个代数独立元素上的多项式环，$q=1$ 时也成立。

## G7106b　区别三个仿射环

记 $\mathcal R=\bigcup_{t\ge0}\mathcal V_t$，并环中只取有理高度。则
$$
        \mathbb C[V,T_0]=\mathbb C[W]
                 \subseteq\mathcal R\subseteq\mathbb C[x,y].
$$
它们的分式域相同。第一个等号不自动给出任何一个包含是等号。特别 $F,G$ 在 $\mathcal R$ 中，尚不能把它们写成 $V,T_0$ 的多项式。下一章先处理能由首项降次得到此表示的情形。
