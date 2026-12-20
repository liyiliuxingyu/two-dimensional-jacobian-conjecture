# 不需要独根的亏格公式

## G443a　两种微分之比

采用 G442 的任一连通部分 $L$，记亏格为 $g_L$。在这里 $s=1/t$ 及 $V$ 都全纯，$s$ 为到闭圆盘的 $B/\beta$ 次覆盖，边界无分歧。其分歧总阶为 $B/\beta-\chi(L)$，来自对圆盘按分歧值作顶点剖分再拉回。$V$ 的临界点都在各极轴上，因为柱面内行列式非零。一般横截下局部次数为 $e_i$，所以 $V$ 分歧总阶为
$$
                       \sum_i(e_i-1) f_i K_i/\beta .
$$
令 $\tau$ 为正向边界切向量。对亚纯函数 $dV/ds$ 用辐角原理可得
$$
      \sum_{\partial L}\operatorname{wind} dV(\tau)
         =\chi(L)+\frac1\beta\sum_i(e_i-1)f_iK_i .            \tag{443}
$$
左边是逐圈以零为中心的切向量绕数。确实 $ds(\tau)$ 总绕数为 $B/\beta$，两边界切向量绕数之差等于两个微分零点总阶之差。原式中的微分之比在共同零点也按此差计，不需要假设两个临界点集不交。

边界上沿着 $t$ 的顺时针参数取 $\tau$，由外积有
$$
        dV(\tau)=\frac{\mathrm i}{U_w},\qquad
             U_w=(pB)u/w\,(1+o(1)).
$$
后一式用固定底圆上首系数不为零和全部根趋于无穷，一致成立。因此切向量的绕数等于 $w$ 的绕数。由 G442c，每圈 $t$ 转过 $B/\phi$ 个顺时针圈，$w$ 绕零 $\Delta/\phi$ 圈。共 $\phi/\beta$ 圈边界，左边合计为 $\Delta/\beta$。无须把 $V$ 本身的边界曲线预设成圆或单曲线。

## G443b　精确公式及其限制

以 $E_\infty=\sum_i(e_i-1)f_iK_i$ 记带权分歧阶。得到
$$
       \boxed{\quad
       \chi(L)=\frac{\Delta-E_\infty}{\beta},\qquad
       2\beta g_L=2\beta-\phi-\Delta+E_\infty .\quad}          \tag{443a}
$$
所以所有部分的亏格相同，并有
$$
       E_\infty\ge\Delta+\phi-2\beta,\qquad
                     2\beta\mid E_\infty-\phi-\Delta .
$$
另由 $s$ 的分歧总阶扣除极轴处各点的 $R_i-1$，得柱面内 $s$ 的临界总阶为
$$
                        \frac{\sum_i e_i f_iK_i-\Delta}{\beta}\ge0 .
$$
当且仅当 $\beta=\phi$ 且 $E_\infty=\Delta-\phi$ 时，每个部分为一个闭圆盘。亏格零本身不排除多圈边界。

## G443c　回到独根的小双盘

若采用 G435 的独根情形，$b\mid K_i$ 且 $b\mid\Delta$，故 $b\mid\beta$。对任一细截断，其部分数恰为 $\beta/b$，每部分在小盘上有 $\Delta/\beta$ 片。确实在 $1\le|t|\le T$ 的紧圆环上，首项根的近似仍一致，故大 $|u|$ 时没有额外的 $t$ 分歧。延到 G435 的移动圆，再缩为小盘覆盖，均只改变边界的环带。各部分恰有 $\phi/\beta$ 圈，细截断共有 $\phi/b$ 圈，且每圈在 $V$ 方向的次数为 $\Delta/\phi$。

因而在 [G425a](../packets-20261220/contact23.md) 中，只要所选为真极轴，便可在原来的 $m=\Delta/b$ 片内部用
$$
          r=\Delta/\beta,\qquad a=\beta/b
$$
个数所给的划分，即 $a$ 个等大的 $r$ 片组。若 $f_i=1$，该轴的标记为一个轮换，必在某一组内。若 $f_i>1$，同一高度的不同轮换可能在不同组，不能直接对并集如此投影。下章分别处理。
