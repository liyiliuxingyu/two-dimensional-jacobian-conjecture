# 两个旋转高度共用一个分子

## G5539a　一个次数固定的微分式

取 $\zeta^m=1,\ \zeta\ne1$。因 $m$ 为奇数，$\zeta\ne\zeta^{-1}$。置
$$
 \begin{gathered}
  Z_\pm=\zeta^{\pm1}w+\zeta^{\mp1}w^{-1},\quad
  L=w+w^{-1},\quad M=w-w^{-1},\quad a=\zeta+\zeta^{-1},\\
  P=R(w^m+w^{-m}),\quad B_\pm=B(Z_\pm),\quad
                   \partial=w\,d/dw .
 \end{gathered}
$$
$P-Z_\pm=(Z_\pm-c)B_\pm^2$。计算 $M\partial Z_\pm-LZ_\pm=-2a$，所以同一个分子
$$
                 J=M\partial P-LP+2a
                   =M\partial(P-Z_\pm)-L(P-Z_\pm)
$$
对两边都适用。

## G5539b　同时约去两个因子

分别对平方求导可知 $B_+\mid J,\ B_-\mid J$。若二者在 $\mathbb C^\times$ 共有一个零点，则 $P-Z_+$ 与 $P-Z_-$ 在此均至少二阶零，其差却为 $(\zeta^{-1}-\zeta)M$，零点只有一阶。故两者在 Laurent 环互素，得到 $B_+B_-\mid J$。这一理由也排除了在 $w=\pm1$ 的公共因子。

分子在无穷、零点的极阶至多 $N+1$，分母均为 $N-1$。商在 $w\mapsto1/w$ 下不变，故
$$
                     J/(B_+B_-)=P_a(L),\qquad \deg P_a\le2 .
$$
最后一步只需合并 $w^k+w^{-k}$，$0\le k\le2$。
