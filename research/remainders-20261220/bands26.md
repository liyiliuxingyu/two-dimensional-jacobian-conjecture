# 在同一递推中放入一族独立向量

## G509a　同时控制两个 Laurent 方向

令 $S=p+q$。在 $U=s$ 的 $x$ 根方向，取
$$
          \Lambda=\max_\alpha\lambda_\alpha,\qquad
                         T_*=2/\Lambda-S .
$$
一般纤维上 $V$ 非常值，因为 $D V=1$，故有极点。由 G492，$0<\Lambda<1/S$，所以 $T_*>S$。对所有 $1\le d<T_*$，
$$
           K_d\in u\mathbb C[[u,v]],\qquad
           u=1/x,\quad v=1/(xy),\qquad D B_d\in W_\triangle.
                                                               \tag{509}
$$
先证在 $x=\infty,\ y=z/x$ 的测试上，$K_d=o(1)$。对 $N,M\ge1,\ Np-Mq=d$，G506 的真分式 $\mathcal R_x$ 在这处测试上趋零。G507a 第二方向的证明对任意 $d>0$ 仍成立，因为只用有界的 $y$、有限根和两商之差的插值。对一般 $s$ 得证后同样可取 $s=0$。事实上在该测试上 $U$ 有严格正的极阶 $c$，故分式 Laurent 展开的每个系数是 $s$ 的多项式，商的系数也是。再用 (508a) 取足够长的截断，除 $x$ 方向外也可在这处测试上丢掉其尾部。因为 $U,V$ 的差权首面各只有矩形顶点，$E=o(1)$。因此 $K_d$ 的最大差权严格负。这部分对任意正整数 $d$ 成立。

再在 $y=\infty$、$x$ 超越时估计 $\mathcal R_x$。有限根仍趋零，极根因分母差阶为零，按 G507a 给出的增长指数至多
$$
                         (d+S)\lambda_\nu-1<1 .
$$
同样可逐项取 $s=0$。在此处 $E=o(1)$ 源于两坐标关于 $y$ 的首系数成比例幂。足够长的同一截断可保证 (508a) 的尾部也趋零。得到 $K_d$ 的 $y$ 次数至多零，因为它是整指数级数。三处展开相容，也可在顶点的双 Laurent 环中验证。各归一化分母除去顶点后都有非零常数项，二项式及其有限截断的误差在每一个所用方向上均有相应阶界。用 G496a 即得 (509)。

## G509b　长链与短链同时存在

写 $v_d=D B_d$。若 $q\mid d$，则 $v_d=0$。其余 $1\le d<T_*$ 的 $v_d$ 线性无关。否则对应的 $B_d$ 线性组合落在 $\ker D=\mathbb C[U]$，但其中最大 $x$ 次数是 $dA$，不是 $qA$ 的倍数，矛盾。

若 $d+q<T_*$，则
$$
            B_{d+q}-\widetilde U B_d=[\widetilde U K_d]_{\ge0,x}
$$
的 $y$ 次数至多 $b$，差权至多 $c-1$。同样 $B_d$ 在 $1\le d<q$ 时本身就在 $E_\triangle$ 加常数的空间中。因此在 $s=0$ 且 G495b 的映射单射时，$C_\triangle v_{d+q}=\gamma^{-1}v_d$。不要求零底值可用时，以
$$
              B^{(s)}_{r,l}
                    =\sum_{i=0}^l \binom li (-s)^{l-i}\gamma^i B_{r+iq},
               \qquad 1\le r<q,\quad r+lq<T_*
$$
取代单个 $B_{r+lq}$。这是 $[(U-s)^l Z_0^r]_{\ge0,x}$。减去 $(U-s)B^{(s)}_{r,l-1}$ 仍满足两项支撑界，因为前一层的负部是相应 $K_d$ 的线性组合。减去常数以后由 G495b 有
$$
   C_\triangle D B^{(s)}_{r,l}=D B^{(s)}_{r,l-1}\ (l\ge1),
                 \qquad C_\triangle D B^{(s)}_{r,0}=0 .
$$
这是每个可用底值都存在的一组链。上三角换基的对角元非零，全部非零向量同时独立。

## G509c　必要界

取 $L=\lceil T_*\rceil-1$。与 G497c 合并，得到
$$
       \boxed{\quad
        S-\lfloor S/q\rfloor\le L-\lfloor L/q\rfloor
             \le\dim\mathcal M
             \le b(2a-b-1)/2-(g-1)-(N_P-1) .\quad}             \tag{509a}
$$
这里 $N_P$ 是 $P$ 的不同根数。首项已是 $p+q-k-1$，与 G495 只计算 $k+1$ 个向量不同。不得把原来的 $k+1$ 个也加上，常数一可能已在新族的张成空间中。新族保证 $\dim\ker C_\triangle\ge q-1$，故若 $\gcd(A,B)=1$ 则由 G496b 正好等于 $q-1$。
