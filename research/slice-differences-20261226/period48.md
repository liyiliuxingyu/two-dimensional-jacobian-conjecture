# 由公共截断计算商图上的单值周期

## G1984a　首值为零也适用

恢复 G1968 的阶 $j$ 循环商，光滑图上作用为 $(z,v)\mapsto(\zeta z,\zeta^{-e}v)$，$j\mid m$。光滑情形取 $j=1$。对每个节点 $C$，令
$$
 \begin{aligned}
        P_*(z)&=\sum_{\lambda<q}p_\lambda z^\lambda,\\
        g_C&=\frac1D\gcd\left(jD,\ D(e+\lambda):
                                          p_\lambda\ne0\right),\\
        \alpha_C g_C&=A_C/K_C\quad\text{既约正分数}.
 \end{aligned}
$$
空截断给 $g_C=j$。这些数不因 $D$ 换成倍数而改变。对节点给出的任一普通支，在商上的参数次数和有理轴交数恰为
$$
               \boxed{\quad k=K_C,\qquad I=K_C\alpha_C.\quad} \tag{1984}
$$

**证明。** 固定 G1982 的一个开根解，正向转动底参数 $k$ 圈，以加号表示转动后。$u$ 首项被乘以 $\omega=\exp(2\pi\mathrm i k\alpha_C/D)$。如果回到同一商解，则存在 $\zeta^j=1$ 使 $z^+=\zeta z,\ v^+=\zeta^{-e}v$。因此 $u^+=\omega u$ 为整个级数的等式，$\omega^D=\zeta$。比较截断的各项，必有
$$
              kj\alpha_C\in\mathbb Z,\qquad
              k(e+\lambda)\alpha_C\in\mathbb Z
                                      \quad(p_\lambda\ne0).
$$
反过来，设这些条件成立。令 $\zeta=\omega^D$，则 $(\omega u,\zeta^{-e}v)$ 也是解，且公共截断仍在同一位置，因为 $P_*((\omega u)^D)=\zeta^{-e}P_*(u^D)$，分数幂均按所标出的根取值。又 $\alpha_C(e+q)=r+n_i$ 是整数，故 $u^{Dq}$ 的旋转因子也是 $\zeta^{-e}$。从而这个解和转动后的 $(u^+,v^+)$ 在同一截断图中有相同的 $u$ 首项和相同的 $y$ 常数项。由 G1982 的唯一提升，它们完全相同。即便 $y$ 常数项为零也成立。上述整性等价于 $k\alpha_C g_C$ 为整数，最小正值给所求周期。沿商支计算 $z^j$ 的阶即得有理交数。
