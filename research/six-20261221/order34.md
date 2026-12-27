# 每个底值都必须取等

## G810a　局部根重数的下界

固定 $b$，先设 $\nu=\nu_b<3q$。在 $z=\alpha_i(f)+f^3v$ 上，$P_D$ 至少有 $3q$ 阶。在 $z=\beta(f)+f^\delta v$ 上它至少有 $3q-q/p=kq\delta$ 阶。故
$$
 \begin{aligned}
  \operatorname{ord}_{\alpha_i(0)} F_b&\ge q-\lfloor\nu/3\rfloor,\\
  \operatorname{ord}_{\beta(0)} F_b&\ge kq-\lfloor\nu/\delta\rfloor .
 \end{aligned}                                                \tag{810}
$$
确实若某根重数是 $m$，在对应的移动中心展开，$m$ 次项除去 $f^\nu$ 后为单位。因此在代入后有一项的阶为 $\nu+m\tau$，$\tau=3$ 或 $\delta$，而且不同的 $v$ 次幂不会相消。第二个下界仍为正，因为 $q/p<1$。各初始根互异，左边相加至多 $d$。于是
$$
                w\le (B-k)\lfloor\nu/3\rfloor
                                +\lfloor\nu/\delta\rfloor .  \tag{810a}
$$

## G810b　余数决定严格性

写 $\nu=3a+j,\ 0\le j\le2$。由 (806)，$3/\delta=k+1/(p-q)$，且 $(k-3)(p-q)=3q-1$。因此 (810a) 的右边恰为
$$
             c\nu+\left\lfloor
                 \frac{\nu/(p-q)-(B-k)j}{3}\right\rfloor .
                                                               \tag{810b}
$$
分子至多 $k-3\le2$，所以 $w\le c\nu$。若 $\nu_b\ge3q$ 则更有 $w<c\nu_b$。与 (809a) 比较，得到每个底值和两端都取等，特别
$$
     \nu_b=\nu=w/c,\quad g_d=\text{常数}\cdot A^\nu,\qquad
                       (B-k)j\le\nu/(p-q)\le k-3 .            \tag{810c}
$$
每个 $F_b$ 次数恰为 $d$，且根重数在 (810) 逐条取等。这里用到 $A$ 的无重性和所有点共用 (806) 的同一 $k$。
