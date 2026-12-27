# 不需要重算整张矩阵的标量检验

## G441a　两个核

在 G440 中定义 $k=\sum k_j,\ c=\sum_i c_i,\ x=P_s-1$。$c$ 按轴重复计，若同像有三条轴则该像的切向总阶在这里计三次。置
$$
 \begin{aligned}
     T&=\sum_{j=1}^s\frac{\delta_j}{P_j-1}
                    d^{[j]}(d^{[j]})^{\mathsf T},\\
     H&=\sum_{j=1}^s\frac{\delta_j}{P_j(P_j-1)}
                    d^{[j]}(d^{[j]})^{\mathsf T}.
 \end{aligned}
$$
两者半正定，$T$ 逐项非负且每行和一。确实 $d^{[j]}$ 的坐标和为 $P_j-1$，第 $i$ 行和为 $d_i\sum_{j\ge j(i)}\delta_j=1$。于是 $I_k-T$ 半正定，二次型为各 $T_{ii'}(y_i-y_{i'})^2$ 的无序对之和。并且
$$
 \begin{aligned}
    \mathbf1^{\mathsf T}H\mathbf1
      &=\sum_{j=1}^s \delta_j(1-1/P_j)\\
      &=\sum_{j=1}^s (1/P_{j-1}-1/P_j)/D_j
        =\sum_{j=1}^s\frac{k_j}{P_{j-1}P_j}=:\sigma .
 \end{aligned}                                                \tag{441}
$$
这里 $P_0=1$ 正好使差分在首项没有余项。因此 (440) 等价于
$$
     (M-1)\big\{(M-4)I_k+(M-2)\operatorname{diag}(c_i)
                                 +2T-MH\big\}\succeq \Lambda dd^{\mathsf T}.
$$
在所有 $c_i$ 非负的前提下，矩阵左侧仍须与右侧整体比较，不能逐项相除。

## G441b　用各轴的全一向量

代入 $\mathbf1$ 即得
$$
         \Lambda x^2\le (M-1)\{(M-2)(k+c)-M\sigma\}.           \tag{441a}
$$
置 $A_*=pq-p-q$。由 G425b 的首项估计和 $\Gamma_s\ge0$，
$$
  \Lambda\ge A_*\phi^2+g\phi+
           g\frac{(M-1)(M-2P_s)}{P_s(P_s-1)} .
$$
若 $M<2P_s$ 则 $g=1$，因为 $gP_s\le M$。故可在下界中一律令 $g=1$，得到
$$
 \boxed{\quad
     (A_*\phi^2+\phi)x^2
       \le(M-1)\big((k+c-\sigma-x/P_s)M
                              +2x-2(k+c)\big).\quad}           \tag{441b}
$$
当零纤维无分歧时，设有 $T_0$ 条零线，按 G426a 的 Euler 计数可取 $c=M-2k-T_0$，无须知道各奇点如何在像间分配。若要恢复各 $c_i$ 的限制，仍须回到 (440)。

单层时 $\sigma=k/P_s$，$c=0$ 的 (441b) 给出 (426a) 的相同全一检验。多层时保留了每个相邻差 $1/P_{j-1}-1/P_j$。例如极阶一、二各一条，有 $D_1=1,D_2=3$，$P_1=2,P_2=5$，故 $\sigma=3/5$。相对只取 $\Gamma_2$，在第一条轴对角上增加
$$
       (M-1)\left(\frac{M-4}{2}-\frac{M-10}{20}\right)\frac23
         =\frac{(M-1)(3M-10)}{10}.
$$
这一步尚未对 $k,c$ 给出一般上界。
