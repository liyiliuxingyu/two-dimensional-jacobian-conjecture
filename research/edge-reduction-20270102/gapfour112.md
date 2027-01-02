# 七个齐次间隙方程

## G7590a　保留八个变量

以后在 $R=\mathbb F_{37}[x_1,\ldots,x_8]$ 运算。令
$$
     g=1+\sum_{i=1}^8 x_i t^i,\qquad
     w=1+\sum_{i=1}^{18}w_i t^i,\qquad w^3\equiv g\pmod {t^{19}} .
$$
逐项比较得到
$$
      3 w_i=[t^i]g-\sum_{\substack{a+b+c=i\\0\le a,b,c<i}} w_a w_b w_c ,
                    \qquad w_0=1 .
$$
若给 $x_i$ 权 $i$，每个 $w_i$ 都有权 $i$。程序从这条卷积公式独立生成所有用到的根系数。

## G7590b　恢复被消去的十一次式

因 $(gw)^3\equiv g^4\bmod t^{19}$，若剩余域中的 $\bar f$ 满足 [G7589](orderfour112.md) 的同余，则
$$
                          \bar f\equiv gw\pmod {t^{19}}.
$$
确实，两个立方的差含有因子 $\bar f^2+\bar f gw+(gw)^2$，其常数项为三，在截断环中为单位。由 $\deg\bar f=11$ 得七个齐次输入
$$
                 T_i=[t^{12+i}](gw),\qquad 0\le i\le6 .
$$
在 $x_i=\bar g_i$ 处应全部为零。这一步没有除以任何非常数多项式的值。
