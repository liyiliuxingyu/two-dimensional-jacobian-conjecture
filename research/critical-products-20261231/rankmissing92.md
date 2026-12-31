# 不分系数秩检查少一维情形

## G5990a　所有二阶子式都消失

若低权空间没有满射，由 G5979b，写 $f_j=g_j+u_jz^{q-2}$ 于 $D_0$ 中，$g_j$ 为次数至多 $q-3$ 的 $z$ 多项式。用 $A_j=A(g_j),B_j=B(g_j),C_j=B(xg_j)$，从 $A(xg_j)=B_j$ 及 $x=c$ 在有限代数中得到
$$
           a_i B_j+b_i C_j=c(a_i A_j+b_i B_j).
$$
取任意两行 $i,k$，消去 $C_j$，得
$$
                (a_i b_k-b_i a_k)(B_j-c A_j)=0 .
$$
故矩阵 $L_{ij}=a_i A_j+b_i B_j$ 的全部二阶子式为零，直接展开为 $(a_i b_k-b_i a_k)(A_j B_t-A_t B_j)$ 即可。这里没有除以一个可能为零的系数差。

## G5990b　加回一列方向

加回缺列的贡献后，整个矩阵为
$$
       L_{ij}+p_i u_j,\qquad p_i=M_i(z^{q-2}) .
$$
按行展开行列式，含两行以上修正的项为零，另外各项由 $L$ 的二阶子式给零。与 G5989a 矛盾。

[ResidueRank.lean](ResidueRank.lean) 的最后一条定理把输入关系、全部九个子式和最终 Vandermonde 矛盾直接合并。行列索引只读前三项，其余可补零。见[依赖记录](residueranklean.log)。这里形式化的是已经取得这几行后的线性代数。
