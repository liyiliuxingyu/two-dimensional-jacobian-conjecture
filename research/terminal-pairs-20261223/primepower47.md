# 总次数为素数幂的分离命题

## G1904a　命题及必要条件

设 $D=P^a$，$P\ge7$ 为素数，$a\ge1$。若
$$
                             \gcd(m,D)\le s ,                 \tag{1904}
$$
则 G1903 的参数集有限。若 $s\ge m$，第一多项式已经相同，以下仍反设 G1903 的两个子集存在。

由有限傅里叶反演，$E_+$ 是若干 $\mu_\nu$ 陪集的并，故 $\nu\mid m$。依 (1904)，$\nu\le s<g$。置
$$
               h=D/g,\qquad Q=g/\nu,\qquad N=D/\nu=Qh .
$$
$h,Q$ 都是 $P$ 的正幂，特别 $Q\ge P$。若这些正幂不存在，例如 $a=1$，已经矛盾。

## G1904b　一个变分等式

由于指标差只在 $g$ 的倍频有贡献，它以 $h$ 为周期。设
$$
 \begin{gathered}
    \rho=\xi^\nu,\quad \zeta=\xi^g=\rho^Q,\qquad
    D_u=\sum_{i=0}^{h-1}d_i\zeta^{iu},\\
    B_v=\sum_{j=0}^{N-1}b_j\rho^{jv},
            \quad b_j=\mathbf1_{E_+}(\xi^j).
 \end{gathered}
$$
于是 $\Delta_{gu}=gD_u$，$S_{\nu v}=\nu B_v$。$D_1,B_1$ 均非零。在 (1813) 取 $n=\nu$，因为 $g\nmid \nu$，两个因子的下标不能同时被 $g$ 整除。依次令 $j=gu$ 和 $j=D+\nu-gu$，作差后消去公因子得到
$$
   \sum_{u=1}^{h-1}D_u B_{1+Q(h-u)}
              \left(\frac1{Qu}+\frac1{1+Q(h-u)}\right)=0 .  \tag{1904a}
$$
此处无需将 $E_+$ 中的交换部分单独删去，另一频率处两组幂和本来就相同。
