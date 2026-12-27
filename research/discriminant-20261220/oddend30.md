# 情形 I 的两个额外假设都可撤去

## G647a　平移后的平方和

继续 G646。$Z=n_{i*}/k\in1/k+\mathbb Z$。把各 $t_{ic}=n_{ic}/2$ 尽量平均分成 $l_c$ 个整数，用 $Z$ 逐个减去它们，得向量
$$
             v=z+\mathbf1/k,\qquad z\in\mathbb Z^\ell .
$$
其和仍为 $\delta_i$，平方和比 $\|b(n_i)\|^2$ 多 $\epsilon_i$，理由同 G613b。于是 (646b) 左边等于
$$
 \begin{aligned}
 &m\|v\|^2-2(\mathbf1\cdot v)^2+\mathbf1\cdot v+m(1-1/k)\\
 &\qquad=m-1+\sum_{j=1}^\ell(kz_j^2+3z_j)
                             +2\sum_{j<d}(z_j-z_d)^2 .        \tag{647}
 \end{aligned}
$$
$k\ge3$，故单项和非负。若 $z$ 不恒定，则 $\ell\ge2$ 且差平方和至少为 $\ell-1$，可将最小值所在坐标与其余坐标逐对比较。故 (646a–b) 要求
$$
       2(\ell-1)<1+\frac{\ell(k+2)}{k(k+1)^2}
                                 \le1+5\ell/48 ,
$$
对 $\ell\ge2$ 不成立。因此 $v$ 恒定，取各组均值也有 $b(n_i)=\alpha\mathbf1$，$\alpha\in1/k+\mathbb Z$。

## G647b　这条轴不能承担全部权重

由 (603a)、(645) 的极化，
$$
       0<m Q(V_i,V)=k\alpha\Delta .
$$
故 $\alpha\ge1/k$。所有轴的均值向量 $b(n_j)$ 线性无关。为核对适用范围，G637c 只用两轴不交、同组根差严格下降、$\sum_j R_j V_j=V$ 及 (603a)，这些在 G645 后全部成立，与 $k$ 无关。再由 (645) 及 (602a)，在坐标和为零的空间上 $b$ 为单射。现在 (550) 给
$$
               \sum_j\lambda_j b(n_j)=\mathbf1/k .
$$
右边已是 $b(n_i)$ 的倍数。由线性无关，必只有这一条轴，且 $\lambda_i\alpha=1/k$，与 $\lambda_i\ge k+1$ 矛盾。这排除了 $k_*>1$。

## G647c　本卷归约的范围

在 G593 所规定的情形 I，G645 排除有限真轴，G646–647 排除星号重数大于一，故 G644d 给出
$$
                          B=b+1 .
$$
由此 G611–619 及 G623–630 的归约覆盖整个情形 I。这里未断言 (630a) 无解，未把这一结论推广至情形 II 或其他未归约的情形。也没有从计算例子推出雅可比猜想。
