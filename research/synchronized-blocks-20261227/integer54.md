# 只含整数权重的接触方程

## G2670a　用两组矩阵行相减

对每条旋转截断取其所属原始轴的 $B_i,p_i$，所得向量写为 $\mathbf B,\mathbf p$。由 G2147、G2658 及 G2669，
$$
 \boxed{\begin{aligned}
      \mathsf K\mathbf B&=nl\mathbf1,\\
      \mathsf K\mathbf p&=l\mathbf1-\frac{\sigma}E
                                  D_{\mathsf K}\mathbf1_I,\\
      \sum_i t_i p_i&=\frac{m-m_s}{n\beta}=z .
 \end{aligned}}                                                \tag{2670}
$$
末式因 $\sum_i t_i B_i=m/\beta$，且 $\sigma t=m_s/\beta$。特别 $z$ 精确计入每一轨道的长度。正权出现在未选轴和满足 $J_i>J$ 的选入轴，后者的权至少为 $\gcd(D_i,g_s)/d_c$。

## G2670b　严格增大时的逐轴界

若 $z>0$，由于全部截断之间有正的共同长度，每行 $\mathsf K\mathbf p$ 均严格正。因此
$$
                \frac{e_i}{a_i}<\frac{lE}\sigma\qquad(i\in I).
$$
这给出 G2662 的逐轴严格形式。对未选轴，保留该行的对角项有 $p_i e_i/a_i\le l$。若 $z=1$，则恰有一条正权原始轴，它的 $p_i=t_i=1$。若该轴未选，还须 $j_i=1$ 且 $\gcd(f_i d_i,g_s)=d_c$。
