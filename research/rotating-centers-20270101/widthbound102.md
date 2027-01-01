# 匹配支离固定图线的最深权重

## G6796a　不可能比首次权重还近

令
$$
          a_0=rd_\infty,\qquad
              \kappa=r(W-\tau_0)=a_0(1+n/d)-h>0 .
$$
取 G6793 的任一支。若 $b_i/s_i>\kappa$，则偏离固定图线的权为 $\tau_0+b_i/(r s_i)>W$。此时 $X$ 的首项仅来自固定图线，$Z$ 的首项仅为 $Y$ 的一次项。于是
$$
      \operatorname{ord}X=a_0s_i,\qquad
              \operatorname{ord}Z=(h-a_0)s_i+b_i .
$$
两者的比要求 $(h-a_0)s_i+b_i=(n/d)a_0s_i$，矛盾。因此 $b_i/s_i\le\kappa$。

## G6796b　达到界的支

若取等，代回 $Y=t^\kappa W_1$，令 $W_1$ 在支上趋于非零值 $w_1$。本原关系 $Z^D/X^E\to c$ 强迫 $Q(w_1)^D=cP(w_1)^E$。确实若 $P,Q$ 有一方消失，另一方也须消失，违反 G6780。故到本原参数的次数 $m_i$ 满足
$$
                   d m_i=a_0s_i,\qquad
                        b_i=\kappa s_i .
$$
以下从本原参数反向解方程，核算每个 $w_1$ 都贡献了多少支。
