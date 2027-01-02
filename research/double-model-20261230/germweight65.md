# 允许在方向变量上乘全纯函数

## G3879a　只取无穷的有限项

在 $\gamma$ 附近取任意全纯函数芽 $\varphi$，设
$$
                  h_\varphi=[H_*\varphi(a)]_{\ge0,v} .
$$
这属于 $\mathbb C(t)[v]$。确实 $a-\gamma$ 在 $v=\infty$ 至少一阶零，$H_*$ 只有 $B$ 阶极点，故仅用 $\varphi$ 的有限 Taylor 系数。可把方向盘缩到其闭包上 $\varphi$ 有界的范围，再做 [G3767](../split-scales-20261230/onebranch64.md) 的围道选择。

在所有围道上，乘子模有统一上界。因此 [G3801](../split-scales-20261230/allwidths64.md) 的逐弧有界性仍给 $h_\varphi\in\mathcal O(Z)$。G3877 的同一留数计算还给
$$
             h_\varphi-H_*\varphi(a)=O(|U|^{-1/N})            \tag{3879}
$$
在每条真轴的无穷端成立。

## G3879b　终式图上的多项式部分

由 [G3802](../split-scales-20261230/inside64.md)，在第 $i$ 图取自身围道时，极限在 $X$ 无穷所用的函数为
$$
                H_1^{1/p}\varphi(H_1^q/H_2^p).
$$
比值 $\mathcal R=H_1^q/H_2^p$ 满足 $\mathcal R(\infty)=\gamma$。其对数导数是非零常数除以 $H_1 H_2$，故 $\mathcal R-\gamma$ 在无穷零阶为 $SM-1>M$。所以这一次多项式部分恰为 $\varphi(\gamma)L(X)$。其他盘与普通等模线的贡献除以 $s^l$ 后仍趋零。沿每张图得到
$$
             h_\varphi-\varphi(\gamma)h=O(s^{l-1})
$$
在有界 $X$ 上成立。这里从最高系数消失降到下一整数幂，使用了有限项代入后的亚纯性。
