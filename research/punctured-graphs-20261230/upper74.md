# 正指数的极限

## G4594a　使用下一位时的额外一阶

记 $V_j=P_j/\sigma_j$，在 $j<i$ 也严格递增，因为 $\sigma_{j+1}<\pi\sigma_j$。由 G4592，
$$
 \begin{aligned}
 r&\le -\sum_{j<k}P_jh_j+
          \sum_{j<k}V_j(b_j-\mu_j)+V_k b_k\\
  &<-\sum_{j<k}P_jh_j+V_k\sum_{j=k}^{i-1}\mu_j .
 \end{aligned}
$$
第一行使用了 $b_j-1=b_j-\mu_j-h_j\sigma_j$。此处若只用所有项共有的上界，会失去前面的负数。

## G4594b　一个几何和

令 $L=i-k$。由 $\sigma_{k+m}=P_m\sigma_k-D_m$，有
$$
 \begin{aligned}
 &(P_L-\sum_{m<L}h_{k+m}P_m)\sigma_k
                          -\sum_{j=k}^{i-1}\mu_j\\
 &\qquad=\sigma_i+D_L-L-\sum_{m<L}h_{k+m}D_m\\
 &\qquad=\sigma_i+\sum_{m<L}(\pi-1-h_{k+m})D_m\ge0 .
 \end{aligned}
$$
最后一步用 $D_L=\sum_{m<L}P_m$ 和 $P_m=1+(\pi-1)D_m$。乘 $V_k$ 代回上段，即得 $r<P_i-S$。同样覆盖 $k=0$，故权小于 $a$ 的普通幂 $Z^r$ 只要系数在 $\mathcal O$ 且 $r\ge0$，也满足这个界。
