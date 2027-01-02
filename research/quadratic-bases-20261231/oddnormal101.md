# 无主部的全部二次式

## G6709a　分解一个倒数幂

G6708 中 $Q(A)$ 的唯一极点是零。因 $Q$ 为多项式，$A$ 只在零有极点。对任一根 $\nu$ 满足 $Q(\nu)=\alpha$，$A^{-1}(\nu)$ 只能是无穷点。因此所有根相同，记为 $b$。令 $n=\deg P$，得
$$
          P(X)=p_0(X-b)^n,\qquad
          A=b+cT^{-d},\qquad k=(n+1)d
$$
其中 $cp_0\ne0$，$d\ge1$。注意 $b$ 是顶点在无穷的值，未必是下层某条补轴的底值。

## G6709b　显式表达与两段次数

由 G6700 和面积式，
$$
 \begin{aligned}
  r&=\lambda(w-\beta),\qquad
              \lambda=-T^{(n+1)d+1}/(d p_0 c^{n+1}),\\
  z&=b+cT^{-d}-r^2,\qquad
  u=p_0\int_0^r (z-b+s^2)^n ds .
 \end{aligned}
$$
置 $N=2n+1$，$I^\sharp=\mathbb C(z,r)$。在固定 $z$ 时，$u$ 是 $r$ 的 $N$ 次多项式。又 $T^d=c/(z-b+r^2)$，右边在 $\mathbb C(r)(z)$ 中有一阶极点。故
$$
        [I^\sharp:I]=N,\qquad [J:I^\sharp]=d,\qquad
                     [J:I]=Nd>1 .
$$
若 $d>1$，$J/I^\sharp$ 循环，固定 $r$ 即可写出所有旋转。
