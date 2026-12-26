# 余下的切片差只由两个集合确定

## G1944a　两个矩形的非零部分

由 G1937、G1943，$c=U+V$ 的两项都非常数。因为两个自变量独立，且 $c$ 的整数跨度至多二，两项跨度都为一。于是存在非空真子集 $X\subset\mathbb Z/p,\ Y\subset\mathbb Z/q$，使
$$
     c(x,z)=A_x-B_z,\qquad A_x=\mathbf1_X(x),\quad B_z=\mathbf1_Y(z).
$$
置 $r=|X|,\ b=|Y|$，则 $C_0=qr-pb$ 与 $pq$ 互素。所有 $d(x,z)\ne0$ 的点均满足 $A_x=B_z$。即 $d$ 的支集包含在 $X\times Y$ 与 $X^c\times Y^c$ 的并内。

## G1944b　大素数的第二次幂

设 $1\le n\le s$，$p\nmid n$，$q\nmid n$。若存在整数 $1\le a<P$ 使
$$
                  n\equiv h a\pmod P,\qquad q\mid a,          \tag{1944}
$$
则 (1942) 不可能成立。事实上在 $j=n+P(h-u)$ 中恰有一个 $j_0=ha$，对应 $u_0$ 满足 $P u_0\equiv n\bmod h$，故为本原下标。这里 $n<h$，否则可先用 G1881 排除 $P>h$ 的情形，$P<h$ 时已有 G1941。

在 $1\le u<h$ 中，各 $u$ 至多含一次 $q$。各 $j$ 中只有 $j_0$ 可能被 $q^2$ 整除，因为 $h<q^2$ 且 $P$ 是单位。因 $q\nmid n$，同一个分母中的 $u,j$ 不能同时被 $q$ 整除。于是乘去 $u_0j_0$ 再模 $q$，得 $D_{u_0} C_0$ 被 $q$ 整除，与 G1943b 同样矛盾。
