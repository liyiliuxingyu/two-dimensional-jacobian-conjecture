# 两条系数行对同一面积常数的要求

## G6863a　检验一阶行不必先知其次数

采用 G6862，另设 $Q(w,0)=0$ 且
$$
                 dP\wedge dQ=c w^{B-3}dw\wedge dz,\qquad c\ne0 ,
$$
其中 $B\ge3$。沿中心得 $P_w(w,0)Q_z(w,0)=c w^{B-3}$。多项式分解迫使
$$
           P(w,0)=c_0+\alpha w^k,\qquad
              Q_z(w,0)=\beta w^{B-2-k},\qquad
                  1\le k\le B-2,\quad k\alpha\beta=c .
$$
这里 $\beta$ 是常数，非原坐标的旋转中心。即使 $Q_z(w,0)$ 非零常数，若 $\operatorname{wt}Q+\lambda<n$，G6859 使一阶行只能来自 $c_{00}$，而该项为常数，导数为零。因此仍需 $\operatorname{wt}Q+\lambda\ge n$。

## G6863b　两权都由中心行取得时

若另知 $\operatorname{wt}P=k$ 且 $\operatorname{wt}Q=B-2-k-\lambda$，则
$$
                      n\le k,\qquad n\le B-2-k,\qquad
                               d\ge n+2 .
$$
当 $d=n+2$ 时 $k=n$。此时 G6859 还迫使 $Q_z(w,0)$ 是 $F(w,0)$ 的非零倍数，故 $F(w,0)$ 是 $w^n$ 的非零倍数。这个额外限制需要幂和的精度，不可在精度不足的方向上直接使用。
