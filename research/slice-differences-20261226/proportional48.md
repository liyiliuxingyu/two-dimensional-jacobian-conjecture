# 从逐项乘积回到两个指标函数

## G2016a　一个纯方向保证比例存在

不失一般性，先取 $\Delta_q\ne0$。若改变的是 $\Delta_p$，以下互换 $p,q$，前面取得 (2015) 的辅助素数区间不必改变。因 $\Delta_q\ne0$，必有 $q>s$，于是 $q\nmid m$。因此 $S_{pP}^\pm$ 均非零，否则按 $y$ 的各层计数相等，会有 $q\mid m$。

由中国剩余定理取 $1\le v<h$ 满足 $p\mid v,\ Pv\equiv1\bmod q$。此时 $\gcd(Pv,D)=pP,\ \gcd(1-Pv,D)=q$。由 (2015) 和 $\Delta_q\ne0$，两个 $q$ 类幂和都非零。且
$$
          \frac{S_{Pv}^+}{S_{Pv}^-}
             =\frac{S_{1-Pv}^-}{S_{1-Pv}^+}
                 \in \mathbb Q(\beta)\cap\mathbb Q(\alpha,\gamma)
                  =\mathbb Q .
$$
记比例为 $c\ne0$，则 $c\ne1$。由共轭有 $S_{pP}^+=cS_{pP}^-$ 及 $S_q^-=cS_q^+$。

## G2016b　沿一个坐标的全部频率

由 G2012b 的乘积等式，得 $S_p^+=cS_p^-$。再取 $Pv\equiv1\bmod q$ 且 $Pv\equiv2\bmod p$，可取 $1\le v<h$，此时 (2015) 给出 $S_P^+=cS_P^-$。连同两组本原幂和均为零，这涵盖了所有 $q\nmid j$ 的频率。故 $b^+-c b^-$ 与 $y$ 无关。

必有某处 $b^+$ 随 $y$ 改变，否则 $q\mid m$。对两点作差，由零一取值可知 $c=1$ 或 $-1$。前者已排除，后者使 $b^++b^-$ 与 $y$ 无关，得 $q\mid2m$，仍矛盾。结合 G2009b，证明 (2008)。
