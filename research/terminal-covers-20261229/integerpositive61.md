# 两个方向同时给导数次数亏损

## G3545a　把下界同时推到两个目标次数

在 G3544 中 $\tau=(d-b)\rho/d$，所以 $\deg S=\rho/d$。确实若更小，则 $X$ 独有最高次，若更大，则 $f$ 和 $Y$ 中一个独有最高次，因 $b\ne d$。故 $\deg Y=\rho$，以及
$$
 \begin{aligned}
    \rho-\deg J
         &\ge (d-1)(\rho/d-mp)+(B+t)q\\
         &=(B/d+t)q \ \ge q .
 \end{aligned}
$$
而由 $C p-D q=(d-b)(A p-B q)/d$ 可另写
$$
                  (B/d+t)q=\left(m+\frac{C-A}{b}\right)p
                            \ge p .
$$
于是 $\deg X+\deg Y-2\deg J\ge2\max(p,q)\ge p+q$，与 [G3464](../axis-20261229/logarea60.md) 冲突。

## G3545b　小结

至此整比 $b>1,\ b\ne d,\ \rho\ne0$ 已经排除。最先使用的是非固有值集在无穷处的方向，迫使 $f$ 只有一个不同根。最后一步需要同时有 $m,t\ge1$。如果把仅由次数比较得到的正有理数直接换成正整数，就遗漏了 G3544b 中一条轴必须有两种阶的论证。
