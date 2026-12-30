# 一次与两条二次支撑

## G4332a　公共开集是两个穿孔底的乘积

设分拆为 $1+2+2$，取一次因子 $a=u+P(x)$。另两因子 $f,g$ 关于 $a$ 首一，且在 $a=0$ 各为非零常数。故 $f=a^2+B(x)a+c$。它的判别式 $B^2-4c$ 无重根且次数至多二，理由见 [G4029](../conjugate-axis-20261230/conic67.md)。不可约性使 $B$ 恰为一次式。同样 $g$ 的中间系数也一次。

倒置 $a$ 后可用 $a,f$ 作坐标，且 $g=\lambda f+H(a)$，其中 $\lambda\ne0,\ \deg H\le2$。在 $f=0$ 上，$a$ 可取任意非零值，故 $H(a)=c_1 a^j$，$c_1\ne0,\ 0\le j\le2$。置 $v=f/a^j$。则公共开集的坐标环为
$$
             \mathbb C[a,a^{-1},v,v^{-1},(\lambda v+c_1)^{-1}].
$$

## G4332b　外积在 a 方向的次数

如 G4317，比对 $v'$ 和 $\lambda v'+c_1$ 两个单位的 $a$ 幂，得 $v'=\phi(v)$，$\phi$ 为一次分式。再有 $a'=L(v)a^\epsilon$，$\epsilon=\pm1$，由在一般 $v$ 上的 Laurent 环得出。$\eta$ 正比于 $a^{j-1}da\wedge dv$，故
$$
                        \mathcal J=\epsilon L(v)^j a^{j(\epsilon-1)}
                                                  \phi'(v).
$$
右边关于 $a$ 的指数不正，G4288 的指数却是 $e_a+j(e_f+e_g)>0$，矛盾。
