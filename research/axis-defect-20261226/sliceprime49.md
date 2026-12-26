# 本原频率不为零时先看哪一列

## G2100a　取两个不同子集

由 [G1903](../terminal-pairs-20261223/shortprefix47.md) 和 [G1922](../terminal-pairs-20261223/cubic47.md) 取得 $\mu_D$ 的两个不同的 $m$ 元子集。写点为 $\alpha^{x+pi}\beta^y$，其中 $\alpha,\beta$ 的阶为 $h,P$，$0\le x,i<p,\ 0\le y<P$。记 $\zeta=\alpha^p$，两指标为 $b^\pm(x,i,y)$，其差为 $d$。用 $S_j^\pm$ 记相应幂和，$\Delta_j$ 记两和之差，$W(j,k)$ 记两组乘积 $S_j S_k$ 之差。频率按 $D$ 周期延拓。有
$$
       \Delta_1=0,\qquad
           \sum_{j=1}^{D-1}\frac{W(j,1-j)}j=0 .                \tag{2100}
$$
后面还会用二阶变分。单个 $S_j^\pm$ 或 $\Delta_j$ 的零值只看 $\gcd(j,D)$。

## G2100b　改用高位上的差

由 $\Delta_1=0$，对每个 $x$，$d(x,i,y)-d(x,i,0)$ 与 $i$ 无关。先对 $\beta$ 用分圆最小多项式，再按 $1,\alpha,\ldots,\alpha^{p-1}$ 在 $\mathbb Q(\zeta)$ 上的基分开 $x$，最后用 $\Phi_p$ 即得。因此对 $\gcd(k,D)=p$，
$$
          \frac{\Delta_k}p
              =\sum_{x,y}d(x,0,y)\alpha^{kx}\beta^{ky}.       \tag{2100a}
$$
这里 $\alpha^k$ 是本原 $p$ 次根。确实各高位与高位零的差不依赖 $y$，而 $\beta^k\ne1$。在重复素数时不能将 $p^2$ 次根直接分拆为两个独立的 $p$ 次根。

若 $\Delta_p\ne0$，由 (2099a) 取 $T$。在 (2100) 乘 $T$ 取模，只有 $j=T$，故
$$
             T\mid S_T^+\Delta_{1-T}/p\quad
                       \text{于 }\mathbb Z[\alpha,\beta].
$$
因 $T>D/2$ 且 $p,P<T$，所取 $T$ 与 $D$ 互素。
