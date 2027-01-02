# 系数类在去一位后封闭

## G4588a　比原来略宽的系数类

令 $\mathcal O=\mathbb Z_{(\pi)}$。称某有理式为本节的单位系数，若可写成两个 $\mathcal O[T]$ 多项式的比值，分子、分母模 $\pi$ 均为非零常数。它在每个整数点有定义，为局部单位，且模任意 $\pi^b$ 可由 $\mathcal O[T]$ 中的多项式代替。分母除以常数项后对余项作有限几何展开即可。

在当前层写 $N=N_j$，变量为 $Z$，考虑
$$
    D(Z)=\sum_{k=0}^{\lfloor N/2\rfloor} r_k Z^{-k},\quad r_0\ne0,
 \qquad
 \frac{r_{k+1}}{r_k}=\frac{(N-2k)(N-2k-1)}{k+1}\,b(k)
$$
其中 $b$ 为单位系数。由 [G4457](../digit-edges-20261230/coefficients73.md)，最初可取 $D=Z^{-M}F$，$b(k)=1/(4(u+\tau(M-1-k)))$，$G$ 同理。乘 $Z^M$ 只给对数导数加一个整数。

## G4588b　完整的参考列

简写 $N=\pi N'+2c+d,\ d\in\{0,1\}$。以 $k_*=c+\pi m$ 为每个块的参考项，$0\le m\le\lfloor N'/2\rfloor$。每个实际出现的块都含这个参考项，因 $\lfloor N/2\rfloor=\pi\lfloor N'/2\rfloor+c+(N'\bmod2)(g+d)$ 且 $c+g+d<\pi$。

置 $Y=Z^\pi/\pi$。参考列为
$$
         X=Z^{-c}D_1(Y),\qquad
               D_1(Y)=\sum_m \pi^{-m} r_{c+\pi m}Y^{-m}.
$$
$Y$ 权为 $\sigma_{j+1}$，在 $Y$ 中算权等同于代入后算权。
