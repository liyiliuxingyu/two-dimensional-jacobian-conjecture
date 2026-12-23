# 只留下一项分母的素数检验

## G1822a　如何选行

对 G1821 的 $g,Q,\nu$，若一个素数 $P$ 满足
$$
 \begin{gathered}
      P>h,\qquad P\nmid D,\qquad
      P\nu=vg+n<D,\qquad 1\le n\le k,\qquad Q\nmid v ,
 \end{gathered}                                                 \tag{1822}
$$
则 $1\le v<h$。在 (1821) 取第 $n$ 行。$gu$ 均不被 $P$ 整除；$D+n-gu$ 随 $u$ 变动时模 $P$ 各异，因为 $P>h$ 且 $P\nmid g$。唯一被 $P$ 整除者恰是 $u_0=h-v$ 的一项，分母为 $P\nu$。因 $\nu\mid D$，这个分母中 $P$ 只出现一次。

## G1822b　为何能在整个分圆整数环中相除

在 $\mathcal O=\mathbb Z[\mu_D]$ 中，将 (1821) 乘 $P\nu$ 后模 $P\mathcal O$，其他分母都可逆，得到
$$
                  (a^{gu_0}-b^{gu_0})S_{P\nu}(C_0)=0
                                    \pmod{P\mathcal O}.
$$
第一个因子可逆。确实 $z=(a/b)^{gu_0}$ 有阶 $r>1$，因为 $Q\mid e,\ Q\nmid v$，且 $r\mid h$。由 $\sum_{i=0}^{r-1}z^i=0$，$r=\sum_{i=0}^{r-1}(1-z^i)$ 是 $1-z$ 的倍数，而 $r$ 模 $P$ 可逆。这不要求商环是域。

因 $P\nmid D$，用 $\xi\mapsto\xi^P$ 对应的自同构之逆，得到
$$
                         S_\nu(C_0)\in P\mathcal O .          \tag{1822a}
$$
