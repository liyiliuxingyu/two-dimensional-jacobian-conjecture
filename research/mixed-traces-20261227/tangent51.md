# 以切向参数为共同展开变量

## G2218a　将临界像放在另一像旁边

用 [G325](../contact-20261220/ends20.md) 的记号。沿临界像 $\mathcal B$ 的正规化取 $t$，已知解是 $L=1/t,w_*= -\Phi(t)$，厚度 $e=n+1$。每一剩余不可约分量 $C$ 的近支标号组成集合 $I$，它们是互异的非平凡根
$$
        J(\rho)=J(1),\qquad J(x)=\int_0^x(1-v^N)^n\,dv .
$$
远支标号集为 $F$，每个标号有 $w/w_*\to c_i\ne0$ 及 $L/w^r\to\kappa_i\ne0$。置 $a_0=|I|,\ b_0=|F|$。这些无穷点在 $t$ 上均无分歧。以下允许选取若干普通分量的并，对它们的迹求和。

按 [G2185](../boundary-orders-20261226/tangent50.md) 解
$$
 P(w_E)=\bar X(t),\qquad w_E/w_*\to1 .
$$
选择局部参数 $u$ 使 $w_E=-\alpha u^{-N},\ ut\to1$，记 $x=u^N$。下文说整幂指 $x$ 的整数次幂。由 G319，
$$
          u^{Nq}(\bar Y(t)-Q(w_E))=O(u^\beta).
$$

## G2218b　近支首项的统一式

对每个 $\rho\in I$ 令 $V_\rho=w_\rho/w_E$，另取 $V_1=w_*/w_E$。则
$$
              V_\rho=1-D(\rho)u^{H_0}+O(u^{H_0+1})
                      \qquad(\rho\in I\cup\{1\}).             \tag{2218}
$$
因为 $L/u=\rho+O(u)$，代入 G2217 的归一化第一目标后与 $L=0,W=1$ 比较即可。若 $D(\rho)=0$，(2218) 只断言修正项更晚出现。

对每个远标号有
$$
              w_i/w_E=C_i(x)+O(u^\beta),\qquad C_i(0)=c_i.
$$
这里 $C_i(x)$ 正是沿另一像 $\mathcal E$ 在参数 $w_E$ 时相应远解的比值。归一化的两个右端只差 $O(u^\beta)$，左端在 $(c_i,\kappa_i)$ 有可逆的常数雅可比，见 [G2186](../boundary-orders-20261226/farorder50.md)。所以直至该精度，远支只涉及整幂。
