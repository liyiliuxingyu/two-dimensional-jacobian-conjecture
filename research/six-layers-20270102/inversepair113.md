# 反向构造确实给出核元素

## G7715a　重新组合与微分

给定一个支撑如 [G7713](auxseries113.md) 的 $Q$，令 $U,V$ 分别等于 $W_u(Q),W_v(Q)$ 除以 $L\gamma p$。直接展开得
$$
 \begin{aligned}
     uA W_v-vD W_u&=L\gamma p Q,\\
        A' W_v-D' W_u&=\gamma p Q'.
 \end{aligned}
$$
第一式除去 $L\gamma p$ 得 $uAV-vDU=Q$。第二式除去 $\gamma p$ 得 $L(A'V-D'U)=Q'$。故 [G7713](auxseries113.md) 的导数恒等式给 $\mathcal L_i(U,V)=0$。

## G7715b　第二个次数界自动成立

如果 $\deg W_u\le3u+1$，第一式右边次数至多 $3S+1$，而 $D W_u$ 也至多 $3S+1$。因 $u\ne0$ 和 $\deg A=3u$，有 $\deg W_v\le3v+1$。于是所得的 $U,V$ 同时满足 [G7712](generaljac113.md) 的支撑条件。

这给出双向对应。核由满足 [G7713](auxseries113.md) 支撑及 $\deg W_u\le3u+1$ 的单个多项式完全描述。它不要求在 $A$ 的非零根处求任何逆元。
