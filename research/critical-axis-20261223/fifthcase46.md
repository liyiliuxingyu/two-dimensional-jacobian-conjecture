# 再排除一类次数五

## G1795a　一次与三次分开

令 $\eta=1,\ r_0=0,\ q=5$。则 $2A-1=5$，故 $A=3$，且 $p=2C=2c-8$。由 (1702)，$\ell$ 只能是一或三。三次时 $i\ge4$ 且 $i\le4$。一次时对 (1704a) 取 $j=S$，得
$$
       (2S-1)(a+2)\le B\{5(S-1)+p\}=B(6S-10)<3B(2S-1).
$$
所以 $i=2$。两种情形都在 G1794 的取等情形内，必须 $5\nmid p-1$。亦即
$$
   \boxed{\qquad r_0=0,\quad\eta=1,\quad q=5
                    \ \Longrightarrow\ c\not\equiv2\pmod5 .\qquad} \tag{1795}
$$
这里 $5\mid2c-9$ 等价于 $c\equiv2\pmod5$，直接用 $c=7$ 验得 $p=6$ 是第一个被排除的例子。

## G1795b　在哪些地方还要新信息

当 $\ell=1$ 而 $q$ 任意时，(1704a) 和 $j=S$ 给
$$
        a+2\le B\frac{(q+1)S-2q}{2S-1}
                      < B\frac{q+1}{2}.
$$
故 $i\le\lfloor q/2\rfloor$。在 (1794a) 的前提下，$q=6,7$ 的一次情形只能有 $i=3$。此时还剩一个一次因子，不能直接用 (1794) 的两个首项。

[符号计算](variation46.py) 另验 G1791 的线性化、一个半整数次 Laurent 截断及 $c\le3000$ 时的整次判据，见[输出](variation.log)。Lean 文件的 Variation 节验证矩阵、线性化和消去后的关键不等式。
