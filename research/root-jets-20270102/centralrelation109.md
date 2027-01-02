# 将相邻项的次数论证与模数三分开

## G7383a　更一般的带权条件

暂只作多项式命题。令 $k\ge2,\ D\ge1,\ R=kD\ge3$，$h$ 首一且无重根。给定整数 $p\ge2$，令 $b=p-1-1/k$，假设存在多项式解
$$
 \mathcal L_b(U_0)=1,\quad
 \mathcal L_{b+1}(U_k)=A_k,\quad
 \mathcal L_p(U_{k+1})=A_{k+1}
$$
且 $\deg A_k\le R,\ \deg A_{k+1}\le R+D$。再假定有非零常数 $\alpha,\alpha'$，使每个根上
$$
        A_k(c)=\alpha\lambda_c^k,\qquad
        A_{k+1}(c)=\alpha'\lambda_c^{k+1},\qquad \lambda_c\ne0 .
$$
若另有次数至多 $2D$ 的 $C$ 在根上取 $\lambda_c^2$，仍可在 $R>2D+2$ 时构造 [G7373](rationaldata109.md) 的低次插值。

## G7383b　对三个原像重复比较

由 $b>0$ 和最高项比较，$\deg U_0=bR$。在第二项除去 $hU_0$ 的必要倍数，剩余像只差常数乘 $h$，故原像可降到一次。第三项用 $h^p$ 消去例外次数，因 $p$ 为正整数，像完全不变，次数降到 $D+1$。两原像在根处分别乘 $-(b+1)H$ 与 $-pH$，于是得到 [G7373](rationaldata109.md) 的两个低次多项式。其余步骤不变。

此处假定系数域为特征零，保证带权次数的比较与上述非零常数缩放合法。抽象插值本身可用更一般的域。
