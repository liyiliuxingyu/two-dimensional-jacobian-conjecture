# 公共的前缀次数半群

## G6058a　从水平线截去最后一层

仍用 $Y=1$ 和 $\Phi$。按 [G1344](../heights-20261222/sequence41.md) 的公因数列 $d_i$ 及次数 $R_i$，有 $d_1=a,\ d_\ell=h,\ d_{\ell+1}=1$。记
$$
        e_i=d_i/d_{i+1},\qquad G_i=[\Phi^{1/d_i}]_{\ge0,V}.
$$
末层 $G_\ell=T$。当 $i<\ell$ 时，$\deg_V G_i=a/d_i<n$，由 G6054 与 [G1345](../heights-20261222/negative41.md)，得
$$
                 D_{G_i}(\rho)=R_i/h=:r_i\qquad(0\le\rho\le1).
$$
这里用到在 $Y=1$ 不发生横向降次。对 $U$ 则为 $n$。以下次数半群为
$$
                 S=\langle n,r_1,\ldots,r_{\ell-1}\rangle .
$$

## G6058b　每个次数独有的基元

由 [G1346](../heights-20261222/basis41.md)，$e_i r_i$ 属于前面各数与 $n$ 的非负整数组合。逐位降幂并用余数互异性，知 $s\in S$ 唯一表示成
$$
              s=n a_0+\sum_{i<\ell} a_i r_i,\qquad
                    a_0\ge0,\quad0\le a_i<e_i .
$$
置 $E_s=U^{a_0}\prod G_i^{a_i}$，按需要乘非零常数使 $E_s^\natural$ 中 $Z^s$ 的系数为一。$E_s$ 的 $V$ 次数小于 $n$。由各次幂首一和混合进位表示，所有 $E_s$ 构成 $V$ 次数小于 $n$ 的目标多项式空间的一组复基。
