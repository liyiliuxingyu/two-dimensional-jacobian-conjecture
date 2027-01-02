# 三阶旋转只需一个中心值极点

## G7028a　先在单个底值上工作

本章取 $e=3,\ B=10$，只假定 [G6847](../rotating-centers-20270101/nextrotation102.md) 所述的对称归约得到一个不可逆候选。由 [G6782](../rotating-centers-20270101/poleprice102.md)，存在 $H(x)=U(x,\beta(x))$ 的有限极点 $c$。记极阶为 $k$，$\beta$ 在此的极阶为 $t$。按 [G6997](../conjugate-differences-20270101/firstfour104.md)，简单图线要求 $3\mid B$，此处不可能。分离面即 [G6998](../conjugate-differences-20270101/doublefour104.md) 的双重行。具体有
$$
     p\equiv0\bmod3,\quad q\equiv1\bmod3,\quad
            S=p+q,\quad p,q>1,\quad \gcd(p,q)=1.
$$
公共底在中心的重数 $J=4$，另有三个不同的非零二重根。令 $b=1$ 或二，则
$$
                   t=1+2b,\qquad W=5b,\qquad
                       I_J=4(t-1)-W=3b .
$$
没有用其他高重根的个数，也未在整条底线上建立多项式图。

## G7028b　正整数极阶立即减去一行

由 [G6841](../rotating-centers-20270101/capacity102.md)，有
$$
              1\le k\le\frac{3bp}{4S-1}<\frac{3b}{4} .
$$
若 $b=1$，上界小于一，矛盾。若 $b=2$，只能 $k=1$，且
$$
                       4q-1\le2p .
$$
记中心面积等式首次成立处的归一次数为 $j$，按 [G6783](../rotating-centers-20270101/highstrict102.md) 有 $1\le j\le4$，$j\equiv1\bmod3$。故 $j=1$ 或四。若 $j=4$，上界中第一处分式取等，要求 $4S-1=6p$，奇偶矛盾。
