# 经过奇重原点的单轴判别式

## G646a　星号线上的附加量

在情形 I 中反设奇重型且 $k=2u+1>1$。由 G645，(549) 中经过 $P_*$ 的轴 $D_i$ 也在无穷端。以下只对这一条轴作判别式估计。记 $n_i=n(D_i), K=K_i=\mu_i g$，用 G645a 取 $N_i=N',\delta_i=\delta(n_i)$，允许它们不是整数。$\epsilon_i$ 沿用 G612，仅计非星号的 $P_c$。有
$$
 \rho_\infty(\mathcal D_i)\ge
      Q(n_i,n_i)+K-1-N_i+\epsilon_i+(1-1/k).                 \tag{646}
$$

事实上 (612a) 不变。改用 $w^{1/2}Y$ 后，星号根之间的基准差阶为 $1/(2k)$。删去有序对的对角后，G612b 的基准总和变为
$$
      Q(n_i,n_i)+K/2-n_{i*}/(2k)-\sum_c n_{ic}/k_c .
$$
非星号各点的计算仍如 G612c–d，将 $K/2$ 分给各点以后，它们合计给 $-\sum_c n_{ic}/2+\epsilon_i$。

在星号线上离开原点，零阶 $d=kj$。按 G597c，$Y$ 有非零首项，阶为 $-u/k$。取参数 $w=\tau^d$，保持首项的旋转有 $j$ 个，因为 $(u,k)=1$。同一首项内的不同根差阶比基准多至少 $1/d$，全部有序对共多至少 $j-1$。故这一点的净贡献至少为
$$
       d/2-d/(2k)+(j-1)-(d-1)=-ud/k .
$$
原点 $P_*$ 的 $d=1$，贡献为 $1/2-1/(2k)$，比 $-u/k$ 多 $1-1/k$。这就证明了 (646)。

## G646b　不作整数同余的上界

记 $p=\mu_i/s,\ \beta=s\Delta/h$。由 (549)、(632)、(645) 有
$$
     0<p\le1/\lambda_i\le1/(k+1),\qquad
                    0<\beta\le\ell/k .                       \tag{646a}
$$
后一界用 $mP\ge k\Delta^2/\ell$。按 G613a 以组长 $h$ 比较，不使用 G636b 的 $\eta_i$，因为这里 $N_i$ 可以有分母。于是
$$
 \rho_\infty(\mathcal D_i)
      \le(\mu_i/h)^2 Q(n,n)+K(B-N-1)/B .
$$
与 (646) 比较，代入
$$
   \frac{\mu_i}{h}(N+1)-N_i
        =\frac{\mu_i}h+\frac{\delta_i-p\beta}{m},\qquad
   m(\mu_i/h)^2 P=p^2\beta ,
$$
得
$$
 m\{Q(V_i,V_i)+\epsilon_i+1-1/k\}+\delta_i
       \le m+(p+p^2)\beta-m\mu_i/h .                          \tag{646b}
$$
