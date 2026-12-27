# 取满局部次数时的必要条件

## G2131a　次数超过一个截断轨道必有剩余端点

低重根处的任一像 $\Gamma$，若 $w\ge2$，则
$$
              E_b(\Gamma)\le h-\alpha_b-1 .                    \tag{2131}
$$
因为异像项 $H_i$ 为正，同像项由 (2128a) 至少为 $f_i(w-1)-1/j_i\ge0$。所以 $\zeta_b\ge w>0$，由 (2130a) 得证。对 $w=1$ 的像，取满时有两式
$$
 \begin{aligned}
    \sum_{\text{同像}}r_i/j_i&=1+\sum_{\text{异像}}r_i f_i\mathcal B(\Gamma_i,\Gamma),\\
    \sum_{\text{同像}}s_i/j_i&=1-\mathbf1_{\Gamma_0=\Gamma}
                         +\sum_{\text{异像}}s_i f_i\mathcal B(\Gamma_i,\Gamma).
 \end{aligned}                                                 \tag{2131a}
$$
其中只对本底值的 $\mathcal D_b$ 求和。若仅有一条轴给出该像而原线异像，则 $s_i\ge j_i$ 且 $r_i\ge 2 j_i$。若还有别的异像轴，两界都严格。

## G2131b　一次辅助多项式的无穷端

若 $R$ 一次，所有 $i\in I$ 的像都满足 $z=0$，且 $\sum_I r_i f_i w_i'=h$。把 (2127b) 代入 (2122a)，得
$$
                  \xi=w+\sum_{i\in I} r_i H_i .
$$
故任一此类像若 $w\ge2$，同样有 $\xi\ge w$ 和 $E_\infty(\Gamma)\le L-1$。若 $w=1$ 且 $E_\infty(\Gamma)=L$，则 (2131a) 第一行对 $I$ 也成立。这里不要求有低重根。$R$ 非一次时 $z=Z_0(\infty)$ 非零，不能照搬。
