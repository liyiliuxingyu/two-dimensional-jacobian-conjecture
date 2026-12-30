# 下降坐标中的真实等式

## G4809a　归一化和两个实分支

按 [G4698](../odd-obstructions-20261230/toplinear76.md) 置 $P=-p/4,\ Z=wB^2/4$，$z_0=B_q^2/4,\ h=P_N/z_0,\ b=3/h$。由 $Lh^2=6h+3$ 得
$$
          3/h^2=L-2b,\qquad b^2+6b=3L,\qquad |b|=O(\sqrt q).
$$
两个分支的全部估计均可用同一常数。令
$$
 x=X/w,\quad \mu=qY/X^D,\quad s=1-x,\quad
             Z_*(x)=(s-\mu x^D/q)^2 .
$$
则 $Z=z_0 w^N Z_*$。再写
$$
        P=h z_0 w^N(G(x)+\tau x^N),\qquad
        \deg G<N,\quad G(0)=1,\quad \tau=(h z_0 X^N)^{-1}.
$$

## G4809b　线性项的位置

记 $[A]_k=[x^k]A$。用 [G4698](../odd-obstructions-20261230/toplinear76.md) 的第一式，整体除以 $-h^2 z_0^2 w^{2N}$。对 $0\le k\le M$，令
$$
    Q_k(G)=(L-k)[G^2]_k-2b[Z_*G]_k-(L-2b)[Z_*^2]_k .
$$
$k<N$ 时 $Q_k(G)=0$。若 $k=N+l$，则
$$
                Q_k(G)+\tau\big((L-2l)[G]_l-b[Z_*]_l\big)=0 .
$$
这里 $2(L-k)+1=L-2l$，而 $-2b+b=-b$。$3cw$ 只在 $k=2N-1$ 出现。
