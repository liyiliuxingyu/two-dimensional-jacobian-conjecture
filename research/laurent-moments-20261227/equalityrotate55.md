# 不变式决定旋转何时能在整个次数范围内提升

## G2860a　固定终式的形式映射

在 G2835 取 $P=pL,\ Q=qL$，$L$ 为正整数。先仅考察保持 $w$ 首值的伸缩
$$
                 (s,w)\longmapsto(\alpha s,w),\qquad
                                  \alpha^L=1 .
$$
称其在界 $\lambda$ 内可提升，若能再复合一个 G2841 的正合变换，使 $U,V$ 逐项保持不变。则
$$
       \boxed{\quad
          \text{可提升}\quad\Longleftrightarrow\quad
                    \alpha^j=1\quad(I_j\ne0,\ \epsilon_j=1).
             \quad}                                           \tag{2860}
$$
因为只作伸缩时，$F,G$ 中把 $t$ 换为 $t/\alpha$，首式及横截留数不变，$I_j$ 则乘 $\alpha^{-j}$。故由 G2843 得充要性，并且具有该首部的提升唯一。复合及求逆保持同一类，故这些提升形成循环群。

## G2860b　与平面系数相接

在实际图上令
$$
 d_*=\operatorname{lcm}\{\operatorname{den}\nu:
                    c_\nu\ne0,\quad \tau(r_1)<\nu<S_*\},
$$
空集取一。则提升群的阶恰为 $L/d_*$，因为 $j=L(S_*-\nu)$，相应最大公因数为 $L/d_*$。G2858 已给 $d_*\mid L$。这里是终式邻域内带次数约束的形式群，不是沿整个仿射平面定义的自同构群。
