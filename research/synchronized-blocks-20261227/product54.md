# 沿活动路径的乘积公式

## G2684a　保留每一段的截距

在 G2675 的一段活动开边上令 $C=U+dP$。这是按深度的常数，且为正。根后为 $l$。由 $x=\sigma d/U$ 得
$$
         U=\frac{\sigma C}{\sigma+x P},\qquad
                           d=\frac{x C}{\sigma+x P}.
$$
在一个活动节点，若后继活动边权为 $P_j$，则
$$
                      C_j=C\frac{\sigma+x P_j}{\sigma+xP}
                           =C\frac{r_j}{R}.                   \tag{2684}
$$
这也适用于额外的分裂点。各个 $C_j\le C$，等号恰为全部正权都留在该方向。由 G2677 得 $\sum_{j\in\mathcal A} C_j=s C$。

## G2684b　逐叶检验整数

取轴 $i\in I$ 的任一条旋转截断，其末边 $C$ 的值按 (2669) 为
$$
          \left(\frac{\sigma}E+p_i\right)\frac{e_i}{a_i}
           =\frac{t f_i}{r t_i}\frac{e_i}E .
$$
所以在每一条这样的路径上
$$
                  \boxed{\quad \frac{t f_i e_i}{r t_i E}
                     = l\prod_{v}\frac{r_{j(v)}}{R_v} .\quad} \tag{2684a}
$$
乘积过所有活动分裂点。特别左端必须在同一原始轴的不同旋转截断上给相同的值。乘上 $r t_i/(t f_i)$ 后，右端必须为正整数。
