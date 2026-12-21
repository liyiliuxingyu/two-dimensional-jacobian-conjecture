# 以分裂损失控制远组常数项

## G510a　只需检查真正分开的组

下文固定 $D_0=1$，$L=L_{N,M}$，顶点系数暂不另调。用 G504 的组及 $S=p+q$。希望每一组都能在 (505) 保留常数项，即
$$
     t^{\lambda_\alpha}L(X_\alpha+t^{e_\alpha}z,t^{-1})
                                 \longrightarrow Q_\alpha(z). \tag{510}
$$
由 G507b，障碍只可能来自 $\lambda_\beta>\lambda_\alpha$ 且
$$
        e_\beta-d_{\alpha\beta}
                     \le\lambda_\beta-\lambda_\alpha .          \tag{510a}
$$
此处 $\beta$ 必为极根组。记它趋于 $\xi$，初始差阶为 $d_0$，直线次数为 $qC,pC$。

若 $d=d_{\alpha\beta}\le d_0$，由 G501a，
$$
     (B-C)(e_\beta-d)\ge (B-C)(e_\beta-d_0)
                                             \ge C-\lambda_\beta .
$$
所以若 $B-C\le S C-1$ 则 (510a) 不可能，因为 $\lambda_\beta<1/S$。

## G510b　已经进入同一个首根以后

若 $d>d_0$，在宽度 $d$ 两组仍有共同的归一极阶 $E(d)$，这是因为临界宽度之前改用不同的完整中心仅使首式平移。写 $m_\alpha$ 为 $\alpha$ 的终式公共次数因子，$\mu_\beta$ 为沿 $\beta$ 在 $d$ 右侧的首个归一重数。凸性给
$$
    \lambda_\alpha + m_\alpha(e_\alpha-d)
                \ \le E(d)
                \le \lambda_\beta+\mu_\beta(e_\beta-d) .
$$
沿 $\beta$ 的重数不增，故 $\mu_\beta\le B-C$。又
$e_\alpha-e_\beta\ge S(\lambda_\beta-\lambda_\alpha)$，有限组时严格。于是
$$
    (\mu_\beta-m_\alpha)(e_\beta-d)
              \ge (S m_\alpha-1)(\lambda_\beta-\lambda_\alpha).
                                                               \tag{510b}
$$
尤其必须 $\mu_\beta>m_\alpha$。若 $\mu_\beta-m_\alpha<S m_\alpha-1$，也排除了 (510a)。

## G510c　统一的充分条件

若每个有极根的高重根都满足
$$
                             B-C\le S-1,                       \tag{510c}
$$
则两节的严格条件均成立，(510) 对所有组成立。特别 $B\le p+q$ 足够。超过这个范围时还可逐对使用 (510b)。这些比较并未排除全部较大 $B$。

若只要求 (510) 的左边在所有组有界，则 G505d 的弱条件已够。下章的次数估计只用到这一较弱的有界性。
