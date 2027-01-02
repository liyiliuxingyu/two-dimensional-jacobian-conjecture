# 先用两个形式变量分开两种下降量

## G4717a　双下标递推

写
$$
       Z=z_0 w^N(1+\lambda w^{-r}+\mu w^{-D})^2,
                  \quad z_0\lambda\mu\ne0 .
$$
令 $B_{ij}=[X^iY^j] (1+X+Y)^2$，$d_{00}=h$。对 $k=ri+Dj$ 在 $0<k<N$ 的各对，置 $L_k=1-2N+k$，递推为
$$
 \begin{split}
  2(L_kh+3)d_{ij}={}&-L_k[d*d]_{ij}^{\circ}
                   -6[B*d]_{ij}^{\circ}-3[B*B]_{ij}.
 \end{split}
$$
星号表示两个下标分别相加的卷积。圆标只删去含待定 $d_{ij}$ 的项，故第一项删两端，第二项只删 $B_{00}d_{ij}$。分母由 G4698 非零。

## G4717b　系数恢复

代 $X=\lambda w^{-r},Y=\mu w^{-D}$。按 $k$ 归纳，上式各卷积之和正好给 G4698 的 $2N-k$ 次方程。因此
$$
         P_{N-k}=z_0\sum_{ri+Dj=k}d_{ij}\lambda^i\mu^j
                                 \qquad(0\le k<N).
$$
这一步不要求每个 $k$ 有唯一表示。若有多项必须相加，不能只选一个形式系数作实际系数。
