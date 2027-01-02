# 一阶项为何能消除全部极部

## G4349a　一般的一阶检验

沿 [G4265](../axis-contact-20261230/membership70.md) 取 $f=WQ^2-\beta Q,\ S=QD(f)$。设 $D(c)=0,\ t=f-c$，且 $V\in\mathbb C[W,Q]$ 在一般 $S$ 上有展开
$$
               V=v_0+t A(S)+O(t^2),
                \qquad v_0\in\mathbb C,\quad A\ne0 .
$$
若普通多项式 $U$ 在此有极，首项写成 $t^{-k}v(S)$。因 $U$ 可展开为各 $Q^j$ 乘 $f$ 的多项式，$k>0$ 时 $v$ 必为只有正次幂的非零多项式。由外积的直接展开，$V_f U_S-V_S U_f$ 的 $t^{-k}$ 项为
$$
                         A v'+k A'v .
$$
若外积正则，则 $(A^k v)'=0$，即 $A^k v$ 为非零常数。

## G4349b　本项目中的非零常数项

在 [G4266](../axis-contact-20261230/regularity70.md) 中，$V=f-C(W)$。因 $W=fD(f)^2/S^2+\beta D(f)/S$，有
$$
                   A=1-\beta C'(0)D'(c)/S .
$$
所以 $A$ 在 $S=\infty$ 的极阶为零，$v$ 却有正极阶，矛盾。又 $dW\wedge dQ=-D(f)S^{-2}dS\wedge df$，故条件 $D(f)\operatorname{Jac}_{W,Q}(V,U)\in\mathbb C[S,S^{-1},f]$ 在每个根给外积正则。然后逐次应用 [G4265](../axis-contact-20261230/membership70.md) 即得整除。

更一般地，只要每个根的一阶系数 $A$ 在 $S=\infty$ 没有零点，相同论证成立。
