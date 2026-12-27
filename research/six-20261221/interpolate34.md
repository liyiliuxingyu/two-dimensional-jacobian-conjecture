# 两组相距一次的纵参数

## G816a　两点插值估计

设 $b_1(X),b_2(X)$ 是形如 (815a) 的 Laurent 多项式，一次项系数不同。设 $F(X,w)$ 关于 $w$ 的次数为 $d$，系数为 $X$ 的 Laurent 多项式。在两张图
$$
                w=b_i(X)+X^{-2}v
$$
上都关于 $X=\infty$ 无极点。若 $g_d(X)$ 是 $w$ 的最高系数，则
$$
                 \deg_X g_d\le3\lfloor d/2\rfloor-d .        \tag{816}
$$
这里次数表示最大指数，允许负数。每张图各取若干不同常数 $v$，共取 $d+1$ 个点，组大小相差至多一。单点所在组的其他点数为 $a\le\lfloor d/2\rfloor$。Lagrange 插值给 $g_d$ 为各函数值除以各自全部点差积之和。点差同组时次数为 $-2$，不同组时为一，故该项次数至多 $2a-(d-a)$。取和即得，$d=0$ 同样成立。

## G816b　给定权上界以后的奇偶

给单项式 $X^i w^j$ 赋权 $j-\Delta i$，$\Delta>0$。若 $F$ 的权至多 $n\mu$，其中 $n$ 为正整数、$\mu>0$，取
$$
                 2-K\Delta=\mu,\qquad K\in\mathbb Z_{>0}.
$$
当 $K=1$ 时，由 (816) 分奇偶有
$$
  \begin{array}{c|c|c}
       d & \deg_X g_d\text{ 的上界} & n\mu\text{ 的下界}\\\hline
       2a   &a   & a\mu\\
       2a+1 &a-1 & a\mu+1+\Delta
  \end{array}                                                 \tag{816a}
$$
这是把 $d-\Delta\deg_Xg_d$ 当作权的下界。若普通图中的 $X^{-2}$ 改成 $X^{-r}$，同样的分组给 $(r+1)\lfloor d/2\rfloor-d$。这时应取 $K=r-1$，两行的次数上界为 $Ka,Ka-1$，权的下界不变。
