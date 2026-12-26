# 两个五进通用解的首层

## G1779a　先在五元域求解

令 $r=1$ 对应 $h\ne3$，$r=2$ 对应 $h=3$。由 G1778 与 G1684b，仍用 G1772 的同一个 $f_r$，有
$$
          \frac{(c^2\lambda)^{rn}}c a_{rn}
                    \equiv [s^n]f_r\pmod{5^{e+r-2}},
                    \qquad 1\le rn\le2c-1,\quad rn\ne c .
                                                               \tag{1779}
$$
对于两种 $r$，作如下换元，
$$
 \begin{array}{c|c|c|c}
 r&w&s&F_0\\ \hline
 1&1+2z&zw^5&z+3z^2\\
 2&1+z&zw^5&2z
 \end{array}
$$
则 $f_r(zw^5)=F_0$ 模五。此时 $E=r E_z,\ E_z=z\partial_z$，因为 $w^5$ 的导数为零。

## G1779b　直接代入

当 $r=1$ 时，$1-EF_0=w^2$。在 (1758a) 的右端 $1-EF_0+E^2F_0=1+z^2$，左端为
$$
               (z+3z^2)w^6=zw^5(1+z^2).
$$
当 $r=2$ 时，$1-EF_0=w$。用 $H=1/w$ 对 $sH$ 逐次作用 $H E$ 得
$$
             zw^4,\quad 2zw^2,\quad 4z(1+3z),\quad 3z .
$$
末项恰为 $-2z$，故满足 (1772)。两处均有常数项为零，逐阶唯一性给出所列解。
