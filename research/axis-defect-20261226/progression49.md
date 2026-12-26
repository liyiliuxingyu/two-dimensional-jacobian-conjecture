# 等差数列中允许删去任意一类

## G2113a　整数引理

设 $p\ge7$ 为素数，$A=p^d,\ H=p^n,\ d,n\ge1$。给定 $1\le c<A,\ p\nmid c$ 和任意一个模 $p$ 的类 $j_0$。则
$$
        \exists\ 0\le j<H,\quad j\not\equiv j_0\bmod p,\quad
               c+Aj\ \text{有素因子大于 }H .                \tag{2113}
$$
区别于 [G1905](../terminal-pairs-20261223/choose47.md)，这次首项允许改变，且删除的类未必含零。

令 $L=H-H/p$，$M$ 为保留的 $L$ 个数之积，$M_0$ 为 $1\le j<H,\ p\nmid j$ 的下标之积。若结论不成立，对任意素数 $\ell\mid M$，有 $\ell\le H,\ \ell\ne p$。每个 $q=\ell^i<AH$ 的贡献次数满足
$$
 \begin{aligned}
 \#\{j\text{ 保留}:q\mid c+Aj\}
   &\le\lceil H/q\rceil-\lfloor H/(pq)\rfloor,\\
 \#\{0\le j<H:p\nmid j,\ q\mid j\}
   &=\lceil H/q\rceil-\lceil H/(pq)\rceil .
 \end{aligned}
$$
因为完整下标区间是连续 $H$ 个整数，删去的类是长 $H/p$ 的等差数列，公差与 $q$ 互素。故逐次贡献至多相差一，得到
$$
                   M/M_0\le(AH)^{\pi(H)-1}.                 \tag{2113a}
$$

## G2113b　最小的保留乘积

下标每 $p$ 个分一组。最小的乘积在每组删去最后一个下标时取得。第一组的比值严格大于 $A^{p-1}/(A(p-1))$，由首项 $c\ge1$ 及其余各项大于 $Aj$ 即得。在第 $k$ 组，$1\le k<H/p$，对比同组的 $M_0$ 因子后，比值严格大于
$$
          A^{p-1}\frac{pk}{pk+p-1}>A^{p-1}\frac{k}{k+1}.
$$
连乘得 $M/M_0>A^L/(AH)$。所以只须证明 $(n+d)\pi(H)\le dL$，或直接对遗漏的有限情况给出素因子。
