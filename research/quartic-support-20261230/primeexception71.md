# 素数三的端点为何不同

## G4360a　精确控制阶乘

因 $\pi$ 为奇数且 $C=\epsilon+1/2$，
$$
 \operatorname{ord}_\pi (C)_j=
 \operatorname{ord}_\pi(2j+\epsilon)!-\operatorname{ord}_\pi j!.
$$
对正整数 $n$，阶乘赋值是 $\sum_{k\ge1}\lfloor n/\pi^k\rfloor<n/(\pi-1)$，由数倍数得到。因此 $\pi\ge5$ 时上式严格小于 $j$。$\pi=3,\epsilon=0$ 时仍严格小于 $j$。$\pi=3,\epsilon=1$ 时，若 $j\ge3$ 再减去至少一，若 $j=2$ 直接得一。只在 $j=1$ 得到等号。

故 G4359 的 $T$ 模 $\pi$ 一般为一，唯一例外是 $\pi=3,\epsilon=1$ 时
$$
                        T\equiv 1+2M(u'/3) Z\pmod3 .
$$

## G4360b　怎样传回特征零

将 $G$ 除以它的最高系数。模掉所得首一多项式，$1,Z,\ldots,Z^{M-1}$ 给出自由模的基。乘 $T$ 的矩阵若模 $\pi$ 可逆，其行列式在有理数中非零，故特征零下 $T$ 在该商环可逆，不能与 $G$ 有共同复根。这样即使 $T$ 取模后降次也有效。

所以若有共同根，$\gcd(q,p-i)$ 不含任何大于三的素因子。若含三，还须 $\epsilon=1$，$3\nmid M$ 且 $\operatorname{ord}_3 u'=1$。
