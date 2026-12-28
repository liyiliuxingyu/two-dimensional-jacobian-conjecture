# 不足短边的多项式只在指定极阶出现

## G3084a　第一次出现的权

继续取 $b=3$。若 $1\le k\le p$ 且 $\mathcal R_k\ne\mathcal R_{k-1}$，则存在 $1\le e\le m$ 使
$$
 k=k_e=\left\lceil\frac{pe}{m}\right\rceil,\quad
 a=a_e=mk_e-pe,\qquad H=H_e=Wk_e-re .                         \tag{3084}
$$
这里 $a$ 是某一终式在最高 $s^k$ 的某个单项式的 $w$ 次数，$H$ 是对应的 $T$ 系数高度。事实上取实现该差的多项式，按 G3083b，在每个终式达到 $k$ 的项都有 $pH-ra=k$ 及 $0\le a<m$。用 $Wp-mr=1$ 可得
$$
                       e=mH-Wa,\qquad mk=pe+a,\quad Wk=re+H .
$$
由 $mk\ge m>a$ 和 $k\le p$ 得 $0<e\le m$。这证毕 (3084)。

反向仅就整数而言，此处列出的每一项均满足 $1\le H_e\le W$。由 $mH_e=e+Wa_e$ 知它是正整数。用 $e\le m,\ a_e\le m-1$ 得上界。也可写
$$
                  k_e=1+\lfloor re/W\rfloor ,
                  \qquad H_e\equiv-re\pmod W .
$$
这一公式在 $e=m$ 时仍成立。$e$ 是本节的整数下标，与轴的横截指数无关。

## G3084b　维数界

记 $t=\sum_c t_c$ 只对高重根求和。把 $G$ 送到每个终式上各个 $s^k w^{a_e}$ 的系数，得到单射
$$
       \mathcal R_k/\mathcal R_{k-1}
                \longrightarrow\mathbb C^{t\,\#\{e:k_e=k\}} .
$$
同一个 $k$ 的不同 $e$ 对应不同的 $a_e$，核由前面的全体最高项检测得到。因此 $\dim\mathcal R_j\le1+t\lfloor mj/p\rfloor$ 对 $0\le j\le p$ 成立。列出的整数不保证被多项式实现。
