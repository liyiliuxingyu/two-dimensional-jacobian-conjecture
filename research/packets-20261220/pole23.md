# 只有一次负幂的零线

## G428a　在同一个底重数下计数

继续用 G426 的 $B,\Delta,l,\lambda$。令 $a$ 为满足 $1\le a\lambda<2$ 的正整数。若零线的底重数为 $a$，且其截断非零，则
$$
                 t=u^a,\qquad w=\beta/u+u z,\qquad
                           \beta\in\mathbb C^* .
$$
这些线的条数记为 $J_a$。每条给出一个完整的 $a$ 元旋转轨道，来自不同线的轨道互不相交，由 [G398a](../ramification-20261220/zero22.md)。当 $a\lambda=1$ 时，第一面在商坐标只经过一次非退化仿射变换，故有 $aJ_a\le l$，同 G399b。

设 $a\lambda>1,\ J_a>0$。在自由代入 $t=u^a,\ w=u^{-1}Z$ 中，令 $U$ 关于 $u=0$ 的极阶为 $pW$，首系数为 $F(Z)$，次数为 $pD$。暂不要求 $W,D$ 为整数。则
$$
 W\ge2,\qquad W+(a\lambda-1)D\le a\lambda B/l,\qquad
                   aJ_a\le\min(D,\max(1,D/2)).               \tag{428}
$$
最后的 $aJ_a\le D$ 需要计入重数，下文单独证明。

把 $Z$ 换成 $\beta+u^2z$，复合目标均正则，第一目标在零线有次数 $pL_i\ge p$。因此 $pW\ge2pL_i$。对每个 $2j<pW$，$F$ 在 $\beta$ 处的第 $j$ 阶导数都须为零。否则 $z^j$ 项单独给一个极点。故每个所取根重数至少 $\lceil pW/2\rceil\ge p$。这给 $aJ_a\le D$。

在 $Z$ 最高次 $pD$ 的那一单项上把 $w$ 权由 $1/a$ 改为 $\lambda$。关于 $u$ 的极阶增加 $p(a\lambda-1)D$，且在新权下不超过 $pa\lambda B/l$，因为第一面极阶为 $pB(\lambda-\Delta/B)=p\lambda B/l$。得到中间式。

最后改用 $s=1/u$，则 $dt/t\wedge dw=-a\,ds\wedge dZ$。按 [G247a](../rulings-20261219/rectangle18.md) 的微分证明，存在多项式 $G$ 满足
$$
                    G'-\frac1{pW}\frac{F'}F G=1 .
$$
该论证只需 $s$ 的最高次为正和外积是所给单项，适用于 Laurent 代入。每个 $F$ 的不同根都是 $G$ 的根。若有两个以上，则 $\deg G=\deg F/(pW)=D/W\le D/2$。若至多一个，取上界一即可。由此得 (428)。特别没有预设这个次级面一定有零根或一定发生真正分裂。

## G428b　将条数换为总权

对 $1<a\lambda<2$ 置
$$
             D_a^{\rm up}=\frac Bl+\frac{B/l-2}{a\lambda-1}.
$$
若有这种线，则 $D\le D_a^{\rm up}$。将 (428) 末式用 $D_a^{\rm up}$ 代入、除以 $a$ 后向下取整，负数改零，得到 $J_a$ 上界。每条非零截断付出权至少为底重数。保留一条权一，即使实际不存在零截断也允许这样放宽。对其余 $T-1$ 条，从小到大依次用满各 $a$ 的上限，未满的条数按 $\lceil2/\lambda\rceil$ 付权。所得总数不超过实际 $S_0$，因为任何可行的较大权若能改用较小者，只会降低总和。这个下界没有把一个首面根自动当作实际零线。

例如 $B=32,\ \Delta=18,\ l=16$ 时 $\lambda=3/5$。底重数二或三的非零截断都只有一次负幂，$D_a^{\rm up}=2$。因 (428) 给 $aJ_a\le1$，两种都不能出现。若 $T=4$，总权至少 $1+3\cdot4=13$。
