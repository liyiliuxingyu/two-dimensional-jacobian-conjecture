# 不预设分歧取等的圆盘变换

## G7168a　将质量和纵首系数同步约去

采用 [G247](../rulings-20261219/rectangle18.md) 的普通矩形和 [G7032](../paired-branches-20270101/diskspace105.md) 的全部末组。纵次为 $uB,vB$，$S=u+v$，$[y^{uB}]F=a(x)^u$。每处 $w$ 在有限底值为 $(x-c)^{-1}$，在无穷为 $x$，以 $\nu$ 取最高 $w$ 指数。对第 $i$ 组有中心 $b_i$、尺度 $\rho_i$、质量 $m_i$ 和高度 $E_i$。取 [G7060](../paired-branches-20270101/sharpergcd105.md) 的 $g_0$，置
$$
   B_0=B/g_0,\qquad a_0^{g_0}=a,\qquad N_i=m_i/g_0 .
$$
非零常数因子在复数域取根。因 $g_0$ 整除每个根重数，$a_0$ 是多项式。各 $N_i$ 是正整数，在每个底值和为 $B_0$。

## G7168b　只改对角项

保留中心及一切非对角距离 $d_{ij}=\nu(b_i-b_j)$，把尺度换成
$$
               \theta_i=\rho_i-E_i/m_i .
$$
这就是 [G7150](../graded-sections-20270101/shrunken106.md) 的尺度，但此处既不要求 $\Delta=0$，也不假定已有能同时满足缩小圆盘条件的非常数多项式。因 $\theta_i\le\rho_i$，保留的中心仍为严格截断，且 $d_{ij}>\max(\theta_i,\theta_j)$。由原高度公式，
$$
            \nu(a_0)+N_i\theta_i+\sum_{j\ne i}N_j d_{ij}=0.
$$
故新数据在每个底值都是零高度。这里改变的是要施加的局部条件，不能认定 $F,G$ 在每个新圆盘都变为有界。
