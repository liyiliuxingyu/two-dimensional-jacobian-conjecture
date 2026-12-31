# 每条正后继都消耗更早的一次分母增长

## G6244a　沿各条路径单独读取

沿 G6243，$\theta$ 取在 $\gamma$ 与 $\alpha_j$ 之间。对每个 $E\in\mathcal E(\theta)$，用 [G3020](../local-fibres-20261227/nodepieces56.md) 的整数
$$
          B_E=\gcd(M_E,J_E,\{h_i\}_E,\{m_t\}_E)
$$
其中 $h_i$ 是其下原线或轴的参数权，$m_t$ 是终式重数。G6243、[G3025](../local-fibres-20261227/statecut56.md)、[G3026](../local-fibres-20261227/stateequivalence56.md) 给出
$$
       b\nmid B_E,\qquad
       \nu_E=\max\{\rho>\gamma:\rho\in\Lambda^+,\quad
                                      B_E\rho\notin\mathbb Z\}.
$$
这里 $\nu_E$ 是其下最后分裂指数的最大值。切口可能并非该段的出生点，但从出生到切口没有分裂。G6231 时出生点就是 $\gamma$，短边情形是根段。

## G6244b　计数约束

记 $K_E$ 为该段以下终式的 $J$ 总和，则
$$
         \frac{\gcd(b,B_E)}{b}\,J_E\le K_E<J_E,\qquad
                         \sum_E K_E=s^+ .
$$
左端采用 [G3026](../local-fibres-20261227/stateequivalence56.md)，其所用严格高于出生指数的分母公倍数正是 $b$。故至少有一个标记权或终式重数不能被 $b$ 整除。实际上每个 $E$ 都有这样的后代，因为 $b$ 整除其自己的两个整数。若 $b$ 为素数，则每个 $E$ 下恰再分裂一次，且在同一个最大非整指数。路径长度用 [G3027](../local-fibres-20261227/depthbound56.md)，指数相同用上式的 $\nu_E$。
