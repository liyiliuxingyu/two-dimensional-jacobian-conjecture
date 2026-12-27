# 用曲面交数消去近支的共同项

## G2494a　只留下三个计数

令 $P_0=V+\sigma rv$。由 G2054、G2059、G2061 和 G2064a，曲面一侧有
$$
 \begin{aligned}
   W_s:=\mathcal R+2\delta_s
     =&\ \frac{R_0 P_0^2-Nr(P_0-u)^2-(mr+1)V^2}{r}\\
      &-P_0+u+(m-1)V-(\sigma-1)(u+(\beta+1)v),\\
   \beta=&\ N(p+q-1)+1=(Nn+1)R_0 .
 \end{aligned}                                               \tag{2494}
$$
这里 $\beta$ 是 G2057 的接触指数。等式用到 $p+q-1=r(Nn+1)+n$。各式对分量并也成立，有限交数已包括并内不同分量之间的贡献。

## G2494b　展开与相减

利用 $N=\sigma k$，(2494) 的第一行化为
$$
    \sigma^2r v^2+2\sigma v V-mV^2
             +2Nu(V+\sigma rv)-Nu^2 .
$$
先与 (2493) 相减，整理 $V$ 的全部项得到
$$
                    V(2\sigma\ell+m-2-mV).
$$
其余项按 $\sigma=1,N$ 分别代入。$\sigma=1$ 时 $u$ 的修正恰好消去。$\sigma=N$ 时，与 $\sigma(\sigma r-1)\ell(\ell-1)$ 相比，还须扣
$$
      (N-1)\big(R_0(Nn v+u(u-1))+2\ell\big).
$$
两次相减都还要加回 $e_\infty$，因为该数在平面判别式中带负号。
