# 现在恰有两种首系数

## G3993a　一个根

若 $a=0$，由 G3972 和 (3992)
$$
          L(t)=c_6(t-\beta)^{n(m+\ell+1)/\ell},\qquad
                          d=1+(m+1)/\ell .
$$
$\gcd(m+1,\ell)=1$，见 [G3964](../volume-form-20261230/polefactor66.md)，所以 $\ell\mid n$。若 $\deg R>1$，G3973 迫使 $\ell=1$。反向不一定，不能因指数恰为整数就断定 $\deg R>1$。

## G3993b　两个根

若 $a\ne0$，则 $k=\ell-1-u$，$1\le k<\ell$。由 (3992)
$$
         L(t)=c_6(t-\beta)^{n(m+\ell+1)/\ell}
                           (t-\gamma)^{nk/\ell},\qquad d=v+2 .
$$
因 $k$ 与 $\ell$ 互素，$\ell\mid n$，且 $a_\gamma/n=k/\ell$，即 G3981 的 $e=0$。所以 $\ell\mid h$。这里 $h$ 是 G3979 的原目标开根公因数。$L$ 的第二个根消耗一个低重底值，G3973 的单极轴结论适用。

两种情况下 $H_0$ 的全部根均为 $L$ 的根，反向关系在第二种情况还须核对 $d_\gamma$ 是否为零。保留 $d_\gamma=0$ 的可能。
