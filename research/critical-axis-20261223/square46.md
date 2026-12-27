# 两个首式有同一个多项式平方根部分

## G1801a　共同的一半以上

令 $z=Y^d$。由 (1798) 在第零层的格点公式，若 $Y^{kq-md}$ 出现在 $P_+-P_-$ 中，则原先取自 $w^{2m\tau}$，所以 $m\tau\ge n$。设 $b_0=kq-\deg\Delta P$，得到
$$
        d\left\lceil n/\tau\right\rceil\le b_0\le 2kd,\qquad
        \deg(F_+-F_-)\le 2k-\left\lceil n/\tau\right\rceil
                        \le k-1 .
$$
由 G1800 差式非零。因此存在唯一的 $k$ 次首一多项式 $D(z)$，使得
$$
        F_\pm(z)=D(z)^2+E_\pm(z),\quad
               \deg E_\pm\le k-1,\quad E_+\ne E_- .           \tag{1801}
$$
取 $\sqrt{F_+}$ 在无穷处首项为 $z^k$ 的多项式部分即可。$E_\pm$ 都不为零，否则首式有重根。

## G1801b　另一个目标也有相同的差距

用 $P=P_\pm,\ Q=Q_\pm$，在无穷处首一开根。由 (1799)，
$$
 \left(QP^{-p/q}\right)'=-\frac Kq P^{-1-p/q},\qquad
        Q=P^{p/q}+\frac{K}{q(kS-1)}Y^{1-kq}
                                    +O(Y^{1-kq-d}).
$$
首项积分不含对数，$kS>1$。因 $b_0\le kq<kp$，比较最高差，有
$$
          \Delta Q\sim (p/q)Y^{k(p-q)}\Delta P .
$$
由此 $kp-\deg\Delta Q=b_0$，且 $\Delta Q$ 的首系数不是额外参数。这些结论仅涉及终点一元多项式，不足以反推 Laurent 对的存在。
