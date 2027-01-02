# 第一边截断给出的更强次数界

## G2917a　截到第一边的整数指数

令
$$
     b_1=\operatorname{lcm}_{n_y+j'\ge l,\ v_{j'}\ne0}
                  \operatorname{den}\left(\frac{n_y+j'}B\right),
     \qquad  a_1=\frac{b_1}{\gcd(b_1,\beta_c)} .
$$
记 $D^{[l]}$ 为截到 $Y^l$ 的中心。G255 强迫该项非零，故 $b_1\ge B/l$。固定 $l-1<\sigma<l$ 且 $\sigma>1$，则 $b_\sigma=b_1$。在 G2916 的移动底圈上，直接重做 G2909 的辐角原理。对本部分所属粗盘的任一 $D^{[l]}$ 及 $|\omega-D^{[l]}|=o(|Y|^\sigma)$，
$$
 \deg_{S\cap\{|X|\le\rho_Y\}}(\omega)
     =\frac{K_c}{\beta_c}
       -\mathbf 1_{\{D^{[l]}\text{ 出现在 }S\}}
                \frac{\Delta_c^+}{\operatorname{lcm}(b_1,\beta_c)} .
                                                               \tag{2917}
$$
出现的判断按 G2906 将 $b$ 换为 $b_1$。该式计算剪去领圈后的解数，不能当成整个 $S$ 的解数。

## G2917b　单个局部部分的下界

故
$$
      K_c\ge\Delta_c^+/a_1,\qquad a_1\ge2 .
$$
由 $b_1\mid b$ 有 $a_1\mid a$，上式至少与 G2909a 一样强。又 G365a 给 $B_c,h_i<B/l\le b_1$。故真实轴及原线均不会有一个高度与任一 $D^{[l]}$ 在 $Y^l$ 次及以上相同。否则按本原参数大圈的转动，$b_1$ 整除其归一化的高度次数，矛盾。

用 G2910 的补法，可把这里的外圈按 $a_1$ 个中心补成盘。每个中心这次有 $z_1=\phi_c/\operatorname{lcm}(b_1,\beta_c)$ 条外圈，局部次数仍为 $\delta_c$。
