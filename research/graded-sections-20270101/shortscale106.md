# 短点直线上的横截因子

## G7122a　只需一个有限的指数方程

若 $j$ 是短点，令 $v_j=q-a_j(p)$，其中 $a_j$ 如 G7094。按 G7092 代入 $\sigma=\eta^R,\ Y=\eta Z$，记
$$
       t=\frac{p-\beta(P)}{\alpha(P)},\quad Z_0^R=t,\qquad
       s=dR+h,\quad 0\le h<R .
$$
一般 $p$ 下 $Z=Z_0+O(\eta)$。在代入任何根以前，先展开 $Q-a_j(P)$。其每一项 $\sigma^\ell Y^m$ 满足 $\ell\ge-1$，$m\ge0$，且 $s\mid R\ell+m$。因为固定中心下 $\ell\equiv-A_*m\bmod s$，而 $RA_*\equiv1\bmod s$。

只有 $(\ell,m)=(-1,R),(0,0)$ 可能给零权，它们已由 G7094 消去。$(-1,m)$ 中 $m<R$ 的项原本不存在。故最早可能的正权为 $s$。

## G7122b　为什么恰在第一层出现

因为 $Q$ 是曲线坐标，$v_j$ 在短点恰有一阶零。$x-c_j=\eta^{rsR}$ 与局部次数 $rR$ 表明改用 $\eta$ 后零阶恰为 $s$。因此存在非零多项式 $D_j(t)$，使
$$
         v_j=\eta^s Z_0^h D_j(t)+O(\eta^{s+1}),\qquad
                       \deg D_j\le d+1 .
$$
实际上 $R\ell+m=s$ 给 $m=h+(d-\ell)R$，其中 $-1\le\ell\le d$。若点在选定中心轨道以外，$A_Q=0$ 且 $a_j$ 是常数，故 $\deg D_j\le d$。在选定轨道内，$A_Q/A_P$ 是 $Y^s-\beta_i$ 的倒数乘常数，减去常数项后其 $Y^s$ 系数非零，故此时 $\deg D_j=d+1$。
