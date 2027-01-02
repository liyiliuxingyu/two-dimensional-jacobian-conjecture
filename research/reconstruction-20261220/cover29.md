# 在覆盖上消去全部极点

## G574a　体积形式与第二处消极点

取 G573 的数据。由 (573b)，
$$
     X=f\eta,\qquad Q X^a=\eta^a,\qquad
           QX^{a-1}R(QX^a)=P(\eta)/f .
$$
所以 $J=(-\xi/f)^a$。在 $f,\eta$ 中
$$
   dw\wedge dQ=a f^a\,df\wedge d\eta,\qquad
   dU\wedge dV=a(-\xi)^a\,df\wedge d\eta .                     \tag{574}
$$
$df\wedge d\eta=d\xi\wedge d\eta$。已由 G573b 知 $V$ 是 $w,Q$ 的多项式，所以代入后的 $V$ 只可能在 $f=0$ 有极点，且属于 $\mathbb C[f,f^{-1},\eta]$。

直接写 $B(w)=B(0)+wB_1(w)$，代入得
$$
       U=1+f\eta+2(b+f^a+f^{a+1}\eta)B_1(w)+F(w) .
$$
于是 $U$ 是 $f,\eta$ 的多项式。其沿 $f=0$ 的展开满足
$$
       U=c+f(\eta+c_1)+O(f^2)
$$
且 $c,c_1$ 为常数。事实上 $c=1+2bB_1(0)+F(0)$，$a>1$ 时 $c_1=0$。$a=1$ 时用 $w=bf+O(f^2)$，一次系数的其余贡献都与 $\eta$ 无关。

若 $V=f^{-k}v(\eta)+O(f^{1-k})$，$k>0$、$v\ne0$，则由 (574) 的 $f^{-k}$ 项知
$$
                 (\eta+c_1)v'+kv=0 .
$$
左侧的最高次系数是 $v$ 的首系数乘以 $\deg v+k$，矛盾。因此 $V$ 同样是 $f,\eta$ 的多项式。这里不要求 $f=0$ 的像一般、光滑或没有自交点。

## G574b　循环不变性

令 $\epsilon^a=1$。同时代换 $\xi\mapsto\epsilon\xi,\ \eta\mapsto\epsilon^{-1}\eta$，$P(\eta)$ 与 $f$ 均乘 $\epsilon$。故 $w,Q,U,V$ 都不变。在倒置 $\xi$ 的环中有
$$
       \mathbb C[\xi,\xi^{-1},\eta]^{\mu_a}
                 =\mathbb C[\xi^a,\xi^{-a},\xi\eta]
                 =\mathbb C[x,x^{-1},y].
$$
第一个等号用单项式的指数差模 $a$，第二个用 $\xi\eta=x^2 y-1$。由 G574a，$U,V$ 因而只需再检查 $x=0$ 是否有极点。
