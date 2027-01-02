# 两个约简次数相差不到一倍时

## G6013a　斜率只能依赖第二个近似根

设 $q<m<2q$。在 G6010b 的 $i\ge3$ 各步，$m d_i\le md/2<qd$，故 $P_i$ 根本不含 $X$。$P_2$ 中只允许 $X$ 的零次和一次。由 G6012，
$$
    S=S(t),\qquad
    B=R(t)+x C(S(t)),\qquad
    \deg R=d,\quad m f\deg C<(m-q)d
$$
最后一式在 $C\ne0$ 时用。通过令 $x=0$ 还得到 $\mathbb C[R,S]=\mathbb C[t]$。若 $r=d/f$，则 $\deg C<(m-q)r/m$。特别 $r=2$ 时只能有常斜率。$f=1$ 时这与 [G5717](../outer-parity-20261231/highercompanion88.md) 对两个固定族的结构相同。

## G6013b　二倍数的归一形式

若 $d=2$，必有 $f=1,\ m$ 为奇数。以 $Y$ 减去仿射 $X$ 项再缩放，写 $y=t^2,\ z=X$。经非零常数伸缩 $z,t,y$，再平移 $z$，可取得
$$
      t=K(y,z)=z^m-F(y,z),\qquad
      F=y^q+\sum_{\substack{i+jq/m<q\\0\le j\le m-2}} c_{ij}y^i z^j .
$$
事实上重标 $t$ 同时重标 $y$ 的平方尺度，以 $2q-1$ 次根调节 $y^q$ 的系数，再缩放 $z$。$z^{m-1}$ 项的系数只能是常数，因此可平移消去。后面把 $y,z$ 也当作独立变量。
