# 把大素数从系数界中消去

## G2105a　分开三个短和

固定 G2104 的 $u,r$。写
$$
  \begin{gathered}
    \Delta_I=pP D_u,\quad D_u=\sum_x d_x\zeta^{Pux},\\
    S_J^+=P B_b,\qquad
    S_K^+=p H_K,\qquad
        H_K=\sum_{x,y} f_{xy}\alpha^{Kx}\beta^y .
  \end{gathered}
$$
这里 $B_b=B_b^+$，$f_{xy}$ 只在随 $y$ 变化的层取相应指标值，其他层取零。$K\equiv1\bmod P$，故不随 $y$ 变化的层确实无贡献。所有 $D_u\ne0$，因为 $d_x$ 非常数。所有 $H_K\ne0$ 也成立。若 $h\mid K$，由 $P\nmid m$ 即得。若 $p\parallel K$ 且 $H_K=0$，按 $\Phi_P,\Phi_p$ 依次作差，则任两列 $f_{xy}-f_{xy'}$ 与 $x$ 无关。取 $d_x\ne0$ 的一层可知该差为零。于是没有一个层随 $y$ 变化，与 $P\nmid m$ 矛盾。

## G2105b　对每个 $K$ 分别取模

记 (2104b) 分子为 $U_{ru}(P)$，其中只将 $I=Pa,\ J=Pb,\ K=1+Pv,\ D=Ph$ 代入。令
$$
        Z_r(X)=\sum_{u=1}^{p-1}
         \frac{\Lambda^2}{ab}U_{ru}(X)D_u B_b H_K .
$$
这些是次数至多二的整系数环多项式，代数整数 $D_u,B_b,H_K$ 在改变 $X$ 时全部固定。(2104) 给出 $\sum_r Z_r(P)/K=0$。记 $K_r=1+Pv$。按 [G2009a](../slice-differences-20261226/denominator48.md)，有
$$
                  K_r\mid\Lambda Z_r(P) .
$$
这次等式只有第二类分母。若素数幂同时整除两项分母，则它与 $P$ 互素，必整除两下标 $t$ 的差，故整除 $\Lambda$。也可直接将等式乘其他分母的最小公倍数来证明。
