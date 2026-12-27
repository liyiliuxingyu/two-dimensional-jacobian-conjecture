# 双次数方程

## G2793a　带任意 $p$ 的有限原函数

沿用 $x,\lambda$，将原函数改记为
$$
 \begin{aligned}
 I_j(x)&=\int_1^x u^{-p-1}(1-u^q)^j\,du
       =\sum_{i=0}^j\frac{(-1)^i}{qi-p}\binom ji(x^{qi-p}-1),\\
 C_j&=\sum_{i=0}^j\frac{(-1)^i}{qi-p}\binom ji .
 \end{aligned}
$$
仍有 $C_0=-1/p$，且
$$
   (q(j+1)-p)I_{j+1}=q(j+1)I_j+x^{-p}(1-x^q)^{j+1}.
$$
因为导数相同，在 $x=1$ 处均为零。取常数项，得 $(j+1-\tau)C_{j+1}=(j+1)C_j$，故全部非零。并有
$$
           I_j(\zeta x)=\zeta^{-p}I_j(x)+(\zeta^{-p}-1)C_j
                                  \qquad(\zeta^q=1).
$$

## G2793b　多项式化

对 $j\ge m$，有 $qj>p$。因此 $P_j=x^p I_j/(x-1)^{j+1}$ 是次数 $(q-1)j-1$ 的多项式，根都单纯且避开零及所有 $q$ 次单位根。这里使用 $I_j$ 在一的零阶 $j+1$、其导数和上式的 $\gcd(p,q)=1$。相邻两个 $P_j$ 互素，由递推得到。

由 G2781，去掉分歧项后的方程恰为
$$
  J(x,\lambda)=\sum_{i=0}^h\binom hi(-\lambda)^i
                          (x-1)^i P_{m+i}(x)=0 .              \tag{2793}
$$
它对 $x,\lambda$ 的次数分别为 $D,h$。对 $x$ 取最高次系数得到非零常数乘 $\lambda^h$。
