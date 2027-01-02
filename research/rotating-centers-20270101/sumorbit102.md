# 同一高重根上的覆盖次数上界

## G6812a　消去每个外端的剩余宽度

由 G6810 至 G6811，
$$
 \begin{aligned}
      (L_*-C)Z_R&\ge C+(SC-1)\vartheta,\\
      \Delta&\ge (SB-1)\vartheta+(B-L_*)Z_R .
 \end{aligned}
$$
分别乘以 $B-L_*$ 和 $L_*-C$ 再加，得
$$
 (B-C)(SL_*-1)\vartheta
      \le\Delta(L_*-C)-(B-L_*)C .
$$
若 $m_R<L_*$，因 $Z_R>0$，右端严格较大。若把 $L_*$ 暂作变量，除去分母后的右端关于该变量严格递增，求导的分子去掉正因子后为 $\Delta(SC-1)+C(SB-1)$。

## G6812b　按全部共轭求和

按 [G249](../rulings-20261219/outer18.md) 的根计数，固定一般 $V$，有 $q(B-T_c)$ 个这样的 Puiseux 根，按全部共轭计，$\sum p\vartheta=M_c$。故
$$
 M_c\le pq(B-T_c)
   \frac{\Delta(L_*-C)-(B-L_*)C}{(B-C)(SL_*-1)} .
$$
因 $e>1$，$L_*<B-C$，这严格改进 [G250](../rulings-20261219/cost18.md) 的第一项上界。又 G6776 的每条图线到目标的两次数相同，均以一次重数进入 $x=c$ 的纤维，故 $T_c\ge e C$。该式只在 $H$ 有极的底值主张，其他高重根还须另计。
