# 轨道整除与真轴限制

## G601a　所有非例外分量受同一个整数约束

每条 $t\ne\gamma$ 的仿射纤维分量 $C$ 都满足
$$
        g\mid\deg(w|_C).
$$
因为绕 $w=\infty$ 旋转，保持该分量的全体根，且传递地置换 (599) 的 $g$ 组，由 G600b 全部根都在这些组中。各组内根数相同。于是置
$$
  s=\sum_{i\notin I_\gamma} \lambda_i K_i/g,\qquad
  h=B/g=\sum_{i\in I_\infty}R_i K_i/g .
$$
有 $s\ge1$，且
$$
 \begin{aligned}
  b+1&=gs+S_\gamma,\qquad 0\le S_\gamma\le g-2,\\
  a_\gamma&=B+g(s+1),\qquad
                    D(s+1)\equiv-1\pmod h,\\
  gh&>mL,\qquad  (s+1)mL\ge h(b+2).
 \end{aligned}                                                 \tag{601}
$$
同余式用 $c(t)\lambda^{-D}\in\mathbb C(t)$，在 $\gamma$ 取阶为 $-1/h-D a_\gamma/B$，必为整数。末行由 G596 及 (598)。这说明在给定 $g$ 后 $S_\gamma$ 是 $b+1$ 除以 $g$ 的余数，且余数不能为 $g-1$。

## G601b　无法分裂的极轴

若 (600a) 中 $\alpha\ne0$ 或 $h=1$，则 $I_\infty$ 是单条轴，且
$$
           K_i=B,\qquad R_i=1,\qquad \lambda_i=A/B-2 .
$$
因为每组 $h$ 个极根单纯，组内旋转对这些根也传递，由 $\gcd(h,D)=1$。这用尽全体 $B$ 个极根。再在有限单极点对 (600) 取阶，得所示 $\lambda_i$。若 $\alpha=0$，$h>1$，则组内极根在首项上重合，不由此推出轴数。

若有 $v\ne\gamma$ 是 $P_B$ 的根，则 (600) 要求 $t_0$ 在它的每个原像处分歧，所以只可能 $h>1$、$\alpha\ne0$ 且 $v=t_0(0)$。该处有
$$
       \operatorname{ord}_0 J_0
            =h-1-\operatorname{ord}_v(P_B)/g \ \ge 1 ,
$$
严格正性还用了 G246d 及 G600b，每个低重根都必须有真轴。反过来，若 $h>1$ 且 $\alpha\ne0$，则 $J_0$ 在零点的阶若按 $\operatorname{ord}_v P_B=0$ 计算会是 $h-1>0$，真轴在该值出现，但由 G598b 该处没有真轴，故也不可能。因而出现这一支时必有唯一低重根，且 $h\ge3$。
