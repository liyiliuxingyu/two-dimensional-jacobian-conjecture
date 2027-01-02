# 由辅助多项式恢复两个分量

## G7714a　保留非齐次项的两条等式

记 $J=\mathcal L_i(U,V)$，并定义
$$
       W_u(Q)=L A'Q-u A Q',\qquad
       W_v(Q)=L D'Q-v D Q'.
$$
代入 [G7713](auxseries113.md) 的两个等式消去 $Q'$，由首式微分条件得
$$
 \begin{aligned}
      L\gamma p U&=W_u(Q)+uAJ,\\
      L\gamma p V&=W_v(Q)+vDJ .
 \end{aligned}
$$
[形式文件](LayerKernel.lean) 的两个恢复恒等式保留原来的 $uAD'-vA'D$，因此在代入 $\gamma p$ 以前即可验证。

## G7714b　核上的单射

当 $J=0$，若 $Q=0$，则上式迫使 $U=V=0$。所以在核上，只需确定哪些 $Q$ 可以出现。由于 $Q$ 至少有二重原点零，$A,D$ 各有因子 $p$，两个 $W$ 也都被 $p^2$ 整除。除以 $L\gamma p$ 后得到的指数仍为正，模 $n$ 同余于 $1-3i$。

剩下的条件是两个次数界，先保留 $\deg W_u\le3u+1$，后面会从它推出另一个界。
