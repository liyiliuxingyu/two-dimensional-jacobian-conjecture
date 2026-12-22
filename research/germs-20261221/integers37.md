# 每个结点上的整数

## G1013a　一个递推量

定义
$$
      C=h_0\big(n(e+\rho)-a\big)=h_0 a(\ell-1)>0 .
$$
由 G1012，$C$ 是整数。又
$$
   \frac{\ell C}{n}=h_0(e+\rho)(\ell-1)\in\mathbb Z .
$$
所以 $\operatorname{den}(\theta)\mid C$。由于 $\theta$ 非整数，$\gcd(n,C)>1$。首结点 $C=Ne$。对 G1012b 的下一结点，
$$
         C'=h_0D_i\big(k(e+\rho)-a\big)
                 = D_i C\frac{k\ell-n}{n(\ell-1)} .            \tag{1013}
$$
这里消掉了未知的下一分离阶。利用 $a'\ge1$，还可先枚举 $k<\ell'\le C'+1$，再用 $a'=C'/(h_0D_i(\ell'-1))$ 检验正阶和 (1012)。此处枚举的有限性以固定 $N,e$ 为前提。

## G1013b　首结点的分子

写 $\rho=b/d$ 为首结点的分离阶，分子分母是互素正整数。由 (1007)、(1005a) 有
$$
           b\mid e,\qquad N/d\le e/b,\qquad
               \ell=1+d(e/b),\qquad N\nmid\ell .
$$
在只分离一次的情形，非零首根的轨道大小全为 $d$，零根至多一次，故 $d\mid N$ 或 $d\mid N-1$。若 $e$ 为素数，而 $B(0,v)$ 没有一次项，则首结点必有 $b=1$。事实上 $b=e$ 迫使 $d\ge N$，而至少有一个非零轨道，故 $d=N$，$\ell=N+1$ 与 (1007) 矛盾。后一个推论对多层也适用。
