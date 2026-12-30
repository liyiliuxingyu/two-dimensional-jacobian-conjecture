# 反转后的拉盖尔方程

## G4932a　特定多项式的系数递推

第一个因子作用后，反转系数并把变量换成负数，得到
$$
         Y(x)=\sum_{j=0}^l (-1)^j\binom lj\frac{x^j}{(\alpha)_j}.
$$
记系数为 $c_j$，在 $j>l$ 取零。对每个 $j\ge0$，
$$
            (j+1)(\alpha+j)c_{j+1}+(l-j)c_j=0 .
$$
于是 $xY''+(\alpha-x)Y'+lY=0$。由 G4930 的负实根性质，$Y$ 的所有根为正。它没有重根，因为在非零根处若重数为 $m\ge2$，$xY''$ 的重数为 $m-2$，另两项的重数都更大。

## G4932b　对数自变量

设 $x=e^t$。原方程化为
$$
         \partial_t^2 Y(e^t)+(\alpha-1-e^t)\partial_t Y(e^t)
                                  +l e^t Y(e^t)=0 .
$$
令 $f(t)=\exp(((\alpha-1)t-e^t)/2)Y(e^t)$。两次求导消去一次导数项，得
$$
 \begin{aligned}
            f''(t)&=-V_*(e^t) f(t),\\
            V_*(x)&=(l+\alpha/2)x-x^2/4-(\alpha-1)^2/4\\
                  &\le K=l^2+(l+1/2)\alpha-1/4 .
 \end{aligned}
$$
最后一式由配方，差为 $(2l+\alpha-x)^2/4$。指数因子严格为正，因此变换后相邻零点之差就是原根之比的对数。
