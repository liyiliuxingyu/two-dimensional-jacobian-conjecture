# 逐系数降到加权齐次方程

## G561a　先解出归一化系数

继续取 $r=1$ 及 (560a)。对 $N\ge3$ 作替换
$$
   B_*=B/u,\quad D_*=D/u^2,\quad \beta=b/u,\quad
                      \gamma=1/u^2\ne0 .
$$
用新符号 $\delta_0$ 在右端暂代 $\gamma$。所得放宽的必要条件为
$$
\begin{aligned}
    (3-\theta)D_*^2
     &-(6B_*^2+3\beta B_*-\gamma w)D_* \\
     &+3(B_*^4+\beta B_*^3-\gamma w B_*^2)
                  =3\delta_0(\beta w^2 B_*+\gamma w^3).
\end{aligned}                                                   \tag{561}
$$
其中
$$
\begin{aligned}
  B_*&=w^N+\sum_{j=1}^{N-2} c_jw^{N-j}-\beta/2,\\
  D_*&=\Lambda w^{2N}+\sum_{j=1}^{2N-2} d_jw^{2N-j}
                         -\gamma w-\beta^2/4 .
\end{aligned}
$$
必须区分 $\delta_0$ 和 $\gamma$ 的权。原方程的解给两者相等的解，允许它们独立只会扩大集合。

按 $w^{4N-i}$ 从高到低比较，称 $i$ 为降次量。右侧最早在 $3N-2$ 出现。由 $i=0$ 得 (560b)。当 $1\le i\le2N-2$，左侧中 $d_i$ 的系数为
$$
                   2(3-4N+i)\Lambda-6 .
$$
在 $i=2N-1$，求 $\gamma$ 的系数为
$$
                       (4N-3)\Lambda+3 .
$$
后式包括 $-\gamma w$ 代入 $D_*$ 的贡献、$\gamma wD_*$ 的贡献和 $-3\gamma w B_*^2$ 的贡献，最后一项不可遗漏。只要这些常数非零，顺序解得 $d_i,\gamma$ 都是 $c_j,\beta$ 的多项式。给 $c_j$ 权 $j$，给 $\beta$ 权 $N$，则得到的 $d_i$ 权 $i$，$\gamma$ 权 $2N-1$。这些等式都允许得到零多项式，若 $\gamma$ 恒零已经矛盾。

## G561b　右端只引入一列

在 $2N\le i\le4N$ 写剩余方程为 $a_i=\delta_0 b_i$。左系数权为 $i$，右系数 $b_i$ 的权为 $i-(2N-2)$，因为给 $\delta_0$ 权 $2N-2$ 恰使两项都配平。于是下列加权齐次多项式都须为零。
$$
     a_i\quad (2N\le i<3N-2),\qquad
                     a_i b_j-a_j b_i\quad (2N\le j<i\le4N).
                                                                 \tag{561a}
$$
个别恒零行或模素数后变零的行均可略过。对于第一组，不能因为某个 $b_i$ 在剩余域意外为零就把 $a_i$ 也算作特征零中的必要方程。所用范围是从 (561) 直接得到的。

用分次系数表存放这些多项式时，$[w^{4N-i}]\theta D_*^2=(4N-i)[w^{4N-i}]D_*^2$。因此每个求导只需一次整数乘法。常数项保留到 $i=4N$，无需除去 $\beta$，同时检验两类特殊纤维。
