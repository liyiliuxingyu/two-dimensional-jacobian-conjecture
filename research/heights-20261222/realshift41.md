# 非平凡反演的实多项式检验

## G1413a　归一化奇矩

以下重新取 $r_0>0,\ \eta\ne1$。设 $\eta$ 的阶为 $h$，它是 $2c-3$ 的大于一的因子。在 [G1327](../action-20261222/endpointmom40.md) 的有理递推中可令 $c_c=0$，其他系数属于 $\mathbb Q(\eta)$。若末系数为零，对 $\eta$ 的每个共轭也为零。可取
$$
     \eta=e^{2\mathrm i\theta},\quad\theta=\pi/h,\quad
        x=\cot^2\theta\ge1/3,\qquad b=4\eta\sin^2\theta .
$$
则
$$
     M_i/M_0=b^i P_i(x),\qquad
   P_i(x)=\sum_{\ell=0}^i \binom{2i+1}{2\ell}
           \frac{(1/2)_\ell(c-1/2)_{i-\ell}}{(c)_i} x^\ell .
                                                               \tag{1413}
$$
括号表示上升阶乘，特别 $P_0=1$。这里的 $x$ 是实参数，与 G1400 的坐标无关。

## G1413b　直接算常数项

令 $R=e^{\mathrm i t}$，常数项即一个周期内的平均。此时
$$
         D=(2\mathrm i\sin t)^{2c-3},\qquad
         Z=2e^{\mathrm i\theta}
                 (\cos t\cos\theta+\sin t\sin\theta).
$$
将 $Z^{2i+1}$ 按 $\cos t$ 展开，只有 $\cos^{2\ell}t$ 项对积分有贡献。取出 $b^i$ 并除去 $M_0$ 后，每项所余积分与分母积分之比为
$$
       \frac{\int_0^{2\pi}\cos^{2\ell}t\sin^{2c-2+2i-2\ell}t\,dt}
            {\int_0^{2\pi}\sin^{2c-2}t\,dt}
              =\frac{(1/2)_\ell(c-1/2)_{i-\ell}}{(c)_i}.
$$
最后一步可在第一象限分部积分得到，故有 (1413)。
