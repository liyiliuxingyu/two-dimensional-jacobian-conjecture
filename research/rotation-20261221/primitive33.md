# 代数原函数精确决定截断支撑

## G757a　分离面上的有理函数

用 G756 记号，在 $(f,X)$ 坐标有
$$
  d\log U=N\,dX/X-q\rho\,df/f,\qquad
  d\log U\wedge d(UV)=f^s(df/f)\wedge dz .
$$
比较 $f^s$ 的系数，
$$
                 -q\rho\,\partial_X T-Ns\,T/X
                              =\partial_X z_0 .
$$
令 $L=-q\rho T$，用 $X^N=P_0^*(z_0)$ 换元，
$$
                L'-\frac{\ell}{B}\frac{G'}G L=1 .
$$
这里撇号是对 $z_0$ 求导，且 $\ell=-Bs/\rho$。由 G735b，$L$ 是次数恰为 $\ell$ 的非零多项式，因为 $G$ 至少两个不同根，次数一无解。因此 $T$ 在 $X=\infty$ 的最高次数恰为 $\ell$，首项不为零。

## G757b　回到固定底参数的系数

在固定 $f$ 的展开中，$X^\ell$ 系数恰为
$$
                    f^{-\ell\rho/B} v_{\ell-N}
                              = f^s v_{\ell-N} .
$$
$\ell>1$，所以 $v_{\ell-N}$ 为常数。由 G756 的环内比较知它非零，得 (756)，再用 $h_\chi\mid N$。开根选择至多改变这个常数的非零倍数。对任一高重底值相同论证都适用，因此
$$
               h_\lambda\mid h_\chi\mid
                        \gcd(B,\{\ell(b):b\in\Gamma\}) .
$$
结合 $h_b\mid h_\lambda$，这里得到的是**所有**底值的开根阶都要整除每个这样的整数。
