# 雅可比右边的三项修正

## G963a　去掉次高项

置 $m=(3n+1)/2,\ L=2d$，及
$$
  \begin{gathered}
     \rho=nx/(3n+1),\qquad \eta=-(2n+1)x/(3n+1),\qquad Q=w+\rho,\\
    b=\rho+\eta,\qquad z=-\rho\eta,\qquad l=-na/m,\qquad Z_2=z+lW .
  \end{gathered}
$$
这里 $l$ 是复系数，区别于 G899 的正整数。把 (960b) 除以 $\kappa W^{-L}$，得
$$
 \begin{aligned}
   \mathcal R
     &=(Q-\rho)^{n+1}\big((Q-\rho)(Q-\eta)+aW\big)^n\\
     &=Q^{2m}-m Z_2 Q^{2m-2}+Z_3 Q^{2m-3}+\cdots,\\
        Z_3&=-2m b z/3-m b l W .
 \end{aligned}                                                 \tag{963}
$$
确实 $(2n+1)\rho+n\eta=0$。不取 $aW$ 时，根的二、三次幂和分别是 $2mz,2mbz$。取一次 $aW$ 后去掉一对根，余下根和为 $-b$。

## G963b　首系数比较

按 (930) 用 $Q$ 配方，沿用 $P,B,C,h,G,R,D$。有
$$
       pP'R-2PR'=\kappa W^{-L},\qquad
                        G/P\big|_{W=0}=-x^2/4 .
$$
后一式直接由 (962) 配方。$A=WP$ 是 $2d+1$ 次多项式，$A(0)\ne0$，一切非零根均单纯。令 $s=\sqrt P$，由
$$
             (R/s^p)'=-\kappa W^{-L}/(2s^{p+2})
$$
如 G931a 积分，得 $R=b_0 s^p+O(W^{1-4d})$，其中 $b_0\ne0$。
