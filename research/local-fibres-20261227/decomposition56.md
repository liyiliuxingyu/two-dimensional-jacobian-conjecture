# 活动分量的亏格分解

## G2904a　分离内部亏格和图中的圈

以 $\mathfrak g$ 表示 G2885 的单个活动分量亏格。按 G2903 的关联图拼接。连接两块的首条圈使亏格相加，把已连通的两条边界粘合则使亏格增加一。故
$$
 \begin{aligned}
  D_0\mathfrak g
     &=\alpha\gamma_{\rm core}+\sum_{i\in I}\beta_i\gamma_i+Z,\\
  Z&=D_0-\alpha+\sum_{i\in I}(\phi_i-\beta_i)\ge0 .
 \end{aligned}                                                  \tag{2904}
$$
图的一阶 Betti 数为 $pZ$。按大圆运输，$D_0$ 整除每个权及 $Z$，每个活动分量具有相同分解。

## G2904b　图无圈时

若 $Z=0$，每一类边单独看也必无圈。用 $a=\gcd(\alpha,\beta_i)$，仅保留该类边和端点顶点，其一阶 Betti 数除以 $p$ 为
$$
    \phi_i-\alpha-\beta_i+a=
      \phi_i-\operatorname{lcm}(\alpha,\beta_i)
                 +\frac{(\alpha-a)(\beta_i-a)}{a}.
$$
故 $\alpha,\beta_i$ 中一个整除另一个，且 $\phi_i$ 恰等于较大者。若 $\beta_i<\alpha$，则 $\phi_i-\beta_i=\alpha-\beta_i\ge\alpha/2$。由 $Z=0$，这样的 $i$ 至多一个。反之，若上述整除和等式逐个成立，且至多有一个 $\beta_i<\alpha$，则由 (2903a) 代回立得 $Z=0$。

所以若 $\mathfrak g=0$，除了所有局部部分和核心均为零亏格外，外围至多有一处能合并不同核心顶点。此处若存在，$\beta_i=D_0$，其余各处 $\beta_j=\phi_j$。
