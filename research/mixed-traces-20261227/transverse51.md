# 零点一侧要先消去共同切向部分

## G2255a　不用 Laurent 展开作隐函数

在原点附近先作通常的形式变换。令 $\nu(\eta)=N,\ \nu(z)=h=Nr+1$，对级数取各项权的下确界。置
$$
   P=\eta F_1^{-1/p},\qquad Q=F_2 F_1^{-q/p}.
$$
选定非零常数根，$P$ 为 $\eta$ 乘单位，故 $(P,z)$ 是形式坐标，赋 $P$ 权 $N$ 不改变过滤。记
$$
  \mathcal H=z^N+\sum_{k=1}^N\phi_k \eta^{rk+1} z^{N-k},
                           \qquad \nu(\mathcal H)=Nh .
$$
第二式因各修正项权为 $Nh+N-k$。按 (317) 直接换元，则
$$
        \det\frac{\partial(P,Q)}{\partial(\eta,z)}
                    = c\, F_1^{-(p+q+1)/p}\mathcal H^n         \tag{2255}
$$
其中 $c$ 是一个非零常数。确实 $P=X^{-1/p},Q=YX^{-q/p}$，外积变换给 $-X^{-(p+q+1)/p}/p$，原图行列式换到底变量后另含 $\epsilon\eta^{-p-q-1}$，两幂相消。

## G2255b　独立的高阶余项

令 $\psi(P)=Q(P,0)$，在 $(\eta,z)$ 中写 $G=Q-\psi(P)$。固定 $P$ 时，$Q$ 对 $z$ 的导数是 (2255) 除以单位 $P_\eta$，故权至少 $Nnh$。从零积分即得
$$
                   \nu(G)\ge (Nn+1)h=:\beta .
$$
在 $\eta=0$ 的截面，$G(0,z)$ 恰从 $z^K$ 开始，首项非零，$K=Nn+1$。这是因为在这里 $\mathcal H=z^N$。此外 $F_1(\eta,z)-F_1(\eta,0)$ 的权恰为 G2217 的 $H_0$。这两条不同的权界将在同一个线性系统中使用。
