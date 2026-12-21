# 有限端的真轴不能成团出现

## G645a　恢复全部可能的星号重数

以下只假设 [G593–604](../reconstruction-20261220/determinant29.md) 的情形 I。撤去 G632、G636 的两个附加条件。混合型记 $E'=E_0,\ k=1,\ \nu=1$，奇重型记 $E'=E_*,\ k=k_*,\ \nu=2$。其余各线 $E_c$ 有 $k_c=\nu l_c$。置 $\ell=\sum_c l_c=(m-k)/2>0$，见 G539a。对任意向量 $n'$，定义
$$
 \begin{aligned}
 K&=|n'|,\qquad N'=\sum_c n'_c/\nu+(k-1)n'_{E'}/(2k),
       \qquad Z=K-2N',\\
 b_c(n')&=Z-n'_c/(\nu l_c),\qquad
      \delta(n')=aK-mN' .
 \end{aligned}
$$
奇重型有 $Z=n'_{E'}/k$。将每个 $b_c(n')$ 重复 $l_c$ 次组成 $\ell$ 维向量 $b(n')$。它对 $e$ 取零，对 $e'$ 取 $\mathbf1/k$。这是 G604 去掉恒为零的星号坐标后的写法。直接展开 (602)，记 $V'=n'-Ke$，得
$$
 \begin{aligned}
 \mathbf1\cdot b(n')&=\delta(n'),\\
 m Q(V',V')&=m\|b(n')\|^2-2\delta(n')^2
                     \ge k\|b(n')\|^2,\\
 m Q(e'-e,V')&=\delta(n') .                                  \tag{645}
 \end{aligned}
$$
不等式为柯西不等式，末式也可由第二行的恒等式极化得到。此处的 $b(n')$ 为向量，与参数 $b=mr$ 区分。

## G645b　任取一批真轴的整数下界

令 $n'$ 为任意子集的 $\sum_i\lambda_i n(D_i)$。则
$$
        b(n')=z\quad\text{或}\quad z+\mathbf1/k,
                       \qquad z\in\mathbb Z^\ell .            \tag{645a}
$$
事实上各 $n'_c/(\nu l_c)$ 均为整数。普通点的零阶是 $k_c$ 的倍数，原点由 (548) 有 $l_c\mid\lambda_i$ 且零阶是 $\nu$ 的倍数。混合型的 $Z$ 为整数。奇重型若 $k>1$，普通点贡献仍是 $k$ 的倍数，唯有 $P_*$ 上的一条轴给出 $\lambda_i=kf+1$、零阶一，见 (549)。故 $Z$ 的小数部分只能为零或 $1/k$。

据此
$$
 m\{Q(V',V')-Q(e'-e,V')\}
    \ \ge\ k\|b(n')\|^2-\mathbf1\cdot b(n')\ \ge\ 0 .         \tag{645b}
$$
其实这一步只用 $k b(n')\in\mathbb Z^\ell$。乘 $k$ 后即为 $\sum_j n_j(n_j-1)$，其中 $n_j=k b(n')_j$，无须 (549)。在更精确的 (645a) 下，两种写法的末项分别为 $\sum_j(kz_j^2-z_j)$ 与 $\sum_j(kz_j^2+z_j)$，所以不要求各坐标同号。

## G645c　只选有限端

按 (604b)，全部真轴分处 $\infty,\gamma$。写 $V_i=n(D_i)-K_i e$，令
$$
               W_\gamma=\sum_{i\in I_\gamma}\lambda_i V_i .
$$
对 $i\in I_\infty,\ j\in I_\gamma$，式 (632b) 的根差证明逐字适用。它只用不交性、G600b 对 $\gamma$ 根的定位，以及 G601 对无穷根的均分，并不用 $\gamma$ 分量是否为真轴。故
$$
       Q(V_i,V_j)=(K_i/B) Q(V,V_j),\qquad Q(V,V_j)>K_jP/B
$$
由 (603a) 成立。若 $I_\gamma$ 非空，则用 (550) 及 (601) 求和得
$$
     Q(e'-e-W_\gamma,W_\gamma)=(s/h) Q(V,W_\gamma)>0.
$$
这与 (645b) 取 $V'=W_\gamma$ 正相反。故情形 I 必有 $I_\gamma=\varnothing$。从此可以无条件使用该情形下的 (632)。
