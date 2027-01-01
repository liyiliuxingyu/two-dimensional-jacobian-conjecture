# 任意整数层的线性指标

## G7171a　用中心域而非全分裂域作基

对整数 $k\ge1$ 定义 $\mathcal U_k^-$ 为 $\mathbb C(x)[y]$ 中纵次严格小于 $kB_0$ 且在全部新圆盘有界的元素。记 $\mathcal U_k$ 为放宽到纵次至多 $kB_0$ 的空间。有限原线仍在，故它们是多项式。局部分母采用
$$
                        D_c=a_0\prod_i(y-b_i)^{N_i}.
$$
G7168 说明 $D_c$ 的极指数均为零。[G7033](../paired-branches-20270101/localdenominator105.md)、[G7034](../paired-branches-20270101/localnecessity105.md) 的部分分式判据以及 [G7036](../paired-branches-20270101/confluentdet105.md) 至 [G7038](../paired-branches-20270101/localvolume105.md) 的行列式只用严格分离、共轭置换及高度等式，故均可按新数据使用。

真低次局部格的行列式极指数记为 $\gamma_c(k)$。因 $l\mid N$，连续 $kN$ 个 $\{h r\theta\}$ 的和为 $kN(l-1)/(2l)$，于是 [G7038](../paired-branches-20270101/localvolume105.md) 给
$$
 2\gamma_c(k)=k^2 B_0\nu_c(a_0)+
          k\sum_{O\mid c}\big(rN(\theta-1)+N/l\big).
$$

## G7171b　全局求和消去二次项

将括号改写为 $-(e'_O-1)N/l+rN(\varepsilon_c-1)$。在无穷处后项之和是 $-2B_0$，在有限底值为零。所有底值的 $\nu_c(a_0)$ 之和也是零。故加上起始秩后，
$$
        \chi_k^-=kB_0+\sum_c\gamma_c(k)
                     =-kH'/2=k(1-\delta).
$$
加宽空间的指标为 $\chi_k=1+\chi_k^-$，局部多一列 $D_c^k$，其纵首系数在全部底值的总极指数为零。
