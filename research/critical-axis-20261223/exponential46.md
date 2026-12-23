# 需要的素数指数和估计

## G1826a　一个移动频率引理

设 $H\to\infty$，实数 $\beta_H$ 满足对每个固定正整数 $b$ 都有
$$
          H\|b\beta_H\|_{\mathbb R/\mathbb Z}\longrightarrow\infty .
                                                               \tag{1826}
$$
则在任意固定区间 $0<A<B$ 中，对 $AH<P<BH$ 的素数，$\{P\beta_H\}$ 在单位圆周上趋于均匀分布。频率随 $H$ 变化，单用固定无理数的结论不够。

这里使用 [Tao 的 254A 讲义第八讲，命题 18、24](https://terrytao.wordpress.com/2015/03/30/254a-notes-8-the-hardy-littlewood-circle-method-and-vinogradovs-theorem/) 中无条件的素数指数和估计。记 $e(x)=\exp(2\pi\mathrm i x)$。若某个固定非零整数 $b$ 对应的
$$
            \sum_{AH<n<BH}\Lambda(n)e(b\beta_H n)
$$
不是 $o(H)$，取绝对值至少为 $\epsilon H$ 的子列。由命题 18 并约分，可写 $b\beta_H=a/q+\xi/q$，其中 $(a,q)=1,\ q+H|\xi|\ll(\log H)^M$，$M$ 固定。

## G1826b　排除主弧

在命题 24 中把对数节省的幂取为大于 $M+1$，则该和为
$$
                \frac{\mu(q)}{\varphi(q)}
                    \int_{AH}^{BH} e(\xi y/q)\,dy+o(H).
$$
由 $\varphi(q)\to\infty$，大和迫使 $q$ 有界。取 $q$ 固定的子列，积分的绝对值上界又迫使 $H|\xi|$ 有界，违反 (1826) 在 $|b|q$ 的条件。故每个非零频率的和都是 $o(H)$。去掉高次素数幂的贡献 $O(\sqrt H\log^2 H)$，用 $\log P=\log H+O(1)$ 和素数定理，再用 Weyl 判据即得。

下文还用固定模数的素数定理，即每个可逆剩余类在固定正比例区间中有正比例的素数。这也可直接对命题 24 取有限个有理频率并进行傅里叶反演得到。
