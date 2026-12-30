# 对导子计次得到抵消上限

## G3939a　只在商面环上求导

取 $\partial=W\partial_V$，固定 $W$。它送 $V$ 到 $W$，$T$ 到 $P'(V)$，故保持 $\mathbb C[Y]$。由 $\Omega=K\,dt\wedge dy$ 得
$$
                \{F,W\}=K\,\partial F .
$$
在 $\mathbb C(t)[y]$ 内，括号的次数至多 $\delta(F)+w-1$，因为每项有一个 $y$ 导数。若 $\partial F\ne0$，即得
$$
                   \delta(\partial F)\le\delta(F)+w-I .
$$
即使 $w<I$ 也适用。

## G3939b　逐次消掉首项的重根

对 G3938 的 $F_*$，记 $r=\operatorname{ord}_{z=c}F_*$。$\partial^r F$ 在放大变量中的预期首项为
$$
     Y_0^{D(F)+r(w-v)}F_*^{(r)}(z).
$$
因 $F_*^{(r)}(c)\ne0$，这次代回一般纤维后确实达到预期次数。特别所有中间导数非零。因此
$$
              \boxed{\quad
                \delta(F)\ge D(F)-r(v-I).\quad}              \tag{3939}
$$
若 $r=0$ 得等号。此不等式对商面的全部正则函数成立，并不限于某个给定的消元关系。它可能低估实际次数，因为在到达第 $r$ 项以前，较低权的项已经可能在代回后占优。
