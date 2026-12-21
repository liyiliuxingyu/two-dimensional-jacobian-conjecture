# 不取等时仍可把每条极轴拆成整数

## G636a　适用范围与两个标量

沿用 G632 的 $I_\gamma=\varnothing$，本章另要求混合型，或奇重型且 $k_*=1$。仍用 G611 的 $E',\nu,l_c$。不要求 $B=b+1$。下标 $i$ 现在标记无穷纤维的真轴 $D_i$。置
$$
 \begin{gathered}
 K_i=\mu_i g,\quad n_i=n(D_i),\quad V_i=n_i-K_i e,
 \quad n_{ic}=\nu t_{ic},\quad N_i=\sum_c t_{ic},
 \quad k_i'=aK_i-mN_i,\\
 \sum_i R_i\mu_i=h,\qquad \sum_i\lambda_i\mu_i=s,\qquad
       p_i=\mu_i/s,\qquad \beta=s\Delta/h.
 \end{gathered}
$$
$k_i'$ 是有符号整数，区别于特殊线的重数。$0<p_i\le1$。由 G603a
$$
    Q(V_i,V)=(\mu_i/h)P,\qquad
    Q(V_i,V_i)-Q(V_i-(\mu_i/h)V,V_i-(\mu_i/h)V)
                     =p_i^2\beta/m .                         \tag{636}
$$
这里 $V=n-Be$，$\sum_i R_i V_i=V$ 由 (596a) 在无穷纤维逐项给出。G604 的平方和给 $mP\ge\Delta^2/a$，再用 (632) 得 $0<\beta\le a$。

## G636b　不丢掉同组根的最小间距

令 $D_0=B-N-1$，$\epsilon_i$ 仍为 G612 的修正，定义
$$
       \tau_i=\frac{\mu_i}{h}
              +\frac{k_i'-p_i\beta}{m}
             =\frac{\mu_i(N+1)}{h}-N_i .
$$
取 $0<\eta_i\le1$ 为 $\tau_i$ 模整数的代表。则
$$
 Q(V_i,V_i)+\epsilon_i+\tau_i+(\mu_i-1)\eta_i
                         \le 1+p_i^2\beta/m .                 \tag{636a}
$$

事实上 G612 的有限部分没有使用 $B=b+1$。在无穷处按 G613a 比较，比例改为 $\mu_i/h$，分组大小改为 $h$。若 $h>1$ 则 (604b) 和 G601b 仍迫使 $\alpha=0$。同组不同根差的最高 $w$ 幂严格小于 $-D_0/B$，且为 $1/K_i$ 的整数倍。后一点由 $w$ 在仿射直线 $D_i$ 上为 $K_i$ 次多项式、$Y$ 是有理函数而得。故严格下降的幅度至少为 $\eta_i/K_i$，因为 $-D_0K_i/B\equiv\tau_i\bmod\mathbb Z$。同组有序对合计 $K_i(\mu_i-1)$ 个。若 $h=1$ 则 $\mu_i=1$，无需估计。由此 (613) 的右边改成
$$
       (\mu_i/h)^2 Q(n,n)+ K_i D_0/B-(\mu_i-1)\eta_i .
$$
与 (612) 比较并用 (636) 即得 (636a)。

## G636c　拆分后用普通整数平方和

记
$$
       b_{ic}=K_i-2N_i-t_{ic}/l_c .
$$
把 $l_c b_{ic}$ 尽量平均拆成 $l_c$ 个整数，所有组拼成 $a$ 维向量 $u_i$。记 $\bar u_i$ 为每组都用均值 $b_{ic}$ 的向量。直接展开 (602) 有
$$
 \begin{aligned}
 \sum_j u_{ij}&=k_i',\qquad
    Q(V_i,V_j)=\bar u_i\cdot\bar u_j-2 k_i' k_j'/m,\\
 Q(V_i,V_i)+\epsilon_i&=\|u_i\|^2-2(k_i')^2/m,\qquad
                  \sum_i\lambda_i\bar u_i=\mathbf1 .         \tag{636b}
 \end{aligned}
$$
平方和修正沿用 G613b 的余数证明。最后一式是 (550)，在两型中 $\sum_i\lambda_i t_{ic}=l_c r$。故
$$
 m\|u_i\|^2-2(k_i')^2+k_i'
 \le m+(p_i+p_i^2)\beta-m\mu_i/h-m(\mu_i-1)\eta_i < 2m .
                                                               \tag{636c}
$$
最后用了 $\beta\le a$ 和 $2a=m-1$。没有把取整后的向量代入最后一个向量和，该处必须保留均值。
