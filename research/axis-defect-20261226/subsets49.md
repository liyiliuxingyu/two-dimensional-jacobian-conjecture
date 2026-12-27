# 任意块的集合函数

## G2030a　重新选择保留的因子

让 $\mathcal F$ 是 $\Phi$ 的不同不可约因子组成的有限集。对 $E\subset\mathcal F$，令 $U_E$ 为所选因子按原重数的乘积，空积为一。照 G2024 定义 $A_E,R_E,\rho(E),d_i(E)$，空集取零模及零值。记
$$
      L(E)=\sum_i c_i d_i(E)-2\rho(E).
$$
由 G2025–2026，$L(E)$ 是该块和全部其余因子间的交长损失，非负，且 $L(E)=L(\mathcal F\setminus E)$，$L(\varnothing)=L(\mathcal F)=0$。

对任意不交的 $E,F$，不再要求它们占满全部因子。记 $I(E,F)=I(U_E,U_F)$。在 $R_{E\cup F}$ 中记其两块的交长为 $\tau(E,F)$，即
$$
      J_{E|F}=R_{E\cup F}\cap L_E,\quad
      \tau(E,F)=\ell(R_E/J_{E|F}) .
$$
此处 $L_E$ 仍指一般块的代数。等价地，$J_{E|F}$ 是 $A'$ 中所有在 $F$ 上为零的元素在 $E$ 的投影。不限制其在其他因子上的值。

## G2030b　并块的增量

和 G2024 一样比较 $A_{E\cup F}$、$R_{E\cup F}$ 到两块直和的余长，得
$$
 \begin{aligned}
  \rho(E\cup F)-\rho(E)-\rho(F)&=I(E,F)-\tau(E,F)\\
                     &=\ell(J_{E|F}/U_F R_E)\ge0 .
 \end{aligned}                                                \tag{2030}
$$
后一式由 G2026 的同一行列式计算，不需要两块之外没有其他因子。特别得到
$$
      2(I(E,F)-\tau(E,F))=L(E)+L(F)-L(E\cup F).
$$
因此只要已知所有块各自与补集的挠长，也能确定任意两个不交块的图上交长。
