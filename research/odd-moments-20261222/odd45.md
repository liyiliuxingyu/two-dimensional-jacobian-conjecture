# 用奇部消失阶加强两端的次数界

## G1701a　先除去横坐标的幂

写 $U^-= (U-U^\iota)/2$、$V^-=(V-V^\iota)/2$，其中 $\iota(R)=1/R$。由 [G1409b](../heights-20261222/laurent41.md)，$U^-=W B_1(x,Z)$，$\deg B_1=N-a-1$，$B_1$ 在 $(x,Z)$ 同时变号下为奇式。因此 $B_1$ 被 $(Z-2)^{(\ell-1)/2}$ 整除，也被 $(Z+2)^{(\ell-1)/2}$ 整除。这里 $Z-2$ 在 $s=0$ 的阶恰为二。由 $W^2=Z^2-4$ 得
$$
 U^-=W^\ell D_1(x,Z),\qquad V^-=W^\ell D_2(x,Z),\qquad
 \deg D_1=N-a-\ell,\quad\deg D_2=N'-a-\ell .
$$
又 $U_\ell=D_1(x,2),\ V_\ell=D_2(x,2)$。

## G1701b　排除纯 $x$ 的最高项

若 $[x^{N-a-\ell}]D_1$ 非零，则为常数，且此前所有较高的 $x$ 项都在反演下不变。取 [G1401a](../heights-20261222/firstmoment41.md) 中的指数 $m=a+\ell-1$。这次 $x^{-1}$ 的系数中，除反演不变部分外，只余上述常数乘 $(m/N)W^\ell$。但
$$
                   [R^0]W^{2c-3+\ell}\ne0
$$
因为指数为偶数，矛盾。交换两目标可得另一式，故
$$
             \deg_x D_1\le N-a-\ell-1,\qquad
             \deg_x D_2\le N'-a-\ell-1 .                     \tag{1701}
$$
由此若 $g=\deg\gcd(P',Q')$，从 (1700b) 还有 $P'/\gcd(P',Q')\mid U_\ell$，故 $g\ge a+\ell$。
