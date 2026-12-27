# 一个可实际核算的节点

## G2164a　恰有两个继续方向

在 G2162 的整数节点，若 $R_v=0,\ b_v=2$，则 $\sum_{J_v}p_r=1$。所以只有一条离开的叶，$p_r=1$，且 $d m_r=\Phi(v)$。记两个继续方向为 $a,b$，其下方总重分别为 $M_a,M_b$。离开方向的系数记为 $c$。由 (2162)，$A_v$ 是
$$
             C\,\frac{(z-a)(z-b)}{z-c}.
$$
把 (2159) 除以 $A_v$，记 $\lambda=d/\Phi(v)$，得到
$$
   \frac{1+\lambda M_a}{z-a}
     +\frac{1+\lambda M_b}{z-b}
     = \frac{-q\gamma}{g\Phi(v)C}\,
                       \frac{z-c}{(z-a)(z-b)}.
$$
因此
$$
       c=\frac{(1+\lambda M_a)b+(1+\lambda M_b)a}
                      {2+\lambda(M_a+M_b)}.
$$
特别在复平面中 $c$ 位于两点的开线段内。所有三点都是截断的首系数，这给出仅检查整数关系看不出的必要条件。

## G2164b　任意多条继续方向

设继续方向为 $\alpha_j$，其他为 $\beta_l$，对应子树总重记作 $M_j,N_l$。若 $R_v=0$，同样得到
$$
       \sum_j(1+\lambda M_j)
                           \prod_{j'\ne j}(z-\alpha_{j'})
            =C'\prod_l(z-\beta_l)^{\lambda N_l},
             \qquad C'=\sum_j(1+\lambda M_j).
$$
左侧等于一个多项式去掉已知根因子后的导数乘常数，可取原多项式为 $\prod_j(z-\alpha_j)^{\Phi(v)+dM_j}$。故其他方向在继续方向的凸包内。直接证明是，若 $z$ 在凸包外，对所有 $z-\alpha_j$ 作同一旋转可使实部都为正，从而正权倒数和不能为零。本式将 [G450](../layers-20261220/actual24.md) 的局部有理解中的零极点，按同一目标值是否仍被下方叶占用来区分。
