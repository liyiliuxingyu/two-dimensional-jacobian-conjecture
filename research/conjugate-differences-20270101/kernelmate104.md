# 同一个有理空间检测伴随的相位

## G6933a　从分裂域中回到多项式

恢复常 Jacobian 假设。由 G6929 与 G6932，对 $a\in\mathbb Q^N$，
$$
 \begin{aligned}
  a\in P
   &\iff \partial_x\sum_i a_i g_i=0\\
   &\iff \sum_i a_i g_i\in\mathbb C[t].
 \end{aligned}
$$
第一行直接用面积。为得第二行，由 $a\in P$ 把和写成区组和的有理组合。每个区组和由 G6929b 是 $\mathbb C[t]$ 中的多项式，其他区组只是它的共轭。反向因固定 $t$ 求导自然成立。这里没有把 $\mathbb C(t)$ 在整个分裂域中当作相对代数闭。

## G6933b　从最高次得到的生成判据

若 $N\nmid M$，$P$ 不能含有 $r\mid M,\ r\mid N,\ r>1$ 对应的任何完整周期空间 $V_{N/r}$。否则在一个同余类求和，$g_i$ 的首项相位完全相同，和的最高 $z$ 次为 $M$，违反其为 $t=z^N$ 的多项式。

该推导甚至允许这个周期空间起初未必为 $\Gamma$ 不变子空间。若预先知道实际区组存在，就回到 [G6910](../simple-directions-20270101/leadingtrace103.md)。下面区分这两种条件的强弱。
