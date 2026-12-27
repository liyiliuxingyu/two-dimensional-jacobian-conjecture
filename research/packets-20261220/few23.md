# 两至四条二重极轴的浸入问题

## G426a　要排除的情形

从 [G366](../orbits-20261220/group21.md) 的循环商出发。假定

1. $x$ 极轴在商上有 $2\le k\le4$ 条，全部有横截指数二。
2. 其他方向在商上没有真分歧轴。
3. 商到目标的单值群在无序片对上传递。

不要求这些轴的像相同，也不要求 $R_i$ 相同。以下将推出至少有一个有限像支不光滑。反设每个像的本原参数在全部有限点浸入，即 G425d 中各 $c_i=0$。允许任意个不同光滑支在同一点相切或相交。

有多条极轴，故原层不可能只有一条 $r=f=1$ 的极轴。由 [G246c](../rulings-20261219/norm18.md) 和 G245a，首系数只有一个不同根。取此根为 $X=0$，于是可用 G416。按 [G398a](../ramification-20261220/zero22.md) 的证明，$t=0$ 的纤维为 $T\ge1$ 条不交仿射直线。此处只需该纤维无分歧。各线记底重数 $a_i$，限制的 $U$ 次数记为 $pL_i$，$L_i\ge1$。以 $S_0$ 计总权，则
$$
 \begin{aligned}
   M&=2k+T,\qquad S_0=\sum_{i=1}^T a_i L_i<B,\\
   ((p+q)B-1)M&<pq\Delta(B-S_0).
 \end{aligned}                                                \tag{426}
$$
第一式按局部次数积分，柱面的 Euler 数为零，各极轴由 G369c 在每点贡献二。第三式在原层按 G414b 求和，$CZ_*>0$ 使不等式严格。按零除子推前得到 $T_{c_0}=S_0$，总域次数和 $A-B$ 都除以初始群阶。异像同时出现不改变这些等式。

## G426b　把所有层展开为一张表

在 G419a 中将同层的每一条轴逐条列出，得 $R_1\le\cdots\le R_k$ 和 $D_1,\ldots,D_k$。重复相同极阶不改变 $R P-Q$，故本层的 $D_i$ 不变。下文置
$$
 \begin{gathered}
   x=\sum_iD_i,\quad P=1+x,\quad Q=\sum_i R_i D_i,\quad
   \mathcal L=\sum_{i,j}\min(D_i,D_j),\\
   \phi=gb\ge2,\quad \Delta=\phi P,\quad B=\phi Q,\quad
   h=gQ,\quad m=gP,\quad l=vh,\quad 1\le v<b,\\
   A_*=pq-p-q,\quad
   a=\frac{x^2+\mathcal L}{Px}.
 \end{gathered}
$$
这里 $P,Q$ 已换为 G419 的两个递推终值，$x$ 表示整数和。$Q\ge x\ge k$。由 $x\le\mathcal L\le kx$ 和 $k>1$，
$$
                 1\le a\le (x+k)/(x+1)<k .
$$
在 (425c) 中代入全一向量，用 $C\ge A_*b^2+b-1,\ \Gamma v\ge\Gamma,\ Z_*\ge0$，得到
$$
 (A_*\phi^2+g\phi)x^2
   \le (M-1)\left(k(M-4)
         -\frac{g x^2+\mathcal L}{Px}(M-2P)\right).
$$
若 $M\ge2P$，将 $g$ 改为一使约束变弱。若 $M<2P$，由 $M\ge m=gP$ 已有 $g=1$。因此
$$
       \boxed{\quad
    (A_*\phi^2+\phi)x^2\le (M-1)((k-a)M+2aP-4k).\quad}       \tag{426a}
$$
右端在 $M\ge2k$ 严格递增，因为第二因子在 $2k$ 的值为 $2k(k-2)+2a(P-k)>0$，且 $k-a>0$。

## G426c　零线所需的底重数

为免混淆，另记第一面控制的极阶为
$$
             \lambda=\frac{\Delta l}{B(l-1)}
                          =\frac{gvP}{gvQ-1}.
$$
每一条零线有图 $t=u^{a_i},\ w=P_i(u)+uv$，这里的 $v$ 在图中表示自由变量。截断只含负幂，非零时极阶为正整数，不超过 $a_i\lambda$。证明见 (398) 的留数和 G416c。零截断最多一条且 $a_i=1$。所以
$$
       L=\left\lceil\frac{Q-1}P\right\rceil,\qquad
                 S_0\ge1+(T-1)L .
$$
与 (426) 合并，用 $B\ge2Q$，得
$$
       M<\frac{pq\{\phi P+((2k+1)L-1)P/Q\}}
                    {p+q-1/(2Q)+pq LP/Q}=:U(\phi).           \tag{426b}
$$
另有 $M<(\phi Q-1)/L+2k+1$，只用 $S_0<B$。
