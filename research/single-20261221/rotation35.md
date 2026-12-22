# 分母与水平开根阶同时保留

## G889a　回到一般的两根分拆

现在恢复 G861 的 $u=h_\chi,\ B=k+1=cu$，容许 $u>1$。由 (861) 及 G748、G749，有
$$
 \begin{gathered}
    \rho=c,\quad s=1-c,\quad J=c(\ell-1),\quad a_b=ck,\\
    J'=(c-1)k-c,\quad (Sk-1)L=d J',\qquad \gcd(L,d)=1 .
 \end{gathered}                                                \tag{889}
$$
$d$ 为重根终点的旋转阶，$\mu=L/d$ 是终点极阶尺度。因 $(Sk-1)/d>k$，有 $1\le L\le c-2$，特别 $c\ge3$。模 $k$ 比较，$c d\equiv L$，故 $d\equiv u L$。由于 $0<uL<k$，存在整数 $r\ge0$ 满足
$$
     d=uL+kr,\quad \tau=(cd-L)/k=L+cr,\quad
                    S L=(c-1)d-\tau .                       \tag{889a}
$$
$\gcd(d,L)=1$ 给 $\gcd(r,L)=1$。在首次缩放的纵坐标上，重根再次分开的阶是
$$
          \delta=\frac{c-\mu}{k}=\frac{\tau}d
                 =\frac1u+\frac r{ud} .
$$
$u=1$ 时这里的纵坐标是 G863 的 $X/w$ 加初等平移，故阶比 $X$ 的变化阶多一。

## G889b　两个端点

$r=0$ 当且仅当 $L=1,d=u$，此时 $S=k-u$。若 $u>1$，则对任意 $r$ 都有
$$
                  0<\mu\le 1/u,\qquad 1/u\le\delta<1 .
$$
尤其 $r=0$ 在 $u>1$ 时仍然有非平凡终点旋转，不可把终点原点自由平移。
