# 逐底值的精确亏格

## G2899a　目标圆盘贡献正项

令
$$
              K_c=\sum_{t\to c}\ell_t,\qquad
              H_c=\sum_{t\to c}h_t^\partial .
$$
在内圈上 $\Omega=uV$ 正向覆盖相应目标盘的边界。这里取正号，即使在 $x$ 上看是一条绕中心反向的圈。每图每个 $S$ 有 $h_t^\partial/\beta_c$ 条内圈，每圈对目标的次数为 $\ell_t/h_t^\partial$，故 $dV(\tau)$ 的绕数合计为 $K_c/\beta_c$。内圈的位置由图类 $t$ 确定，归在相应 $S_c$。

将此式与 G2898 合并。$u$ 的参数圈传递置换各个 $S$，设其共同亏格为 $\gamma_c$，得到
$$
 \begin{aligned}
     \chi(S)&=(B-A_c+K_c-\mathcal H_c)/\beta_c ,\\
     2\beta_c\gamma_c&=2\beta_c-\phi_c-H_c+A_c-B-K_c+\mathcal H_c .
 \end{aligned}                                                  \tag{2899}
$$
后一式右端为 $2\beta_c$ 的非负整倍数。空和为零。

## G2899b　低重根的限制

若 $A_c<B$，则 G249–250 给该处无终式，所以 $K_c=H_c=0$。此时
$$
       \mathcal H_c\ge B-A_c+\phi_c-2\beta_c,\qquad
          2\beta_c\mid\mathcal H_c-(B-A_c)-\phi_c .
$$
用 G248c 的次序，$x-c$ 的零阶 $r_i$ 严格大于 $y$ 的极阶 $s_i$，且 $r_i-s_i\le e_i-1$。由 G2897a，
$$
     \sum_{i\in J_c}(e_i-1-r_i+s_i)h_i
              =(B_c-\beta_c)+(\phi_c-\beta_c)+2\beta_c\gamma_c .   \tag{2899a}
$$
三项皆非负。特别所有轴都达到 $r_i-s_i=e_i-1$，当且仅当 $B_c=\phi_c=\beta_c$ 且每个局部部分为闭圆盘。这里的低重根不能有横截指数一的轴，后文高重根仍须允许。
