# 按陪集交叠计算指标矩阵

## G475a　分开每一个停止高度

采用 G474 任一种截取，假设单值群在无序片对上传递。只选其中的真轴作行。给每条轴选 $\lambda_i\ge\lambda_*$ 且满足 [G421c](../packets-20261220/chart23.md)。总可把截断加深。采用 [G423](../packets-20261220/matrix23.md) 的 $A_i,I$，尤其当加深截断时，$A_i$ 中的 $H_i$ 也必须更新。令 $I^*$ 为全体行只截到 $\lambda_*$ 的交数矩阵。对两实际高度 $\alpha,\nu$，分别属于行 $i,j$，置
$$
        w_{\alpha\nu}
          =\max\{0,\min(d_{\alpha\nu},\lambda_i,\lambda_j)
                                                       -\lambda_*\}.
$$
于是 $\sum_{\alpha,\nu}w_{\alpha\nu}=I^*_{ij}-I_{ij}$，求和限于这两行。有正长度时，两高度在同一实际盘。在 G470 中，这个盘可能容纳不同组。

定义 $Q_{\alpha\nu}$ 如下。不同组取一。同组而同盘，采用 G474 的 $r,a,q_i,t_i$，写 $k=|C_\alpha\cap C_\nu|$。记 $(x)_2=x(x-1),\ D=(M-1)(M-2)$。则令
$$
 \begin{aligned}
     Q_{\alpha\nu}
      &=1-\frac{2(M-1) k t_i t_j}{r s_i s_j}\\
      &\quad +\frac D{(s_i)_2(s_j)_2}
         \left(\frac{k(t_i)_2(t_j)_2}{(r)_2}
                         +\frac{(k)_2 t_i^2 t_j^2}{r^2}\right).
 \end{aligned}                                                \tag{475}
$$
零长度的项可忽略。结论为
$$
  \boxed{\quad
      \operatorname{diag}(A_i)
        \succeq I^*+
        \left(\sum_{\alpha,\nu}
                    (Q_{\alpha\nu}-1)w_{\alpha\nu}\right)_{ij} .\quad}
                                                               \tag{475a}
$$

在 G439b 的每个上方点，对所有已辨认的 $r$ 元部分各自用全对称群平均，剩余片不动。平均只用作正交投影，不要求覆盖的单值群含有这些置换。由 G474b，同一高度同一轴的所有标记投影后相同，因为它们在各部分的基数固定。不同组用不交片集，内积为一。对同组，内积由 G445b 的片对公式按两次独立抽样计算。令 $x$ 是两次选出的标记的公共片数。每个公共部分贡献期望 $t_i t_j/r$。有序不同片对的期望分为同一部分和不同部分，分别给出括号内的两项。因此所得内积为 (475)。按 G439b 先投影，再按高度把标记全部合并，得
$$
      \operatorname{diag}(A_i)-I
          \succeq\left(\sum_{\alpha,\nu}Q_{\alpha\nu}w_{\alpha\nu}
               \right)_{ij} .
$$
移项即得 (475a)。不同组间，保留下来的交叉项就是 $I^*_{ij}$。它可以非零，不能删去。

## G475b　只要判断同余

记 $\Gamma_{ij}$ 为 [G445a](../layers-20261220/kernel24.md) 的平均系数，以本组 $m=ar$ 代入。令
$$
          l_{ij}=a/\operatorname{lcm}(q_i,q_j),\qquad
                    g_{ij}=\gcd(q_i,q_j).
$$
两陪集不交时 $Q_{\alpha\nu}=1$。相交时交集大小是 $g_{ij}$。等价地，若两高度在各自轴上的标号是 $h,h'$，则
$$
   Q_{\alpha\nu}-1
      =l_{ij}(\Gamma_{ij}-1)
         \mathbf1_{\{c_i+h\equiv c_j+h'\bmod l_{ij}\}} .       \tag{475b}
$$
因为两子群的和的指数为 $l_{ij}$，独立平移两陪集后相交概率恰为 $1/l_{ij}$，而平均内积就是 $\Gamma_{ij}$。这也直接从 (475) 得到。

再对每组的 $a$ 个部分作循环平移平均，所得投影空间包含在前一投影空间内。因此用 (475) 的矩阵减去用 $\Gamma_{ij}$ 的矩阵为正半定。该结论是对有长度权的总矩阵成立，单个非对角元的大小可以向任一方向变化。使用实际同余时，不知道 $c_i$ 可保留有限选择作为必要条件。同一批选择须同时满足 (474a) 和 (475a)。
