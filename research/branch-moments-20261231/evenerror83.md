# 目标扰动的偶部多降一次权重

## G5290a　把第二坐标的变化写成积分

令 $W(T,X)$ 满足 $V(W,X)=aT^N$，首项 $T$，并令 $\mathcal H(T,X)=U(W(T,X),X)$，$\Psi(T)=\mathcal H(T,0)$。沿 [G4970](../shift-relations-20261230/fixedcoordinate79.md)，
$$
       \mathcal H_X=
        \frac{W X^4-4X^2+16c}{V_w(W,X)} .
$$
为估计 $X^i$ 的系数，设 $W=TZ,\ X=T^z x$。除以 $T^N$ 后第一式是 $Z,x,T^{-1}$ 的幂级数，在 $(1,0,0)$ 对 $Z$ 的偏导非零。所以 $W/T$ 与 $T^{N-1}/V_w$ 均为 $x,T^{-1}$ 的幂级数。

在 $\mathcal H_X$ 的分子中把 $X^4,X^2,1$ 单独保留。对应乘数的 $X^i$ 系数次数依次至多
$$
                        2-N-iz,\quad 1-N-iz,\quad 1-N-iz .
$$

## G5290b　积分使基础次数全为奇数

逐项对 $X$ 积分后，三类项的 $X$ 指数为 $5+i,3+i,1+i$。代入 $X=2/b$ 并除以 $T^\rho$。由 $N+\rho=5z+2$，每一项的 $b$ 次数至多
$$
                          -20z-5-i(4z+1).
$$
这里第二类还可再降两次。若 $i\ge1$，上界已至 $-24z-6$。若 $i=0$，将 $T$ 换为偶级数 $T_0$ 后三类项都只有奇幂，而 $T/T_0-1=O(b^{-4z-1})$。因此
$$
    \eta=\frac{U^\circ-\Psi(T)}{T^\rho}=O(b^{-20z-5}),\qquad
          \operatorname{Even}\eta=O(b^{-24z-6}).
$$
识别真实解用 [G4971](../shift-relations-20261230/stationary79.md)。
