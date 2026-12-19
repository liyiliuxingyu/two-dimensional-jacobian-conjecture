# 余式最高系数的一般判据

## G297a　不限制短边的余式空间

取 G247 的任意矩形，缩放使
$$
         [y^{qB}]V=P(x)^q,\qquad \deg P=A,\qquad
                         \operatorname{ord}_c P=A_c .
$$
对 $B\ge2$，在 $\mathbb C(x)$ 中取
$$
        W=[V^{1/q}]_{\ge0,y},\qquad [y^B]W=P(x).
$$
本章及下文均以 $y$ 为截断变量。可以允许 $W$ 在 $P$ 的根处有系数极点。对独立变量 $w$，按 $W=w$ 取余。每个 $F$ 属于 $\mathbb C(W)$ 与 $U,V$ 生成的**线性空间**，即
$$
           F=R_0(W)+R_1(W)U+R_2(W)V,\qquad R_i\in\mathbb C(w),
$$
都有唯一表达
$$
             F=\sum_{i=0}^{B-1} b_i(x,w)y^i
             \quad\text{于 } \mathbb C(w,x)[y]/(W-w).
                                                               \tag{297}
$$
由 G294b 同样的次数理由，这是原函数域。$b_i\in\mathbb C(w)[x,1/P]$，由开根和长除可知。如果只有常数项且该项在所有有限底值及无穷都正则，则 $F\in\mathbb C(W)$。特别 $V$ 不可能如此，即使没有先证明 $W$ 为全局多项式。在一般的 $x$ 直线上 $W$ 是非常数多项式，若 $V=B_0(W)$，则 $B_0$ 无有限极点，故是次数 $q$ 的多项式，如 G296a 即得矛盾。

## G297b　按任一子集插值

在 $x=c$ 或 $x=\infty$ 取局部参数 $\tau=x-c$ 或 $1/x$，约定 $\lambda=-\operatorname{ord}_\tau$。设 (297) 的实际余式次数为 $d$，$0\le d<B$。取 $W=w$ 的任意 $d+1$ 个不同 $y$ 根组成集合 $I$。以 $F_i$ 表示 $F$ 在该根上的值，$s_{ij}=\lambda(y_i-y_j)$ 可以为负，$v_i$ 为 $\lambda(F_i)$ 的任意上界。由 Lagrange 插值的最高系数，
$$
 \begin{aligned}
       b_d&=\sum_{i\in I}\frac{F_i}
                           {\prod_{j\in I\setminus\{i\}}(y_i-y_j)},\\
       \operatorname{ord}_\tau b_d
          &\ge \left\lceil
              \min_{i\in I}\left(\sum_{j\in I\setminus\{i\}}s_{ij}-v_i\right)
             \right\rceil .                                 \tag{297a}
 \end{aligned}
$$
向上取整因为 $b_d$ 是 $x$ 的有理函数。右端按每个底值分别选择子集。若 $b_d\ne0$，其在所有底值上的阶之和为零。对每个普通有限底值，已经知道阶非负。

另有一个完整行的公式，常能避免分开求出同组内所有接触。对 $w$ 求导，$W_y(y_i)\partial_w y_i=1$，所以在有限根 $c$ 处，
$$
         \sum_{j\ne i}s_{ij}= A_c-\lambda(\partial_w y_i).   \tag{297b}
$$
若已知 $y_i=b+\tau^{-\rho}\xi_i$，$b$ 与 $w$ 无关且 $\lambda(\xi_i)\le0$，则 $\lambda(\partial_w y_i)\le\rho$。这是形式导数不会增大极阶。删除某个同组根时，所扣项至多为 $\rho$。

## G297c　任意接触树上的平衡选根

以下初等组合事实同样适用于 $s_{ij}<0$。若 $B$ 个根的完整接触行满足
$$
       \sum_{j\ne i} s_{ij}+s_{ii}=a,\qquad
       s_{ii}\le s_{ij}\ (i\ne j),
$$
其中 $s_{ii}$ 是给定的末端尺度，并且 $s_{ij}$ 是分数幂差的极阶，则对任意 $0\le d<B$，可选 $d+1$ 个根使各选中行都有
$$
              \sum_{j\in I\setminus\{i\}}s_{ij}\ge d a/B .  \tag{297c}
$$
**证明。** 按根数归纳，单根时成立。设 $B>1$，令 $s$ 为不同根之间的最大接触指数。按 $s_{ij}<s$ 分为子组，由非阿基米德不等式这是等价类且至少两组，组间都是 $s$。若某子组有 $m$ 个根，内部的完整行和为 $a_m=a-(B-m)s$，且 $a_m/m\le s$。在该组至多选
$$
                      1+\lfloor d m/B\rfloor
$$
个根，容量不超过 $m$。这些容量之和严格大于 $d$，故可分配总数 $d+1$。若一组实际分得 $d_m+1>0$ 个，就用归纳假设。该组选中行的总贡献至少
$$
       (d-d_m)s+d_m a_m/m
          = d s-d_m(Bs-a)/m\ \ge\ d a/B .
$$
未选组不需归纳。真正分裂前共有任意多层相同截断时，这一证明仍可从第一次不同处开始。
