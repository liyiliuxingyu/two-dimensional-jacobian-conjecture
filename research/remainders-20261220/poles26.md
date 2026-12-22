# 极端随底值的变动

## G499a　每求一次底值系数要降多少阶

令 $t=1/y$。在 $U=s$ 的一条 $V$ 极端取 G492 的完整根 $\chi(t)$。记 $d=d_\nu<d_*=1-(p+q)\lambda$。在共同的有限开根参数中写
$$
    U(\chi+t^{d_*}z,y)=t^{-q\lambda}\Phi(t,z),\qquad
    V(\chi+t^{d_*}z,y)=t^{-p\lambda}\Psi(t,z) .
$$
$\Phi,\Psi$ 关于开根参数及 $z$ 正则，$\Phi(t,0)=s t^{q\lambda}$，由 (492) 有 $\partial_z\Phi(0,0)\ne0,\ \Psi(0,0)\ne0$。故用隐函数定理求
$$
    \Phi(t,z)-\Phi(t,0)=\eta,\qquad
    z=\varphi(t,\eta),\qquad \varphi(t,0)=0 .
$$
把 $\eta$ 换成 $(T-s)t^{q\lambda}$ 即得 $U=T$ 的根。对任一固定有限 $T$，首项、$\lambda$ 及 $d$ 都保持。此构造在两底值的极根间给出双射。确实新旧中心的距离阶至少为 $d_*+q\lambda>d_*$，在终式处只有同一个单根，反向用同一构造必回原根。反过来从任意新极根出发亦然。

因此在每个极根上
$$
 \begin{aligned}
  [(T-s)^j]V_\nu &= O(y^{p\lambda-jq\lambda}),\\
  [(T-s)^j]\partial_y V_\nu &= O(y^{p\lambda-jq\lambda-1}),\\
  [(T-s)^j](x_\nu-\xi) &= O(y^{-d-jq\lambda}).
 \end{aligned}                                                \tag{499}
$$
第三式在 $j=0$ 也成立，$j>0$ 还可把 $d$ 改成 $d_*$。求导时保持 $T$ 不变。各式都是局部级数系数的界，不涉及先在无穷端作数值微分。固定 $t$ 的任意幂时，只涉及有限个 $(T-s)$ 幂，故极根部分所取的系数为 $T$ 的多项式。

## G499b　不对有限根作未经验证的微分

若 $V_\nu$ 有限，则 $V_\nu\partial_y V_\nu=O(y^{-1-\epsilon})$，$\epsilon>0$。由 (498c)，有限根只可能在
$$
                      1+(L-1)d_\nu<h
$$
时贡献。因此 $h=0,1$ 均无贡献。对低重根，极阶至多 $\max(0,h-1)$。对高重根，$h\ge2$ 时有限根的极阶至多 $(h-1)A_\xi$。这些是对一般固定 $T$ 的估计。由 G498a 及本章第一节，全部主部与所有极根贡献之差本身是 $T$ 的多项式。超过上述极阶的有限根系数在一般 $T$ 为零，故逐个 $(T-s)^j$ 系数为零。整个过程不要求有限根也满足 (499)。

## G499c　每一行、每一层的极阶表

令 $0\le j\le k$，置
$$
          \theta_j=\frac{p-(j+1)q}{p+q},\qquad
   d_{h,j,\xi}=
       \begin{cases}
          \max(0,h-1),& A_\xi<B,\\
          \max(0,h A_\xi+\lceil\theta_j(A_\xi-1)\rceil-1),
                         & A_\xi>B .
       \end{cases}                                             \tag{499a}
$$
则 $M_{h,j}$ 在 $\xi$ 的极阶至多 $d_{h,j,\xi}$，无极点时按零计。

只剩极根部分。由 (499)，有贡献必须
$$
        1-h+(L-1)d\le (2p-jq)\lambda
                       =(1+\theta_j)(1-d_*) .
$$
因 $d_* > d$ 且 $1+\theta_j>0$，得
$$
                   Ld<h+\theta_j(1-d).
$$
若 $h+\theta_j\le0$，只有 $h=0,\theta_j\le0$ 需看，此时右端非正，不可能。其余情况用 $1/d\le A_\xi$ 得
$$
                        L<h A_\xi+\theta_j(A_\xi-1) .
$$
取严格小于右端的最大整数。对 $h\ge2$，因 $\theta_j>-1$，此界还包含上一节有限根的 $(h-1)A_\xi$。由此证毕。特别临界等号也不允许，直接向下取整会在右侧为整数时放宽一阶。
