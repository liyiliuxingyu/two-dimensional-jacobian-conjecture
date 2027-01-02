# 从三维环面的外积读出一列

## G4414a　体积乘子

用 $\varepsilon_a,\varepsilon_f,\varepsilon_g$ 表示三个标准指数向量，令 $w_0=\varepsilon_f+\varepsilon_g$。在环面上
$$
    (d\log a\wedge df)\wedge dR
                    =fg\,d\log a\wedge d\log f\wedge d\log g.
$$
限制到曲面的前两个因子之积正比于 $\eta$。在 $R=0$ 处比较变换前后的三形式，$dR$ 的乘数为 $C_0 X^u$，对数三形式的乘数为 $\det M$。由三个单位乘法独立，得到
$$
                        e=M^{\mathsf T}w_0-w_0-u .
$$
此处是在曲面点的环境余切空间中取楔积，可先取前两因子模 $dR$，没有在二维曲面上直接除两个零三形式。

## G4414b　项的置换

等式 $\sigma^*R=C_0 X^u R$ 给支撑上的置换 $\pi$，满足 $M^{\mathsf T}P=u+\pi(P)$。令 $H=\pi(\varepsilon_g)$。消去 $u$，
$$
                M^{\mathsf T}\varepsilon_f=e+w_0-H .
$$
特别记 $A=M_{ag}, B=M_{fg}, D=M_{gg}$，则 $B=e_g+1-H_g\ge e_g$。对 $P=(i,j,0)$ 为 $G$ 的任一项，有
$$
                     iA+jB=D+\pi(P)_g-H_g .
$$
右端只在 $D-1,D,D+1$ 中取值，且对固定的 $H$ 至多两个相邻整数。当 $H_g=1$ 时所有 $\pi(P)_g=0$，故右端恒定。
