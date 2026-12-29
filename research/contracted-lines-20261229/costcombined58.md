# 合并两个计数只留下三个不同根

## G3260a　外积中总能使用一项低阶导数

令 $k$ 为 $A$ 在 $\theta$ 的阶，$\delta=\max(k-1,0)$。当 $i>0$ 或 $k>0$ 时，两者恰一为正，用 G3242b 中 $A,C$ 这一对，可得
$$
          2K+x+\tau+2\le p+q+(\epsilon+\delta)\tau .          \tag{3260}
$$
若都为零，则三个系数均为单位。两个 $W(A,C),W(A,B)$ 不能同时消失，否则沿 $U=0$ 各分量会有重根。这些分量不属于 $Q$，也不属于 $P$，因为在 $P$ 上若参数为常数则 $A,C$ 必同时为零。故此时仍可用其中一个单位行列式得 (3260)。

## G3260b　全部未用完的项均非负

令
$$
 \begin{aligned}
 R={}& c-q_f+\sum_{\mathcal Q}\big(d-q_\lambda+e_\lambda q_\lambda\big)
               +\sum_{\mathcal P}(r_\lambda-k_\lambda)d\\
    &+(u-1)p_v+\sum_{\mathcal P}(d-p_\lambda) .
 \end{aligned}
$$
每一项都非负。将 (3259) 及 (3259a) 代入 (3260) 得
$$
             (T+J_0+r_*-4)d+R+\tau+2\le\delta\tau .          \tag{3260a}
$$
因 $\delta\le\max(r_*-1,0)$，有 $T+J_0\le3$。若 $J_0=0$，则 (3259a) 直接给 $K=bq+(T-2)d+\epsilon\tau$。若 $k\le1$，用 $K\ge q+\epsilon\tau$ 和 $K+x\ge p$ 违反 (3260)。若 $k\ge2$，(3260a) 左边至少 $(k-2)d+\tau+2$，仍不可能。故
$$
                    T=2,\quad J_0=1,\quad r_*=0,\quad
                               R+\tau+2\le d .                \tag{3260b}
$$
