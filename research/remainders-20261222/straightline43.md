# 一次项和原直线的次数一起用

## G1536a　任意末高度

继续 (1535)，现在只要求 (1535a) 已成立。写 $T=t-\gamma Z-b$，由 G1535a 的反演取 $b=\eta$。于是 $T=Z^{-1/3}w+O(Z^{-1})$ 在终点有自由首系数。对 $P,Q$ 分别写 $n=3,2$，有
$$
        Z^jT^i:\qquad i+j\le Bn,\qquad 3j-i\le n .
$$
前一项取 $(-1,4)$ 权，最高齐次式为 $(T+\gamma Z)^{Ln}T^{kn}$ 乘非零常数。后一项在终点逐项比较，取等项的 $w$ 次数互异。故 $j\le Ln$，等号只在 $(i,j)=(kn,Ln)$，该项系数非零。

作 [G1514](../traces-20261222/eleven42.md) 的变换
$$
 \begin{gathered}
 T=1/s,\quad Z=a/s+c+d s+e s^2+w s^3,\\
 a=-1/\gamma,\quad c=-b/\gamma,\qquad
 d=-\kappa/(\gamma a),\quad e=\kappa c/(\gamma a^2).
 \end{gathered}
$$
在 $s=0$，$Y=Z^3(1/s+\gamma Z+b+\kappa/Z)$ 正则，极限为 $w$ 的非退化一次式，$X$ 趋零。因此两式没有负次幂。由第二个界有
$$
     P=D s^3+d_2 s^2+d_1s+d_0,\qquad Q=H s^2+Fs+E ,
$$
系数都是 $w$ 的多项式。$D,H$ 次数分别为 $3L,2L$ 且均在零消失，因为贡献给 $s^n$ 要求 $3j-i=n$ 并将所有 $Z$ 因子换成 $ws^3$。又 $\deg E=2B_0$，其中 $B_0$ 表示原直线的归一化次数，满足 $1\le B_0\le L-2$，由 [G1374](../heights-20261222/lastvertex41.md) 得出。

## G1536b　避免将 $B_0$ 误取为一

在这张图
$$
 [P,Q]_{s,w}=\lambda(a+c s+d s^2+e s^3+w s^4),
             \qquad 3DH'-2D'H=\lambda w,\qquad\lambda\ne0 .
$$
因此 $D,H$ 在零均为单根。固定 $Z$ 令 $s\to\infty$，$w=-e/s+O(s^{-2})$，由 $Q$ 原为 $Z,T$ 的多项式得 $F(0)=eH'(0)$。另一方面在 $X\to0$，
$$
 \begin{gathered}
       T=1/(aX)-b-\kappa X+YX^3,\quad s=aX+O(X^2),\\
       w=a(\kappa X-YX^3)T^3-dT^2-eT=w_0(Y)+X w_1(Y)+O(X^2).
 \end{gathered}
$$
$w_0$ 非退化一次，$w_1$ 至多一次，因 $T$ 的含 $Y$ 项比首项晚四阶，且 $w$ 正则。由末顶点 $(1,L)$ 和宽度为零处最高项唯一，$[X]Q$ 的次数至多 $2L-2$。因为取权 $(-1,1)$ 时唯一最高项是 $X^2Y^{2L}$ 的非零倍数，$X^1Y^j$ 必有 $j-1<2L-2$。于是
$$
          [X]Q=aF(w_0)+E'(w_0)w_1,\qquad \deg F\le2L-2 ,
$$
这里第二项次数至多 $2B_0$。应用 [G1516](../traces-20261222/toptrace42.md) 的 $r=2$ 得 $F=0$。在 $s=0$ 行列式给 $P_s(0,w)E'(w)=\lambda a\ne0$，与 $\deg E\ge2$ 矛盾。故 (1535) 在 $L=3,4$ 均不可能，也排除了任意 $L$ 下具有 (1535a) 的情形。
