# 严格增量由非负整数逐轴分配

## G2669a　引入轴权

恢复 G2661 的一般情形，准许 $m>m_s$。置
$$
      \sigma=\frac{g_s}{d_c}=\frac{Jt}r\in\mathbb Z_{>0},\qquad
      B_i=\frac{D_i}{d_c},\qquad
      p_i=\frac{B_i}n-\frac{\sigma}E y_i .
$$
此处 $p_i$ 是候选轴权，不指 G2141 的首斜率参数 $p$。若 $i\in I$，由 G2659，
$$
                       p_i=\frac{B_i-\sigma}E\ge0 .            \tag{2669}
$$
由 G2657，$E$ 整除 $(D_i-g_s)/\gcd(D_i,g_s)$，且 $d_c\mid\gcd(D_i,g_s)$，所以 $p_i$ 为整数。取零恰是 $i\in I_0$。

## G2669b　没有选入的点

若 $i\notin I$，由 G2659b 有
$$
                       p_i=\sigma D_i\lambda_i^*>0 .
$$
此时令 $S$ 走 $B=\operatorname{lcm}(f_i d_i,g_s)$ 周。一个具体候选轴点已经返回，不再需要它的 $\rho$ 参数也返回。指定上方块也返回。由 G2657a 的唯一性，$F(P)$ 为返回的非零单值量。

它在此开根下是全纯函数。局部沿 $S$ 可在指定上方块中取 $W_P$ 上的 $\delta$ 个普通逆像，均为简单点，按标号连续选取的这一组局部全纯。即使同高另有分歧点，这些逆像自身仍简单。取积即是 $F(P)$。由 (2659a) 补入参数无穷点，消失阶 $B\lambda_i^*$ 是正整数。因此
$$
             j_i\,\frac{\gcd(f_i d_i,g_s)}{d_c}\mid p_i .
$$
