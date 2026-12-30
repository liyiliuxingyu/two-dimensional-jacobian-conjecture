# 让两条整数向量组成可逆矩阵

## G4665a　分解和逆变换

由 G4664，$\gcd(K,M)=1$。取 $0\le r<K$ 使 $Mr+1=Ks$，则 $s\ge1$。设
$$
               z=b^s y^r,\qquad w=b^M y^K .
$$
指数行列式 $sK-rM=1$，故
$$
                    b=z^K w^{-r},\qquad y=z^{-M}w^s .
$$
这只是在函数域上选坐标。全部 $j\ge0$ 的解为 $j=r+K l,\ i=s+M l$，$l\ge0$。于是 $f=1+z A(w)$，其中 $A$ 为多项式，$q=r+K\deg A$。特别 $w^r A(w)^K$ 的次数为 $q$，即使 $A$ 恒定也不退化。

## G4665b　对合必须给出一次函数

由 G4658 与 $w^r A(w)^K=(f-1)^K/b$，
$$
             (w')^r A(w')^K=(-1)^K\epsilon^{-1}w^r A(w)^K .
$$
于是 $w'$ 代数于 $\mathbb C(w)$。它在纯超越域 $\mathbb C(w)(z)$ 中，故属于 $\mathbb C(w)$。右边只有无穷远一处极点，阶为 $q$，左侧给出 $w'$ 也只有这一处极点，且为单极。因此 $w'=\chi w+\xi$，$\chi^2=1$。
