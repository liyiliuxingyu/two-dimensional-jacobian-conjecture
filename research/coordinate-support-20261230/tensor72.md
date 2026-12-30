# 不要求矩阵行有固定符号的微分

## G4376a　分母乘积

利用 [G4010](../conjugate-axis-20261230/determinant67.md) 的变换行列式
$$
          \mathcal J=\iota^*\eta/\eta=c\prod_{s\in E}p_s^{e_s},
              \qquad \operatorname{ord}_{B_j}\mathcal J=-e_j
                     \quad(j\in E).
$$
后式因 $\iota B_j$ 遇开平面，$\iota^*\eta$ 沿 $B_j$ 的一般点无零。定义曲线上的有理张量
$$
             \Theta_i=\frac{\theta_i^{\otimes e_i}}
                                    {\prod_{s\ne i}(p_s|_{C_i})^{e_s}} .
$$
在平面内它处处正则无零，各 $s\ne i$ 的因子在那里都是单位。

## G4376b　有限缺点的阶严格为正

将 G4374 代入得
$$
    \Theta_i=c(-1)^{e_i} x^{-me_i}
            (T^{e_i}/\mathcal J)|_{C_i}\,(d\tau)^{\otimes e_i}.
$$
在 $o\in O_i\cap B_j$ 附近，$T^{e_i}/\mathcal J$ 沿 $C_i$ 无极点，沿 $B_j$ 至少有 $e_j$ 阶零，也不可能有其他极因子。再取 $R_j$ 次幂乘 $x^{e_j}$，仍然正则。因此
$$
      \boxed{\quad\operatorname{ord}_o\Theta_i
                \ge me_i d_o+\lceil e_j d_o/R_j\rceil
                \ge m(e_i+1)d_o .\quad}
$$
这里 $\theta_i$ 即使有极点也不影响结论。整个计算在曲面上只对正则性取阶，然后在光滑曲线上计算微分。
