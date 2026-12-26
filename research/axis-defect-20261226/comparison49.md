# 交长损失的逐块公式

## G2025a　使用配对而不要求一般纤维可分

在 $A_K$ 上用 $\omega\circ\lambda$ 作用于乘积，记相对于 $R$ 的格对偶为星号。配对非退化，两块正交，因为不同块之间的乘积为零。由 G2023 及完美配对的基变换，
$$
                    A^*=A,\qquad (A')^*=\mathfrak c A'.
$$
例如第二式可先对 $A$ 的一组 $B$ 基取 $\lambda$ 对偶基，再逐坐标使用 $C^*=\mathfrak c$。正交投影的像格的对偶正是对偶格与该块的交，因为测试配对只会读取这一坐标。因此在 $L_U$ 中
$$
                   A_U^*=J_U,\qquad R_U^*=\mathfrak c J'_U .
$$
末式用 $\mathfrak c$ 在 $C$ 中由各坐标同时非零的一个元素生成，可先除去它再取交。于是
$$
       \ell(J_U/\mathfrak c J'_U)=\rho_U,\qquad
       \ell(J'_U/J_U)=\sum_i c_i d_{U,i}-\rho_U.
$$

## G2025b　两次计算相同格长

从 $J_U\subset A_U\subset R_U$ 与 $J_U\subset J'_U\subset R_U$ 得
$$
                 I+\rho_U=\tau+\ell(J'_U/J_U).
$$
代入上一节便有
$$
 \boxed{\quad I-\tau
       =\sum_i c_i d_{U,i}-2\rho_U
       =\sum_i c_i d_{V,i}-2\rho_V .\quad}                   \tag{2025}
$$
第二个等号由交换两块。对单支目标，若 $d_U$ 表示该块的一般秩，则 $I-\tau=2(d_U\delta-\rho_U)$ 必为偶数。对多支目标不能把每个 $c_i$ 看成偶数。

该式针对完整的两块分解。若另有未计入两块的第三部分，则一般不能直接用 (2025)，需另作比较。
