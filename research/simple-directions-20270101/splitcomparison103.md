# 逐对控制截断的额外极阶

## G6920a　刚分开时的斜率

取同一高重根上的两个不同末组 $i,j$，令 $d=d_{ij}$。只需检查从正极组 $j$ 进入 $i$ 的项。置
$$
   D=d-1,\quad \delta=d-\rho_j=D-S E_j>0 .
$$
在分开处记公共高度 $E_*$，刚往 $j$ 去的斜率为 $M_j$。应用 G6918b 的单调性和 $\rho_i\le1+S E_i$，
$$
 \begin{aligned}
  E_*-E_j&\le M_j\delta,\\
  E_*-E_i&\ge m_i(d-\rho_i)\ge m_i(D-S E_i).
 \end{aligned}
$$
相减得
$$
           (S m_i-1)(E_j-E_i)\le (M_j-m_i)\delta .
$$
符号用 $D=S E_j+\delta$ 核对。这是 [G279](../square-20261219/neighbors19.md) 的有限底值版本。

## G6920b　两种可分别使用的检验

定义交叉超额 $L_{ij}=E_j+\rho_j-d-E_i=E_j-E_i-\delta$。若
$$
       M_j\le(S+1)m_i-1
       \qquad\text{或}\qquad
       (M_j+1)D\le(S+1)E_* ,
$$
就有 $L_{ij}\le0$。第一式直接由 G6920a。第二式用 $E_*\le E_j+M_j\delta$ 得
$$
                  (SM_j-1)(E_j-\delta)\le0 ,
$$
故即使忽略 $E_i$ 也足够。两种检验允许逐对选择。若 $E_j=0$，交叉项自动严格小于零，无须代入正极组的尺度等式。
