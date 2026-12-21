# 不依赖目标次数的极阶系数上界

## G782a　从普通分量所在的最后一步逆推

取任一包含普通分量后代的结点 $v$，它必为非终点。简记 $D=D_v$，并令 $\beta=\log_2 3$。则
$$
             \boxed{\qquad J/n<D^\beta .\qquad}               \tag{782}
$$
任选通向该普通分量的路径。若路径下一步就停止，取对应的 $k,d_i$。由 (776) 及 $n-\ell k=(n/D)(D-D\eta k)\ge n/D$，
$$
   \frac Jn=\frac{I_i(\ell-1)}{d_i(n-\ell k)}
             \le\frac{k(\ell-1)}{n-\ell k}
             =\frac{n-k}{n-\ell k}-1
                 <D-1 .
$$
实际上此处还有 $J/n\le n-2$，取等要求 $k=d_i=1$ 且 $\ell=n-1$。

若下一图 $w$ 仍有普通分量后代，令 $D'=D_w$，$k$ 为其次数。由 (781) 有 $D'\mid k,\ D'\mid D$。因而
$$
          \ell k-n=(n/D)(D\eta k-D)\ge nD'/D .
$$
(748a) 给出
$$
 \begin{aligned}
    \frac Jn&=\frac{J'}{k d_i}
                         \left(1+\frac{n-k}{\ell k-n}\right)\\
             &<\frac{J'}k(1+D/D')
                       \le\frac{J'}k(D/D')^\beta .
 \end{aligned}
$$
最后一步对 $r=D/D'\ge2$ 用 $1+r\le3r/2\le r^\beta$。逆向归纳即得 (782)。此处不能直接把单步界 $n-2$ 代到较早的结点。换成 $J'/k$ 后括号的分子有 $k$，不能省掉。

## G782b　任意高重根

因此在 G660、G716 下，对所有高重根同时有
$$
                a_b-B < B(B/h_\chi)^\beta .
$$
该上界对高重根的数目没有假设。即使不计算实数幂，也可对路径各步将 $1+D/D'$ 连乘，再乘最后一步的 $D-1$ 给出纯整数界。特别 $B/h_\chi$ 为素数时，$a_b-B\le B(B-2)$。
