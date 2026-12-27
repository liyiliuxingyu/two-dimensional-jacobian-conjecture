# 传递但无序点对不传递

## G2425a　额外的不可约表示

令 $S_2$ 为自然标号的无序点对集，$M=\binom n2$。$P$ 在其上的点稳定子有三个轨道，按与给定点对的交集大小区分。在对称群中显然成立，限制到交错群时可用两对外的换位调节奇偶性。映射
$$
               (v_i)_i\longmapsto(v_i+v_j)_{\{i,j\}}
$$
等变且单射。由 G2424 得 $\mathbb C^{S_2}=\mathbf1\oplus V\oplus W$，其中 $W$ 不可约且与前两者不等价。

若 $J$ 在标号上传递，在点对上有 $c>1$ 个轨道，则 $\mathbb C^X$ 中没有 $V$，但有 $c-1$ 份 $W$。以下只需估计一份的贡献。

## G2425b　直接数轮换

一个 $E$ 轮换在点对上有三类作用。两端都不动的点对不贡献指数，恰一端被移动的贡献 $(n-E)(E-1)$，两端都被移动的按循环距离分成 $\lfloor E/2\rfloor$ 个轮换。故总指数为
$$
              (E-1)(n-E/2)-\lfloor E/2\rfloor .
$$
边界的 $n$ 轮换同理有指数 $M-\lfloor n/2\rfloor$。将这些指数相加，减去 $2(M-1)$ 和 $D(V)$，得
$$
 \begin{aligned}
 D(W)={}&1-M-\lfloor n/2\rfloor+n\\
       &+t\big((E-1)(n-1-E/2)-\lfloor E/2\rfloor\big).
 \end{aligned}                                                \tag{2425}
$$
