# 端值不可能成为奇重根

## G5538a　在第二次开根后比较两端

反设 $c=2\epsilon$，$\epsilon=\pm1$。取 $Z(w)=w+w^{-1}$。令 $\eta$ 遍历 $m$ 次单位根，$w=\eta^2 r^2$。则
$$
     Y_\eta(r)=
          \big(\eta r-\epsilon/(\eta r)\big)
                    B(\eta^2 r^2+\eta^{-2}r^{-2})
$$
为 Laurent 多项式，平方为 $R(r^{2m}+r^{-2m})-Z(\eta^2r^2)$。在 $r\to\infty$ 处 $Y_\eta$ 的首次数为 $N$，首系数为 $\operatorname{lc}(B)\eta^N$。在零处极阶为 $N$，首系数为 $-\epsilon\operatorname{lc}(B)\eta^{-N}$。二者各自与 $\eta$ 无关。

## G5538b　宽度矛盾

取 $\eta^2\ne\theta^2$。$Y_\eta+Y_\theta$ 的最大与最小指数之差为 $2N$。而
$$
                (Y_\eta+Y_\theta)(Y_\eta-Y_\theta)
                       =Z(\theta^2r^2)-Z(\eta^2r^2)
$$
非零，指数之差只有四。Laurent 多项式相乘时两个端点指数分别相加，故 $2N\le4$，与 $N\ge3$ 矛盾。

本节排除的是 $c=\pm2$，并未声称所有满足 $C_m(c)=\pm2$ 的内点也被这一步排除。
