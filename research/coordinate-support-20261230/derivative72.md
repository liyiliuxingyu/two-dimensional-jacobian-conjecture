# 两处目标极阶不可不同

## G4388a　导数都只读到同一个差

令 $\mu=\operatorname{ord}_s(t_1-t_2)\ge1$。沿其中一支，
$$
 \begin{aligned}
  F_t(s,t_i(s))&= E(s,t_i(s))(t_i(s)-t_{3-i}(s)),\\
  \operatorname{ord}_s V_t&=\mu-d,\qquad
  \operatorname{ord}_s L(1/s,t_i(s)/s)=-N.
 \end{aligned}
$$
最后一式用了 $L_N(1,-1)\ne0$。此处 $V_t$ 表示先将 $V$ 写为 $V(1/s,t/s)$ 再固定 $s$ 取偏导，不能直接用原来的 $V_T$ 代替。

## G4388b　外积给出的共同极阶

换元后 $dS\wedge dT=-s^{-3}ds\wedge dt$。在 $F=0$ 的分支上由 $V_s+V_t t_i'=0$ 得
$$
    -V_t \frac{d}{ds}U(1/s,t_i(s)/s)
         =V_s U_t-V_t U_s=-s^{-3} L(1/s,t_i(s)/s).
$$
故若 $b_i$ 为 $U$ 的极阶，
$$
            -b_i-1=-N-3+d-\mu,\qquad b_i=N+2-d+\mu=e+\mu .
$$
两个极阶相同，违反 G4384 的条件。至此得到交换图的排除判据。这个结论没有从齐次式直接读 $U$ 的极阶，也没有要求两分支横截。两端差异由原来的几何输入提供。
