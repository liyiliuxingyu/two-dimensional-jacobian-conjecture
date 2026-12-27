# 终式向外的一侧次数界

## G2835a　把另一条边的位置作为输入

取 $X=s^b,\ z=s^P w$，正整数 $b$ 使 $P=bD$ 为整数，置 $Q=bd,\ E=P+Q$。下文 $P$ 表示权，之前的截断不再使用。写 $t=1/s$，
$$
 \begin{gathered}
         U=s^P F(t,w),\quad V=s^Q G(t,w),\\
 F=\sum_{j\ge0}t^j F_j(w),\quad G=\sum_{j\ge0}t^j G_j(w),
              \quad F_0=H,\quad G_0=K,\\
         N=\deg H,\quad M=\deg K,\qquad
              \theta=P/N=Q/M,\quad R=N+M .
 \end{gathered}
$$
在 (2832) 取 $D$ 后 $U$ 的下一次换边位置 $r_1$，它由 G2834 保证存在。令 $\lambda=b(r_1-D)>0$。按 G2833a 的比值，$V$ 同时换边。把 $w=s^\lambda u$ 代入即得
$$
     \deg F_j\le N+c_j,\qquad \deg G_j\le M+c_j,\qquad
                        c_j=\lfloor j/\lambda\rfloor .         \tag{2835}
$$
以下的局部定理只需 $\lambda>0$，不要求界上一定有新项。

## G2835b　最高外积为常数

置 $\Theta=-t\partial_t$，定义
$$
   \mathcal J(F,G)=(P F+\Theta F)G_w-F_w(QG+\Theta G).
$$
则 $dU\wedge dV=s^{E-1}\mathcal J\,ds\wedge dw$。在上图
$$
     \mathcal J(F,G)=\chi,\qquad P H K'-QH'K=\chi=b\gamma\ne0 .   \tag{2835a}
$$
下面可独立取任意正整数 $P,Q,N,M$ 满足上述比值，用任一有此首式关系的 $H,K$ 为起点。令 $H$ 首一，必要时用常数缩放并同时更改 $\chi$。形式解的每一层都是多项式，不要求只有有限层。
