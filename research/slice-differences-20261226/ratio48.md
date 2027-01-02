# 不同素数给出哪些共轭

## G2012a　第二组辅助素数条件

设 (2011) 中的素数集 $\mathcal T$ 非空。在 $\mathbb F_P^\times$ 中记
$$
          r(T)=\frac{pT}{1-pT}.
$$
要求
$$
                \langle r(T)/r(T'):\ T,T'\in\mathcal T\rangle
                               =\mathbb F_P^\times .           \tag{2012}
$$
如果 (2011a) 的两边在某个 $T$ 同时为零，则对每一组指标，$S_p,S_q$ 至少一个为零，且同一组的对应全部共轭为零。

否则四个 $S_p^\pm,S_q^\pm$ 无一为零。记 $\mathcal A^\pm(\beta,\gamma)$ 为 $b^\pm(0,y,z)$ 的变换，$\mathcal B^\pm(\alpha,\gamma)$ 为 $b^\pm(x,0,z)$ 的变换，均不带外面的 $p,q$ 倍数。因 $pT\equiv1\bmod q,\ 1-pT\equiv1\bmod p$，由 (2011a) 知
$$
    \frac{\mathcal A^+(\beta,\gamma^{pT})}{\mathcal A^-(\beta,\gamma^{pT})}
     =\frac{\mathcal B^-(\alpha,\gamma^{1-pT})}
             {\mathcal B^+(\alpha,\gamma^{1-pT})}.
$$
两边只能属于 $\mathbb Q(\gamma)$，由三个方向的张量积基即知。故在两边的第二个变量取 $\gamma$ 时，各比例也在此域内，分别记作 $u,w$。

## G2012b　比例必为有理数

记 $\sigma_a(\gamma)=\gamma^a$。上式给出 $\sigma_{r(T)}u=w$。由 (2012)，$u$ 为全群所固定，所以 $u=w=\lambda\in\mathbb Q^\times$。得到
$$
                S_p^+=\lambda S_p^-,\qquad
                S_q^-=\lambda S_q^+ .                        \tag{2012a}
$$
通过 (2010) 对切片变换按两素数的整数基展开，每个坐标是零一值的二次差，绝对值至多二。取一个非零坐标可知 $\lambda$ 的最简分子、分母的绝对值至多二。

无论四个幂和中是否有零值，均已得到 $W(j,k)=0$ 对所有 $\gcd(j,D)=p,\ \gcd(k,D)=q$ 成立。没有要求 $j+k\equiv1$，因为此时靠的是有理比例或零值。
