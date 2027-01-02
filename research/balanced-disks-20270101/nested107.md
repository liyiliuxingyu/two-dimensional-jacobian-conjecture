# 原盘与新盘放在同一纵次中

## G7188a　不同于原来的整数高度

对任意整数 $k\ge1$，记 $\mathcal W_k=\mathcal V_{k/g_0}$，$\mathcal W_k^-$ 是其中纵次严格小于 $kB_0$ 的空间。由 [G7072](../paired-branches-20270101/localquantitative105.md)，原盘极指数界已保证纵次不超过 $kB_0$。G7184 的根计数也适用于任何 $\mathcal U$ 的非零元素，故
$$
              \mathcal U_k\subseteq\mathcal W_k,\qquad
              \mathcal U_k^-\subseteq\mathcal W_k^- .
$$
这里从新盘有界推出原盘的指定上界使用了全局性。对任一局部多项式，若给定纵次上界，也可用部分分式逐项证明。

## G7188b　局部坐标的包含

对每个底值取 G7178 的 $D_c$，除以 $D_c^k$ 后写部分分式
$$
          c_0+\sum_i\sum_{h=1}^{kN_i}c_{ih}(y-b_i)^{-h}.
$$
由 [G7033](../paired-branches-20270101/localdenominator105.md) 至 [G7034](../paired-branches-20270101/localnecessity105.md)，$c_0$ 的界都是 $\nu(c_0)\le0$，真低次时为零。对原盘与新盘，分别有
$$
         \nu(c_{ih})\le h\rho_i,\qquad \nu(c_{ih})\le h\theta_i .
$$
因为 $D_c$ 在原盘的极指数为 $E_i/g_0$，在新盘上为零。故局部商只在原正组出现，且是否含纵首列不改变这个商。注意 $k$ 现在无须被 $g_0$ 整除。
