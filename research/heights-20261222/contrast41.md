# 多底值路线的反演差

## G1399a　重新固定记号

本节起独立于高度投影的低次排除。采用 [G905](../single-20261221/many35.md) 的多底值输入及 [G1323](../action-20261222/two40.md) 余下的 $u=M=2$。写
$$
    B=2c,\quad k=B-1,\quad d=2L+kr_0,\quad
     \tau=L+cr_0,\quad \epsilon=r_0/d,\qquad r_0\ge0 .
$$
按 [G889–890](../single-20261221/rotation35.md) 及 [G908](../single-20261221/section35.md) 有 $A+C+1=c,\ A\ge2,\ L\mid C$。两个目标的次数参数 $p>q>1$ 重排后为
$$
                 mL=Ad-\tau,\qquad nL=Cd.
$$
这里的 $m,n$ 与前文投影次数无关。下文以小的一个 $q$ 为主。

按 [G1324](../action-20261222/twin40.md)、[G1326](../action-20261222/moment40.md) 的坐标归一化，两个目标 $U,V$ 为 $x$ 上首一、$R$ 上 Laurent 的多项式，次数分别为 $qB,pB$。令
$$
  \eta=-\beta_-/\beta_+,\qquad
       \eta^{2c-3}=1,\quad Z=R+\eta/R,\qquad D=(R-R^{-1})^{2c-3}.
$$
两式在 $(x,R)\mapsto(-x,-R)$ 下不变，且
$$
         R J_{x,R}(U,V)=\kappa_0 D,\quad
        [x^{qB-1}]U=qZ,\quad [x^{pB-1}]V=pZ .
$$
第二个次高系数也可直接从第一个得到。取雅可比的 $x^{B(p+q)-2}$ 系数得两者之比为 $p/q$，至多相差常数。两系数都是 $R$ 的奇函数，故该常数为零。这些结论在 $r_0=0$ 时也成立，来自 (905a)、(905b)、目标根平均的规范化及 G906a。严格宽度仅在 G1325 的零区间才必需。

## G1399b　不能正好对称

令 $\iota(R)=\eta/R$，固定 $x$。则 $U^\iota\ne U$。若 $\eta\ne1$ 且相等，在 $R^2=\eta$ 上 $U_R=0$，因关于 $x$ 首一，$U_x$ 在其上有零点，与雅可比矛盾。若 $\eta=1$，则还有 $(x,R)\mapsto(-x,-1/R)$ 保持 $U$。在其不动点 $(0,\mathrm i)$ 微分为负恒等，故 $dU=0$，同样矛盾。这是 [G990](../lines-20261221/reciprocal36.md) 前后所用的不动点论证，直接适用于任意 $q$。
