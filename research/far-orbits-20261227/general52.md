# 一般局部图中沿一条路径作整数下降

## G2397a　取消共同整除假设

现在回到 [G2141](../boundary-orders-20261226/component50.md) 的任一实际局部组。以下不再使用 G317 的两图假设。图中
$$
     X^{pL_0}U=c Z^{pm}+O(X),\quad
          dU\wedge dV=\gamma\,dX/X\wedge dZ .
$$
第 $i$ 条轴的参数满足 $X=\rho^{a_i},\ Z=P_i(\rho)+\rho^{e_i}v$。记轴到像的次数 $f_i$，在像的正规化参数上 $U$ 的次数 $d_i=p k_i$，并置
$$
 \begin{gathered}
   j_i=\gcd(a_i,\operatorname{supp}P_i),\quad
   t_i=a_i/j_i,\quad D_i=j_i f_i d_i,\\
   B=\gcd_i(f_i d_i),\quad d_c=\gcd(pL_0,B),\quad
   c_0=B/d_c .
 \end{gathered}
$$
取 $q$ 为 $a_i$ 的公倍数，令 $X=Y^q$。截断不同的旋转组成树，轴 $i$ 有 $t_i$ 条末线，每条重 $D_i$。由 [G2151](../boundary-orders-20261226/denominator50.md)，对每条末线 $\rho_*$ 有
$$
          qpL_0=E_{\rho_*}D_i+
                \sum_{\rho\ne\rho_*}\Delta(\rho,\rho_*)D_\rho ,
                 \qquad E_{\rho_*}=q e_i/a_i .                \tag{2397}
$$

## G2397b　统一的下界

不论 $d_i$ 之间有无整除关系，均有 $c_0\mid t_i$。由 [G2291](../mixed-traces-20261227/divisible51.md) 的证明，在 (2397) 除以 $B$ 后，第一项和其他按末线稳定子分组的和都被 $q/t_i$ 整除。故 $B\mid t_i pL_0$。该方向只需 $B\mid f_i d_i$。下一步寻找一条还有上界的末线。
