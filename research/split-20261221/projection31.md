# 两个底值分开时的二次投影

## G666a　一个三变量方程

从此至另作说明，假设情形 II 且 $\gamma_1\ne\gamma_2$。于是 $\ell=0$，$j$ 偶，按 G659，固定一般 $H$ 时 $U=\infty$ 的两个端上 $t$ 取不同值。故 $t\notin\mathbb C(U,H)$，从而
$$
 F=\mathbb C(t,U,H),\qquad
        \mathcal L(t,U,H)=0,\qquad \mathcal L\in\mathbb C[T,u,w]
$$
其中 $\mathcal L$ 不可约，变量次数分别为 $2,B_t,qB_t$。置 $N=qB_t$，$A_0(T)=(T-\gamma_1)(T-\gamma_2)$。有
$$
                 [u^{B_t}]\mathcal L\propto A_0(T),\qquad
                 [w^N]\mathcal L\propto A_0(T).              \tag{666}
$$
先看固定一般 $H$。完备曲线上 $t$ 的两个 $U$ 极点处取值为 $\gamma_i$，故首系数在每个 $\gamma_i$ 都为零。在固定一般 $U$ 的双覆盖上，$H=\infty$ 处也是两个端，因为 $qj$ 为偶数。取 G658a 的 $z=-X_0+U/H^q$，首式在 $z=-X_0$ 处非零且无分歧，两个 $t$ 值仍为 $\gamma_i$。说明专门化无额外极点。在 $H$ 无穷、$z=-X_0$ 附近，$Z$ 可分成两张全纯图乘 $H^{qj/2}$，真轴只趋向 $z=0$，故 $t$ 除 $H=\infty$ 外无极点，一般点无极点即处处正则。按 (658) 除去相应的 $H^{-R_i^*}$ 后在该点仍为单位。由此得到第二式。两系数原来只可能为 $T$ 的二次及以下，已有两个不同根。

## G666b　在两个底值的特化

对第 $i$ 个底值记 $N_i'=B_t-M_i$。有
$$
 \deg_u\mathcal L(\gamma_i,u,w)=N_i',\qquad
 \deg_w\mathcal L(\gamma_i,u,w)=N-R_i^*
                       =q N_i'+\alpha_i ,                   \tag{666a}
$$
其中 $\alpha_i=M_i/m_i$ 若 $\epsilon_i=1$，否则为零。事实上在固定一般 $H$ 上齐次化 $U$ 的方程，$t=\gamma_i$ 时 $U=\infty$ 的根重数是 $t-\gamma_i$ 在该端的零阶 $M_i$。同理固定一般 $U$，用上一节计算的 $R_i^*$。这可在完备曲线的正规化上按交数计，也可在两个坐标轴的倒数图中计算。此处所用方程在函数域中本原，故没有参数化的额外覆盖倍数。

更具体地，$\mathcal L(\gamma_i,u,w)$ 含一个只依赖 $w$ 的因子，次数为 $\alpha_i$，余因子关于 $u,w$ 的次数为 $N_i',qN_i'$。为证此点，在固定一般 $H$ 上，全部有限 $U$ 根来自 $t=\gamma_i$ 的仿射曲线。按 (662a)，每条分量到 $(U,H)$ 像的次数若为 $d$，像的方程两次数就是 $K_C/d,qK_C/d$。因对 $H$ 的投影有限，该方程可取关于 $u$ 首一。各根按纤维重数和覆盖倍数取积，得总次数 $N_i',qN_i'$ 的因子。即使两个像相同也照计。由首一性剩余商只依赖 $w$，再由 (666a) 得所述次数。
