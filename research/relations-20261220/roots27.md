# 核查极根、常数项及域次数

## G518a　专门化时不更换根组

取 [G492](../remainders-20261220/growth26.md) 的 Keller 对 $U,V$，顶点为 $q(A,B),p(A,B)$，$p>q>1$ 互素，$A>B$。辅助多项式取 [G506](../remainders-20261220/power26.md) 的 $H=L_{N,M}$，$1\le d=Np-Mq<q$。在 $y=\infty$ 用 $t=1/y$，取一组 $x=X(t)+t^e z$，其终式写作
$$
          U\sim t^{-q\lambda}\Phi(z),\qquad
          V\sim t^{-p\lambda}\Psi(z).
$$
若 $\lambda>0$，$e=1-(p+q)\lambda$，两终式无重根、无公共根。若 $\lambda=0$，$e>1$。两种情况下两终式次数都是 $qm,pm$。不同组的中心之差的阶严格小于双方的 $e$，每组各计全部 $qm,pm$ 条 Puiseux 根，见 [G504](../remainders-20261220/groups26.md)。

先取 $P=U,\ Q=V$，再取 $P=V,\ Q=U$。令 $\alpha,\beta$ 为对应的 $q,p$ 或 $p,q$。固定任一 $P=c$。在每个组中，按 $t^{\alpha\lambda}(P-c)$ 在固定的大 $z$ 圆内数根，极组的首式不变，有限组的首式只是减 $c$。即使后一种有重根，仍按次数计数。圆盘不交，次数合计已是 $P$ 对 $x$ 的次数。所以 $Q$ 极点只落在极组的单根处。$x$ 极方向按 G504c 全部是有限组。一般 $Q=v$ 的 $P$ 有限端只在有限组，两终式非常值，所以预先给定 $P$ 的任一常数值，都只对应有限多个 $v$。核实 G517 的第三条。

## G518b　哪一个系数必须有界

在 $\lambda$ 最大的组，[G507b](../remainders-20261220/unit26.md) 给 $t^{d\lambda}H$ 的极限为次数 $dm$ 的多项式，$dm<\alpha m$，不可能在所有 $P$ 极组首式的根上为零。由此有 G517 第一条所需的端，$\nu=\beta/d>1$，以及 $P,H$ 代数无关。其余极组只使用 $t^{d\lambda}H$ 的**正次数项**系数有界。

确实在极组单根上，$z(t,s)$ 对 $(s-c)$ 的 $i$ 次系数有阶至少 $i\alpha\lambda$。用有限次复合展开，$H(X+t^e z(t,s),t^{-1})$ 的该系数在 $i\ge1$ 时有阶至少 $(i\alpha-d)\lambda>0$。$H(X,t^{-1})$ 不含 $s$，所以这里没有利用尚未证明的常数项有界性。这说明给定根的有限极限与 $s$ 无关，得第二条。

若一条 $P=c$ 分支上 $H=b$，$Q$ 沿此分支非常值，因为 $\{P,Q\}\ne0$。到其完备化取一个 $Q$ 极点。对每个充分小的非零 $t$，极组单根处 $P_x\ne0$，可用 $s=P$ 作横向坐标。重数 $k$ 的限制函数恰为 $(s-c)^k$ 系数，沿该端趋零，但在分支上不恒为零。故非常值，得第四条。这也处理分支与其他仿射分支不相交的可约纤维。由 G517，两个有理表示均排除。

## G518c　下文使用哪个域

记
$$
 \begin{aligned}
  K&=\mathbb C(x,y),\qquad F=\mathbb C(U,V,H),\qquad h=[K:F],\\
  n&=[F:\mathbb C(U,V)],\qquad
  a_0=[F:\mathbb C(U,H)],\qquad b_0=[F:\mathbb C(V,H)] .
 \end{aligned}
$$
则 $a_0,b_0\ge2$，映射次数为 $hn$。$U,H$ 给出的次数为 $ha_0$，$V,H$ 的为 $hb_0$。$d=1$ 时 [G515](../remainders-20261220/uniform26.md) 中的 $q\sum m_\alpha\tau_\alpha$ 上界使用全部组，$\sum m_\alpha=A$。$1\le\Lambda+(B-1)(1-(p+q)\Lambda-1/A)$ 使用实现最大 $\Lambda$ 的组，$1/A$ 是该处速度的统一下界。相乘确实得 G515b，不要求每个低增长组都能保留常数项。

以上是书面复核，仍使用前卷证明的插值及局部商界。下面优先考察 $d=1$ 下 $a_0,b_0$ 较小的可能性。
