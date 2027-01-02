# 标记位移的两组矩条件

## G3151a　对新开根式使用二阶同余

沿用 G3150，写 $\lambda_i=\delta_i^{-1}$。$c_i\ne0$ 的证明同 G3136a，沿 $g=\delta_i$ 若两个目标在 $s=\infty$ 都有界，它们作为 $s$ 的多项式必恒定，违反行列式式子。令 $u_i(v)$ 是 $N+v C+v^2 D$ 从 $\lambda_i$ 出发的根，写成
$$
            u_i(v)=\lambda_i+A_i v+B_i v^2+O(v^3).
$$
由 G3150a 在 $\lambda_i$ 邻域内的因子分解，其他因子都为单位，故
$$
       u_i^{R-1}(1-u_i/\lambda_i)=c_i v+O(v^3).
$$
于是
$$
      A_i=-C(\lambda_i)/N'(\lambda_i)\ne0,\qquad
      B_i=-(R-1)A_i^2/\lambda_i .                            \tag{3151}
$$
因此这里也有 (3136)。特别地，$C$ 与 $N$ 互素。

## G3151b　不含第二系数的等式

设 $r>3$。此时 $C,D$ 的次数都小于 $n$。对 $N+v C+v^2 D$ 用 Newton 恒等式，或者将多项式除以最高项后取对数，得到
$$
 \begin{aligned}
   &\sum_i \lambda_i^{j-1} A_i=0
                  &&(1\le j\le\lfloor n/3\rfloor),\\
   &\sum_i \lambda_i^{j-2} A_i^2=0
                  &&(1\le j\le\lfloor2n/3\rfloor,\ j\ne e).
 \end{aligned}                                               \tag{3151a}
$$
事实上 $[v]$ 和 $[v^2]$ 的对数项分别为 $C/N$ 和 $D/N-C^2/(2N^2)$，在 $u=\infty$ 的零阶至少为 $\lceil n/3\rceil$ 与 $\lceil2n/3\rceil$。而 $[u^{-j}]$ 等于负的 $j$ 次幂和除以 $j$。代入 (3151)，幂和的二阶项为 $j(j-e)\sum_i\lambda_i^{j-2}A_i^2/2$。因 $m>3$ 且 $3R=m+n$，实际有 $e>2n/3$。这里 $j=1$ 的负指数合法，所有 $\lambda_i$ 都非零。
