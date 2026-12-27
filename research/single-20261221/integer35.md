# 开根阶一时的唯一整数

## G862a　两次分离都已定阶

仍取 G861 的分拆，先设 $h_\chi=1$。于是
$$
 \begin{gathered}
    B=k+1,\quad\ell=k,\quad\rho=k+1,\quad s=-k,\\
    J=(k+1)(k-1),\quad a_0=k(k+1),\quad J'=k^2-k-1 .
 \end{gathered}                                                \tag{862}
$$
其中 $J'$ 用 (748a)。由 G749 有 $J'>k$，故 $k\ge3$。按 [G758、G785](../rotation-20261221/unique33.md)，平移后 $P(x)$ 只有零点 $x=0$，重数 $a_0$。无穷处有唯一真轴，$R=1,K=k+1,e=k-1$，向像双有理。

在 $x=0$ 只有一条重一普通线，因为重根直接到终点。在其他有限底值由 G243a 和 G663，普通线占满全部次数，没有多余真轴。所以删去真轴所得开面是平面，取 $x,y$ 使 $dU\wedge dV=dx\wedge dy$。此处的平面允许是中间开面，见 G758b。

## G862b　终点分母

写 $d$ 为终点旋转阶，$\rho'=L/d,\ \gcd(L,d)=1$。由 (749)
$$
               (kS-1)L=d(k^2-k-1),\qquad L\ge1 .             \tag{862a}
$$
因为 $h=(kS-1)/d>k$ 且 $hL=k^2-k-1$，
$$
            1\le L\le k-2,\qquad d\equiv L\pmod k .
$$
故 $d=L+kr$，$r$ 是非负整数，且
$$
                     S L=(k-1)d-r .                          \tag{862b}
$$
$r=0$ 必有 $d=L=1$，此时 $S=k-1$。它只可能在 $k\ge6$ 出现。后面不将 $r>0$ 的非平凡旋转条件用于这个端点。
