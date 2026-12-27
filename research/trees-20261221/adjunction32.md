# 不要求曲面处处光滑的接触等式

## G699a　用有理微分消去局部参数选择

给 G698 的每个 $C_i$ 置
$$
        \kappa_i=1-\sum_{p\in C_i\ {\rm singular\ on}\ \mathcal Z}
                              (1-1/m_p),
$$
其中 $m_p$ 为 G547a 的小循环群阶。这里的奇点指环境曲面的奇点，曲线本身是仿射直线。普通直线取 $\kappa_i=1$。在 $C_i$ 的一般点定义有理 $R_i$ 次微分
$$
             \Omega_i=\left.
               f^{-e_i}\left(\frac{\omega}{df/f}\right)^{R_i}
                                                           \right|_{C_i}.
                                                               \tag{699}
$$
商指相对微分。若 $\omega=(df/f)\wedge\alpha$，先用沿 $f$ 纤维的 $\alpha$，消去横向阶再限制。以下局部表达也给定义的独立性。

在光滑图或小群覆盖图上取 $f=\xi^{R_i}$，另一坐标为 $v$，则 $\omega=\xi^{e_i-1}u\,d\xi\wedge dv$，其中 $u$ 是单位。这里纤维分量不交，单位可开根。故 (699) 的拉回是单位乘 $(dv)^{R_i}$。小群阶 $m_p$ 整除 $R_i$，因为保持 $f$ 且在横坐标上作用忠实。限制到轴的商坐标在此分歧指数为 $m_p$，所以 $\Omega_i$ 在该点阶为 $-R_i(1-1/m_p)$。其余有限点阶为零。因此在直线的无穷点，
$$
             \operatorname{ord}_\infty\Omega_i
                             =-R_i(1+\kappa_i).
$$
这是在射影直线上对有理微分算总次数。没有令商图的方程本身成为光滑坐标。

## G699b　沿一条根作相同计算

设根 $j$ 属 $C_i$。在 $x$ 不为零的一般处用 $z-z_j$ 作横参数，(698b) 给出 (699) 除去 $(dx)^{R_i}$ 后的 $x$ 阶
$$
       -2R_i+\sum_{l\ne j}(R_i\lambda(l)-e_i R(l))p_{jl}.
$$
另一方面，在该曲线的无穷点，直线参数的极阶按 $x$ 计是 $N/(qK_i)=h/k_i$。一阶微分的换元还要计导数，故同一表达式的 $x$ 阶是 $-R_i(1+h\kappa_i/k_i)$。这样得到逐根等式
$$
     \boxed{\quad
       \sum_{l\ne j}\bigg(\frac{e_iR(l)}{R_i}-\lambda(l)\bigg)p_{jl}
                    =\frac{h\kappa_i}{k_i}-1 .
         \quad}                                               \tag{699a}
$$
若 $i(l)=i$，括号恰为一。方程允许异分量的系数为负。
