# 两个变化阶下的精确极阶

## G1721a　逐组相加

仍取 G1719 的输入。第一次伸缩后，$F'=h G^{h-1}G'$，故 $d-1$ 条临界根趋于 $G'$ 的根，变化阶为 $\lambda$。其余 $d(h-1)$ 条恰为 G1720b 的各组。对雅可比求阶，由 $a_\alpha=hd-1$ 得
$$
       \mu_\alpha=(d-1)(\lambda-1)+d(h-1)(\Lambda-1).
                                                               \tag{1721}
$$
由 G1718b，$Q$ 的首个非整幂来自 $d\beta$ 次。它经对 $P$ 反复求导后永不消失。因此
$$
        t_\alpha(j)=\max(0,jm-d\beta).
$$
对 $j=e-1$，因 $H<D$，$d\beta< e\rho+1-m$ 且 $\rho\le d\le m/2$，上式取第二项。

## G1721b　控制可能超过法向次数的部分

由 (1720) 解出 $\beta$ 代入，可得
$$
 \begin{aligned}
 t_\alpha(e-1)
   &=em-d-\frac m\Lambda\left(e-\frac{d-1}{\rho}\right)\\
   &<em(1-1/\Lambda).
 \end{aligned}
$$
严格性是因为 $\rho\Lambda>\rho\lambda=m$。G1714b 关于 $h_\alpha$ 的界只用第一目标，仍成立。于是
$$
           \frac{t_\alpha(e-1)}{e}-h_\alpha
                    < \max(1,\rho)-m/\Lambda .                \tag{1721a}
$$
下面由此区分哪些真幂可能在 G1716 中贡献足够大的极阶。
