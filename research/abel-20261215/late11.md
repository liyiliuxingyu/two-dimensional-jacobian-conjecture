# 常数项先达到临界值时的二进限制

## G160g　保留模二的精度

仍用 [G160a](general11.md) 的 $\delta=r=1$ 初始归一，设 $\eta\ne0$，这一次 $h<t$。令
$$
       s=\max_{i\ge2}\frac{\nu(\eta)-\nu(e_i)}{i},
       \qquad a=s-h,\qquad \rho=2s-h .
$$
则 $a>0$，而且必有
$$
        \rho=0\qquad\text{或}\qquad 2\rho\ge\min(2a,1).
$$
特别是 $s<0$ 且 $\rho\ne0$ 时，必有 $\rho\ge1/2$。若 $\rho=0$，则只能是 G160c 的四次首式。

**首式。** 由 $h<t$ 知至少有一个 $i$ 满足 $\nu(\eta)-\nu(e_i)>i h$，故 $a>0$。再有 $\rho\ge0$。确实 $h\ge0$ 时显然，$h<0$ 时是 G160c 的最小值不等式。若 $\rho=0$ 则 $h<0$，恰是该不等式的等号情形。

以下假定 $\rho>0$。在 G160a 取 $\nu(\ell)=s$，有 $\nu(\delta)=a,\nu(r)=\rho$。此时 $X$ 整且 $\overline X$ 为非常数，常数项一。$S$ 亦整。写 $X=A+B$ 为偶、奇分解。G160b 给出 $\overline J=0$ 及 $\overline Y(\overline Y+\overline A)=0$。因 $Y$ 无常数项、$A(0)=1$，故 $\overline Y=0$。于是
$$
             H=S-X(A-1)-\delta w-rw^2
$$
的所有系数赋值均严格为正。

**提高精度。** 记 $\mathcal O$ 为赋值环，以下模二指在 $\mathcal O/(2)$ 内计算，不能仅在剩余域中计算。将 (160a) 改写成
$$
    H^2+(X+\delta w)H+X^2\theta H+\delta wXB+r^2 w^4
                               \equiv 0\pmod{2}.                \tag{160g}
$$
反设 $2\rho<\min(2a,1)$。分两种情形。

若 $\overline A\ne1$，剩余域上线性算子 $N\mapsto \overline X N+\overline X^2\theta N$ 单射。消去 $\overline X$ 后，奇部是 $(1+\overline A)N_1$，若为零便有 $N_1=0$，由偶部得 $N_0=0$。将 $H_*= \delta w B$ 代入 (160g) 左端，其残差模二为
$$
                    \delta^2 w^2(B^2+B)+r^2w^4
$$
因为 $H_*$ 是偶多项式。其赋值恰为 $2\rho<1$。若 $H-H_*$ 有更低赋值，则该层的约化给出上述单射的非零核。故可将差除以 $r^2$，约化后得到 $\overline X\mid w^4$，矛盾。

若 $\overline A=1$，改用 (160g) 的奇部，记 $H_0,H_1$ 为偶、奇部分。奇部可写为
$$
         B H+\delta wH_0+X(1+X)H_1+\delta wB^2
                                     \equiv0\pmod 2 .
$$
在 $\mathcal O[w]/(2,X)$ 中，$B=X-A$ 是单位，因为 $A-1$ 每个系数赋值都严格为正，故取足够大的幂后被二整除。所以 $H$ 在该商环中是 $\delta$ 的倍数。再看 (160g) 全式，有
$$
                     r^2w^4\in (X,2,\delta^2)\subset\mathcal O[w].
$$
写 $r^2w^4=XP+2Q+\delta^2R$。由于 $2\rho<\min(2a,1)$，$XP$ 的赋值必须为 $2\rho$。$X$ 的最小系数赋值为零，由乘积赋值相加，$P/r^2$ 仍整。除以 $r^2$ 后约化，又得 $\overline X\mid w^4$，同样矛盾。这里不要求 $X$ 在特征零的最高次系数为单位。

本节只能控制一定范围的临界半径。它并未排除 $s\ge0$ 的一般情形，也没有把 G160c 的单独四次首式提升成特征零解。
