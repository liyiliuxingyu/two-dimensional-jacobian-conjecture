# 在每个中心消去高度的主项

## G7442a　对整个有限和的估计

从 [G7441](centerresidue110.md) 的上界中用 [G7439](lowmasses110.md) 的第 $i$ 个零高度等式消去 $l j_a$，得到
$$
 \begin{aligned}
 &(L_i-n_i)\rho_i+\sum_{p\ne i} L_p(\rho_p-d_{ip})
                         -\sum_{p\ne i}s_p d_{ip}\\
   &\hspace{12mm}=\rho_i-\sum_{p\ne i}
       \big(L_p(d_{ip}-\rho_p)+s_p(d_{ip}-\rho_i)\big)
      \ \le\ \rho_i .
 \end{aligned}
$$
等号的变形只用 $\sum s_p=L_i-n_i-1$。所有差均严格为正。因此其他中心只要有一个 $L_p$ 或 $s_p$ 非零，右端就严格小于 $\rho_i$。没有要求不同中心之间的距离本身为正。

## G7442b　回到整阶有理函数

由于 $\rho_i<1$，每个局部贡献的最高指数严格小于一。有限和仍满足这个严格上界。[G7438](circlederiv110.md) 的 $[y^{-1}]\Phi$ 属于 $\mathbb C(x)$，非零时最高指数必为整数，故在 $a$ 正则。单独取一个共轭中心时没有最后的整数性，不能先判定该中心贡献正则。

[形式核验](ResidueOrders.lean) 中 $\mathrm{residueEstimate}$ 将尺度与距离同乘正的公共分母，直接对任意有限指标集检查上述不等式。$\mathrm{integralPole}$ 核验整阶返回。二项式展开与部分分式的有限化在 [G7440](splitter110.md)、[G7441](centerresidue110.md) 给出。
