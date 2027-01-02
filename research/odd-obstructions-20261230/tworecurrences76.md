# 两个二阶差分方程

## G4742a　纯列

写 $R_k=(2N-1-k)/(2N-1-k-b)$。卷积中未列出的 $G_i,H_i$ 视为零。取 G4741 的 $y^0$，$i\ge5$，此时 $Z^2$ 在此项没有贡献。分离 $G_i,G_{i-1},G_{i-2}$ 后有
$$
     \Delta^2G_i=R_{2i}
       \left(\delta\Delta G_{i-1}-\eta G_{i-2}
                                  +\frac12(G*G)_i\right).
$$
确实，$F_0^2$ 在该次的系数为
$$
      -2G_i+2(2+\delta)G_{i-1}
                 -2(1+\delta+\eta)G_{i-2}+(G*G)_i .
$$

## G4742b　混合列

取 $y^1$，$i\ge4$，除以二。$F_0F_1$ 中涉及 $G_i,G_{i-1}$ 的两项为 $(2+\zeta)G_i-(2+\zeta+\mu_*)G_{i-1}$，$[y^1]Z$ 为 $-2+2x$。整理得
$$
\begin{split}
 \Delta^2H_i={}&2\Delta G_i+R_{2i+D}\big(
      \delta\Delta H_{i-1}-\eta H_{i-2}\\
      &\hspace{29mm}+\zeta\Delta G_i-\mu_*G_{i-1}+(G*H)_i\big).
\end{split}
$$
第一项不乘 $R_{2i+D}$。若漏去这一项，就改变了混合列的递推。
