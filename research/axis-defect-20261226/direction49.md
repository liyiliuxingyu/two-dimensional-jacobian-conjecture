# 还原到两种独立的方向

## G2110a　第一行在任意指数的作用

由 $S_1^\pm=0$ 按 $\Phi_P,\Phi_h$ 作差，固定 $x_0\bmod h/p$ 时，
$$
               b^\pm(x_0+i h/p,y),\qquad 0\le i<p,
$$
是只依赖 $i$ 或只依赖 $y$ 的零一矩阵。因而对 $p\nmid b$ 有
$$
      S_{Pb}^\pm=P B_b^\pm,\qquad
           B_b^\pm=\sum_{x=0}^{h-1} f_x^\pm\alpha^{Pbx},
                                      \quad f_x^\pm\in\{0,1\}.
$$
取只依赖 $i$ 的层之原值，其余层置零。与 G2102b 一样，(2100) 的两下标中若有贡献，必有一个是 $Pb$，另一个是 $k=1+P(h-b)$ 且 $p\mid k$。取 $Z_b=W(Pb,k)/P$，坐标界 $4h^2$ 仍成立，故对每个 $b$ 有
$$
                              W(Pb,k)=0 .                      \tag{2110}
$$

## G2110b　先排除一个集合有额外周期的情况

若 $P\mid m$，则 $s\ge P>h$，故 $\Delta_P=0$ 且所有 $P\nmid j$ 均有 $\Delta_j=0$。若 $P\nmid m$，则 $S_h^\pm$ 均非零。在 (2110) 取 $Pb\equiv1\bmod h$，可知 $S_P^+$ 与 $S_P^-$ 同时为零或同时非零。因此两种情形都不允许只一组为零。

若同时为零，则所有 $p\nmid j$ 的幂和都为零，因为这些下标与 $D$ 的最大公因子只可能是 $1,P$。两组可按 G2108b 取 $b=p$ 下降，已排除。故 $S_P^\pm\ne0$。

对 $P\nmid m$，用 $Pb\equiv1\bmod h$ 的同一式如 G2103a 取得有理比例 $c$。再对 $1\le i<e$ 取 $Pb\equiv1+p^i\bmod h$，即有 $S_j^-=cS_j^+$ 对所有 $P\nmid j$ 成立。仍由沿 $y$ 的零一差及 $P\nmid2m$ 得 $c=1$，同时 $\Delta_P=0$。
