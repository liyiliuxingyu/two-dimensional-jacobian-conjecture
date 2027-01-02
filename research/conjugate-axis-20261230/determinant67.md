# 尽管对合有分母，其行列式是多项式

## G4010a　用开平面的外积

改记 $\eta=dx\wedge du=-x^{-m}\omega$。它在 $Z$ 每条素曲线上无极点，且
$$
          \operatorname{div}_Z\eta=\sum_i e_i B_i,\qquad
                            e_i=m R_i+l_i>0 .
$$
因为在 $x=0$ 的 $D$ 上极点与 $\omega$ 的零点恰好抵消。于是
$$
       \mathcal J=\iota^*\eta/\eta=c_{13}\prod_{i\in E}p_i^{e_i}
                                                               \tag{4010}
$$
在 $\mathcal U$ 上是多项式。它就是平面有理变换 $(x,u)\mapsto(z,u^\iota)$ 的行列式。由对合性 $\mathcal J\mathcal J^\iota=1$。

## G4010b　次数的两种计算

$H=(z/x)^m\mathcal J$。在一般 $x$ 上 $z$ 增长如常数乘 $u^r$。所以
$$
                  \deg_u\mathcal J=s-rm=G_0
                          =\sum_{i\in E}e_i n_i .
$$
由 G3972 及 $\ell=1$，$D_\beta=(m+2)s+m=ds+m$。将 $H_0=c_2(t-\beta)^{D_\beta}$ 改写到 $u$ 上，其 $u^s$ 系数为常数乘 $x^{-m}$。故 $\mathcal J$ 的最高 $u$ 系数恒定。这保证每个 $p_i$ 都可取关于 $u$ 首一。G4009 中 $P$ 从而首一，$Q$ 的最高系数也为非零常数。

令 $p=N_T-r$ 暂作分母次数，则 $G_0=mp+\sum l_i n_i$。$G_0\ge1$ 已不依赖对首项相消的任何猜测。
