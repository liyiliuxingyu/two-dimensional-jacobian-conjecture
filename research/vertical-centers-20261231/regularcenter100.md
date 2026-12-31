# 整张平面到曲面的正则性分类

## G6609a　必须取普通单根

在 G6608，若 $Z$ 也是多项式，则 $\beta$ 在零无极，因为 $B_m$ 是正次数多项式。记 $b_*=\beta(0)$。若再有 $u$ 为多项式，必有
$$
                 C_m(1-b_*^2)=0 .
$$
于是 $b_*\ne0,\pm1$，且 $B_m(b_*)=\varepsilon=\pm1$，$B'_m(b_*)\ne0$。因 $C_m$ 在该根的导数非零，
$$
       \operatorname{ord}_{X=0} C_m(1-b^2)
           =\operatorname{ord}_{X=0}(b-b_*)
           =\min\{\operatorname{ord}_0(\beta-b_*),h\}.
$$
最后一步在剩余域 $\mathbb C(y)$ 中进行，因 $C\ne0$ 不会抵消。

## G6609b　乘方次数由一条不等式确定

要使右边至少 $ma$，必有 $h=ma-a+1\ge ma$，故 $a=1$。反向当 $a=1$ 且 $\beta=b_*+X^m g(X)$，$g\in\mathbb C[X]$，$u$ 确为多项式。所以全部正则情形恰为
$$
         a=1,\qquad C_m(1-b_*^2)=0,\qquad
                 \beta\equiv b_*\pmod {X^m}.
$$
以 $X'=cX,\ y'=c^{-m}(g(X)+Cy)$ 作可逆多项式换元后，正是 [G6583](../double-origin-20261231/reversehigher99.md) 的映射。原中心线一次扫过 $z=0,Z=\varepsilon$，唯一漏点由 [G6584](../double-origin-20261231/highfibre99.md) 给出。这里已经分类全部满足 G6608 形式的正则映射，尚不能把任意平面到 $S_m$ 的无分歧映射写成该形式。
