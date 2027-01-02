# 在纵向无穷处测试等号

## G6456a　活动片的次数完全相同

取 $v$ 为 $y=\infty$、$x$ 一般的赋值在 $\mathcal N$ 上的任一延拓。置 $S=\{i:\epsilon_i(v)>0\}$，$C_0=\deg Z_0$，其中 $Z_0$ 为 [G6300](../conjugate-traces-20261231/verticalresidue96.md) 的临界有理函数。由 [G6301](../conjugate-traces-20261231/residuetower96.md)、[G6302](../conjugate-traces-20261231/residuefactor96.md)，
$$
          |S|=C_0,\qquad |S\cap B_F|=m_F ,
$$
$m_F$ 是指定原赋值相对 $F$ 的剩余次数。每个 $i\in S$ 都有 $Z_0(\overline{x_i})=Z_0(\bar x)$，因为这个剩余函数来自 $K$。于是
$$
   \epsilon_i(v)=[\kappa(v):\mathbb C(Z_0(\bar x))]/C_0
                                             \qquad(i\in S).
$$
常数根不作贡献，包括高重根上重合的片。

## G6456b　必要整除和严格性

对 $F'\subseteq F$ 令 $n=[F:F']$。若 $\rho_{F'}=\rho_F$，用 G6455 得
$$
                  m_{F'}=n\,m_F .
$$
因此 $n$ 整除 [G6301](../conjugate-traces-20261231/residuetower96.md) 的 $d_F=C_0/m_F$，且 $d_F=n d_{F'}$。若这个关系不成立，[G6386](../companion-contacts-20261231/selfdegree97.md) 与 G6451 的偶性便给 $r_{F'}\ge n r_F+2$。

等式对所有块同步成立，不能只检查原片。以下进一步处理当某个块完全没有活动片时的情形。
