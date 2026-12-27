# 在高位上一次消去整个子群

## G2109a　改变了非 $P$ 倍频时

先设存在 $P\nmid j$ 而 $\Delta_j\ne0$。令 $A=p^a$ 为这些下标与 $h$ 的最大公因子的最小值。因 $\Delta_1=0$，$1\le a\le e$。由傅里叶反演，
$$
         d(x,y)-d(x,0)\ \text{只依赖 }x\bmod (h/A)
                                      \text{ 和 }y .
$$
这是因为相减消掉所有 $P$ 的倍频，其余频率都是 $A$ 的倍数。所以对 $\gcd(k,D)=A$，
$$
       \Delta_k/A=\sum_{x=0}^{h/A-1}\sum_{y=0}^{P-1}
                              d(x,y)\alpha^{kx}\beta^{ky}.    \tag{2109}
$$
把所有 $x$ 按模 $h/A$ 分组即可，因 $P\nmid k$，每组内与 $y$ 无关的差对幂和无贡献。这一步也允许 $A=h$。

在 (2100) 用 (2108a) 对 $f=e$ 选出的素数 $T$，得 $T\mid S_T^+\Delta_{1-T}/A$。若 $S_1^+\ne0$，乘积非零。对第二因子用 (2109)，与 G2101a 同样的归一化范数上界为
$$
     \frac{D}{2\sqrt A}
           \sqrt{\frac D{\varphi(D)}\frac{D/A}{\varphi(D/A)}}<D/2 .
$$
故 $S_1^\pm=0$。

## G2109b　只改变了 $P$ 的倍频时

此时 $d=d(x)$。将 (2100) 合并，取
$$
     k=1+P(h-b),\qquad Z_b=(\Delta_{Pb}/P)S_k^+,
                                           \quad 1\le b<h .
$$
这些代数整数满足 G2009a 的关系。因 $\Delta_{Pb}/P$ 是 $h$ 项的和，$S_k^+$ 在每个 $\beta$ 层有至多 $h$ 项，按 $\Phi_P,\Phi_h$ 消去冗余幂后坐标绝对值至多 $2h^2$。故每个 $Z_b=0$。可以选 $\Delta_{Pb}\ne0$ 且 $p\nmid k$。如果有这样的非零频率且 $p\mid b$，直接取它。否则 $\Delta_P\ne0$，在 $p\nmid b$ 的类中避开 $Pb\equiv1\bmod p$ 即可。因 $k$ 与 $D$ 互素，仍有 $S_1^\pm=0$。
