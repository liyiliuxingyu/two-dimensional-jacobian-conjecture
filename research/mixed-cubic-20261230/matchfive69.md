# 归一化的初值

## G4162a　比较齐次展开

仿 [G4082](../punctured-chart-20261230/jets68.md) 用形式变量 $z$，取
$$
  J_i=\frac1{c_0\alpha l}
          [z^i]\sum_{j=0}^5 c_j z^j(F+Gz+Cz^2)^{\alpha-j/3},
   \qquad E_i=P_i-J_i.
$$
令 $E_i(0)=0$ 逐次确定系数。因 $p\equiv2\bmod3$，可减去 $V^{(p-2)/3}$ 与 $V^{(p-5)/3}$ 的倍数，令 $c_2=c_5=0$。这些幂的次数小于 $p$，减去后仍适用 G4161。$J_i$ 满足 G4159 的齐次系统，$E_i$ 则满足原非齐次系统。

由 $H_j$ 在原点的导数系数为三，配合 G4160，$E_0,\ldots,E_5$ 的消失阶下界依次为
$$
                  n+1,\quad n+1,\quad n,\quad n-1,\quad n-2,\quad n-3 .
$$

## G4162b　边界数据

记 $J_{i,k}=[t^{n-k}]J_i$。写
$$
     A=F^{\alpha-1}/l,\qquad
     B=c_1 F^{\alpha-1/3}/(c_0\alpha l) .
$$
于是 $J_1=G A+B$，第零、第一层给出
$$
 \begin{aligned}
   A_n&=b,\quad A_{n-1}=-2b,\quad A_{n-2}=1,\\
   B_n&=-bd+2be,\qquad B_{n-1}=2bd-e .
 \end{aligned}
$$
$A_j,B_j$ 在此按 $t^j$ 编号。第二层仍可用 [G4113](../punctured-chart-20261230/merger68.md)，注意该处的 $\Delta$ 为 $bd^2-4bde+e^2$。
