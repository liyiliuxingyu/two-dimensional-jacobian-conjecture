# 用有限和提取测试系数

## G4863a　圆周积分

取 $\tau=1/16$，取 G4854 所说的任意一列网格测试值 $\psi_{q,k}$，支撑在 $(0,\tau)$ 的一个固定紧区间。置
$$
        B_{q,\psi}(u)=\frac1q\sum_k \psi_{q,k}e^{uk/q}.
$$
由 G4861 和 Cauchy 公式，
$$
 \frac1{\mu_q^2}\sum_k [F]_k\psi_{q,k}
   =\frac1{2\pi}\int_{-\pi q}^{\pi q}
              G_q(K+iy) B_{q,\psi}(K+iy)\,dy .
$$
这是在圆周 $x=e^{-(K+iy)/q}$ 上取相应 Fourier 系数，因 $k\le M$，真实系数与代表元一致。代表只需在闭圆盘连续，先取较小半径再趋向边界也给同一式。

## G4863b　整个积分区间的界

令 $a_k=\psi_{q,k}e^{K k/q}$。对任意固定 $j$，有 $\sup_k|\Delta^j a_k|\le C_j q^{-j}$，且非零差分项数为 $O_j(q)$。用有限支撑反复移位，
$$
    |e^{-iy/q}-1|^j |B_{q,\psi}(K+iy)|\le C'_j q^{-j}.
$$
当 $|y|\le\pi q$，左边的第一因子底数至少为 $2|y|/(\pi q)$。连同 $j=0$ 得
$$
              |B_{q,\psi}(K+iy)|\le C''_j(1+|y|)^{-j}.
$$
因此测试在固定 $y$ 处的黎曼和极限可以与扩大的积分区间同时处理。
