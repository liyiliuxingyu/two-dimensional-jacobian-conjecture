# 同一个留数分解到各子簇

## G1032a　精确递推

若 $y$ 遍历 $x$ 的所有下一结点，记 $u=u_{x,i}, k=n_y$，写 $p_{u,h}=[Z^h]p(u+Z)$。则
$$
  \mathcal M_x(p)=\mathcal E_x(p)+
       \sum_y\ \sum_{h=0}^{\deg p}
                t^{(h+2-k)\delta}p_{u,h}\mathcal M_y(w^h).
                                                               \tag{1032}
$$
证明只需处理 $j<j_x$。由 G1031a，每个 $t$ 系数是有理函数，故其无穷处的 $z^{-1}$ 系数为各有限中心处的一次负幂系数之和。单根处 $k_i=1$ 时 $\alpha_j$ 为正整数，无贡献。

## G1032b　逐项核查尺度

在一个继续簇，把 $U_{x,j}\prod_{\nu\ne i}G_{x,\nu}^{\alpha_j}$ 乘 $p$，在 $z=u$ 展为非负幂。另一个因子可写为
$$
      G_{x,i}^{\alpha_j}=
        \sum_{m\ge0}t^{m\delta}(z-u)^{k\alpha_j-m}
                           [w^{k\alpha_j-m}]G_y(w)^{\alpha_j} .
$$
与一个 $l$ 次 Taylor 项相乘后，要取一次负幂，只有 $m=k\alpha_j+l+1$ 可用。由于 $\delta>0$，每个 $t$ 阶只需有限项。把 Taylor 项中的 $p$ 分开，再用 (1030)，每个 $p_{u,h}$ 所带的总幂为
$$
       A_x\alpha_j-B_x+(k\alpha_j+h+1)\delta
                      =A_y\alpha_j-B_y+(h+2-k)\delta .
$$
从母结点取的全部 $j<j_x$ 正好是 $S_y$，因此得到 (1032)。这里没有把非有理的首式从一个中心延拓到另一个中心。
