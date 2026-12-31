# 通过参数导数求出精确次数

## G5251a　先验证余项不消失

设 $A\sim A_0 w^{2j}, B\sim\beta w^z,\ \nu=-\Delta\beta,\ a=\nu^2$，并令 $T=(V^\circ/a)^{1/N}\sim w_0$。由 [G5063](../ramification-traces-20261230/primitiveeven80.md)、[G5073](../ramification-traces-20261230/leadingpsi80.md)，
$$
  U^\circ=R_0\nu^3 T^{3s}+C_1 T^\rho+o(T^\rho),\qquad
  C_1=\frac{\beta^3}{2A_0}\sum_{i=0}^4
           \frac{(-1)^i\binom4i}{is-\mu}\ne0 .
$$
这里 $\rho=2+3z-2j\ne0$。例如也可先用 $X=0$ 的值计算，再用 [G4971](../shift-relations-20261230/stationary79.md)。后一替换的误差指数 $3-4N$ 严格小于 $4\rho$，因 $N+\rho=5z+2$。

## G5251b　可对形式级数求导

在 $T^{-1/4}$ 的 Laurent 级数域逐项求导。由 G5248，
$$
    \frac{B_1}{A_1}
       =\frac{3}{2}R_0\nu T^s+\frac{\rho C_1}{2s a} T^{s-\mu}
                   +o(T^{s-\mu}).
$$
从而 $4(B_1/A_1)^2-9R_0^2 V^\circ$ 的 $T$ 次数恰为 $2s-\mu$。因 $V_X^\circ=2A^\circ Y^\circ$，得
$$
 \begin{aligned}
       \deg_b A_1&=4(2j+z)-(5j+t-2)=7j/2+2z+1,\\
       \deg_b\Xi&=2\deg_b A_1+4(2s-\mu)=12z+10-5j .
 \end{aligned}
$$
这也复核 G5250 中没有更高阶的抵消。
