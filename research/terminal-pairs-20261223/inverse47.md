# 两个倒数之和的重数

## G1896a　分出阶较小的剩余类

设 $1\le Z<q$，记 $r(v)$ 为满足
$$
         \bar x+\bar y\equiv v\pmod q,\qquad
            1\le x,y\le Z,\quad(xy,q)=1
$$
的有序对数目。下面证明
$$
         J(Z)=\sum_{v\bmod q}r(v)^2
                   \le q^{o(1)}Z^2(1+Z^{3/2}/\sqrt q).      \tag{1896}
$$
令 $D=\lfloor\sqrt{q Z}\rfloor<q$。先取 $v$ 在加法群中的阶 $d\le D$。由 $x+y\equiv vxy\pmod q$，有 $q/d\mid x+y$。对每个 $d\mid q,\ d\le D$，这样的对最多 $2Z^2d/q$，因为 $x+y$ 正且至多 $2Z$。每个 $v$ 又有 $r(v)\le Z$，由固定 $x$ 时至多一个 $y$ 可知。因此这部分平方和至多 $2\tau(q)Z^3D/q$。

## G1896b　其余各类用一次有理逼近

现在 $d>D$。按抽屉原理有整数 $1\le s\le D,\ 0<|t|\le q/D$ 满足 $t\equiv sv\pmod q$，只需将 $0,v,\ldots,Dv$ 的最小非负代表分进 $D$ 个等长区间。因 $d>D$，所取差不为零。

故 $txy-s(x+y)=kq$，其中 $|k|\ll Z^{3/2}/\sqrt q$。于是
$$
                     (tx-s)(ty-s)=s^2+t kq .
$$
若有解，右端非零。否则例如 $tx=s$ 给 $sx\equiv0\pmod q$，因 $x$ 可逆而 $0<s<q$，矛盾。右端绝对值至多为 $q$ 的固定次幂。每个 $k$ 按有符号因子计至多 $q^{o(1)}$ 个解。这给出 $r(v)$ 的上界，乘以 $\sum_v r(v)\le Z^2$，与上一部分合并便是 (1896)。
