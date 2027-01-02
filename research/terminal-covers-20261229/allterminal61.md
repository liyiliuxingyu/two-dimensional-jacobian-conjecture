# 从任意正宽度末端重新出发

## G3473a　共用的输入

从 [G247](../rulings-20261219/rectangle18.md) 及 [G3002](../local-fibres-20261227/incoming56.md)–[G3004](../local-fibres-20261227/ending56.md) 取一张终式图。以下不固定第一边、分母或中间的真分裂数。源坐标写成
$$
 X=x-c=s^{-kg},\qquad Xy=P(s^{-g})+s^{(p+q)L}w .
$$
其中 $p>q>1$ 互素，$k,g,L$ 正整数，$\gcd(g,(p+q)L)=1$。截断 $P$ 只取严格高于自由项的幂，且 $\gcd(k,\operatorname{supp}P)=1$。换记号使终式重数为 $m\ge1$。令
$$
 U=s^{pL}(H(w)+O(s^{-1})),\qquad
 V=s^{qL}(K(w)+O(s^{-1})) .
$$
余项在有界 $w$ 上来自有限和。$\deg H=pm,\deg K=qm$。由 $dU\wedge dV=dx\wedge dy$，
$$
                 pHK'-qH'K=-kg/L\ne0 .                    \tag{3473}
$$
所以两式互素，所有根都是单根。重新平移 $w$ 时应把同阶常数单列，不能据此改变 $g$。

## G3473b　完整的三值数据

置 $R=H^q/K^p$，则 $R'=(kg/L)H^{q-1}/K^{p+1}$。在无穷处 $R$ 趋于非零常数 $\gamma_*$，导数的阶为 $(p+q)m$，故局部次数为 $\ell=(p+q)m-1$。全部纤维中只有三条含分歧点，按目标值列为
$$
  0:\ q^{pm},\qquad \infty:\ p^{qm},\qquad
  \gamma_*:\ \ell\,1^\nu,\quad \nu=(pq-p-q)m+1 .
$$
上标为点数。特别 $\ell+\nu=pqm$。这里是开根后、尚未扣除重复表示的有理函数。
