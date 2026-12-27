# 终点首式多出一个零系数

## G1166a　取极限前不交换两个无穷展开

现取 $\mu=\delta=1/u$，仍设 $(u-1)h>1$。这是 [G889b](../single-20261221/rotation35.md) 的 $r=0$。在 (1163) 取 $m=1$，故 $j\ge k+1$ 时 $\operatorname{ord}_f b_j\ge c$。恰在 $c$ 阶且能贡献 $I$ 的只可能是 $i=0,\ j=k+1$。因为 $i\ge2$ 需要至少 $2c$ 阶，$j\ge k+2$ 的阶也严格大于 $c$。故
$$
       [f^c]I=(\beta(0)-\alpha(0))[f^c]b_{k+1} .
$$
这里读的是 $(z-\alpha)/(z-\beta)$ 的负一次系数。两中心不同，由 G1164 得 $[f^c]b_{k+1}=0$。

## G1166b　终点的两多项式

只取重根组，将其中的每个根减去 $\beta$ 再除以 $f^{1/u}$，以极限作根得到两首一多项式 $P(w),Q(w)$，次数 $qk,pk$。由 (1163) 的二项展开，$[f^c]b_{k+1}=[w^{-1}]P^\lambda Q^\nu$。所以
$$
     \boxed{\qquad  q\lambda+p\nu=1
           \quad\Longrightarrow\quad [w^{-1}]P^\lambda Q^\nu=0 .\qquad}
                                                               \tag{1166}
$$
特别对 $\lambda=1/q,\nu=0$ 可用。若 $r>0$，则 $(k+1)\delta>c$，上面的 $[f^c]b_{k+1}$ 自动为零，不能推出 (1166)。
