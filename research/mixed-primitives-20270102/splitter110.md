# 先保留按中心分开的偏移项

## G7440a　选择共同的局部展开域

在包含全部中心与根的 Puiseux 域内写 $G-\lambda$ 的纵根为 $b_i+\epsilon_{ir}$，$1\le r\le v m_i$，$\nu(\epsilon_{ir})\le\rho_i$。把 [G7438](circlederiv110.md) 的主因子在 $y=\infty$ 展开，
$$
 \begin{aligned}
 \Phi&=h^{\mu l}N^l\prod_i\left(
       (y-b_i)^{n_i}\sum_{L\ge0} A_{i,L}(y-b_i)^{-L}\right)
 \end{aligned}
$$
其中每个求和与本中心的幂一起置于乘积内。$A_{i,L}$ 是
$$
          [z^L]\prod_{r=1}^{vm_i}(1-\epsilon_{ir}z)^{l/(3v)} .
$$
所以 $\nu(A_{i,L})\le L\rho_i$。即使 $\rho_i$ 为负，此估计仍由每个单项的总次数得到。

## G7440b　取负一次系数只需有限项

对一组选择 $L_i\ge0$，纵变量的因子为
$$
                    R_{\boldsymbol L}(y)=\prod_i(y-b_i)^{n_i-L_i}.
$$
其最高次为 $lk-\sum L_i$。因此只需 $\sum L_i\le lk+1$ 的有限组选择。等号以下的项也须保留，因为对部分负次幂展开时，中心平移会贡献更低次项。

这一步之后，可在每一项上单独取部分分式。先对无限乘积在某个有限中心直接求值则没有这样的正当性。
