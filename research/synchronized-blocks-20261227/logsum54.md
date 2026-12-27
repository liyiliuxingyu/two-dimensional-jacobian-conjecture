# 估计大素数乘积的对数

## G2702a　对计数函数积分

对 $U_0$ 的每个素因子 $\ell>6P$ 写
$$
                     \log\ell=\log(6P)+
                                       \int_{6P}^{\ell}dy/y .
$$
代入 G2701a，在 $6P$ 计算第一项，第二项积分至无穷，得到
$$
                \sum_{\ell>6P,\ \ell\mid U_0}\log\ell
                 \le \frac Q9\left(\log(6P)+\frac12\right).   \tag{2702}
$$

## G2702b　两列的同一上界

在任一列上固定 $\ell\ne P,Q$，删除下标零后每个幂 $\ell^e$ 的倍数最多为
$$
                 \lfloor(P-1)/\ell^e\rfloor+1
$$
个，因原数列共有 $P$ 项。各幂第一项合计至多贡献 $\log((P-1)!)$。加一项只需在实际出现时保留。由 G2699a，所有出现的幂均小于 $P^2$，这是从 $v_j$ 一侧取得的界。一次幂至 $6P$ 的部分用 $\vartheta(6P)$，大于 $6P$ 的部分用 (2702)。其余幂用 $P^2$ 截断。

两列中除 $P,Q$ 外的素因子部分，记任一这样的乘积为 $B$，均有
$$
 \begin{aligned}
     \log B-\log((P-1)!)
       &\le\vartheta(6P)+
              \sum_{e\ge2}\vartheta(P^{2/e})
               +\frac Q9\left(\log(6P)+\frac12\right).
 \end{aligned}                                                 \tag{2702a}
$$
对 $U_0$ 可取 $B=U_0$。若 $Q<P$，亦可取 $B=V_0$。后一列与 $P$ 互素，而 $Q$ 与步长 $P$ 互素，$Q$ 幂的倍数也满足本节的逐幂项数上界。它的第一幂小于 $6P$，全部出现的 $Q$ 幂直接由 $v_j<P^2$ 控制，所以同一个阶乘和各段的 $\vartheta$ 求和已经包含这部分。
