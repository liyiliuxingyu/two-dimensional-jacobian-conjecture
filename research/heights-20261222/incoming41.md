# 用边的入端差代替次数上限

## G1361a　每个高重根

回到 G1334 的任意反例，不用最小性。若 $c$ 是 $[Y^{pB}]P$ 的根，重数为 $pA_c$，称 $A_c>B$ 的根为高重根。由 [G246](../rulings-20261219/norm18.md) 及 [G248](../rulings-20261219/orders18.md)，有这样的根，且每个都产生外端。按 [G251](../rulings-20261219/edges18.md)，在一条产生外端的边上用该节的字母，写
$$
  (a,D)\longrightarrow(a',L),\quad
  \frac{K}{R}=\frac{D-L}{a-a'},\quad
     W=RD-Ka=RL-Ka'\ge R .
$$
本节至 G1365 的 $D,K,L$ 只是边的参数。特别 $K$ 不表示雅可比常数。$1\le K<R$ 互素，$\delta=R-K$，$\ell=D\delta/W$ 是大于一且小于 $D$ 的整数，$K\mid\ell-1$。

## G1361b　有限性

置 $b=a-D$ 为这条边的入端差。沿每次换边，差严格减少 $\delta(D-L)/K>0$。由 (251b)
$$
      0<b\le A_c-B,\quad b=\frac{\ell-1}{K}W,\qquad
       R\le W\le b,\qquad
        \ell=1+K b/W,\qquad D=\frac{W+K b}{R-K}.              \tag{1361}
$$
故给定 $b$ 只需遍历它的正因子 $W\ge2$，及 $K<R\le W$。特别 $D\le b^2$。这个界控制的是实际含外端的那条边，若它之前另有边，不能直接把它的 $D$ 当成整个 $B$。
