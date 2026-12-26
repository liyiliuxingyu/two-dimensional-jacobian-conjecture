# 各个重根位置有共同的尺度

## G906a　比较截断的常数

在 (905) 中 $J_{t,z}(U,V)=\kappa F^{-c}$，$\kappa\ne0$。在 $z=\infty$ 取首一开根 $Y_0=\Phi^{1/N}$，$Y=F^{-1/u}Y_0$。由 G756，$UV$ 按 $Y$ 展开在 $\ell=(c-1)u$ 次有同一个常数 $c_\ell\ne0$。这里在代数函数域中固定 $F^{1/u}$。即使改变这个根，因 $u\mid\ell$，该系数也不变。

固定 $b$，比较 $UV$ 固定 $Y_0$ 时的 $F^{1-c}$ 项 $T_b$。由 G757 的计算它是 $z$ 首坐标的多项式，且满足
$$
       T_b'-\frac{c-1}c\frac{G_b'}{G_b}T_b
          =-\frac{\kappa}{cq F'(b)},\qquad
       G_b=(z+k\beta_b)(z-\beta_b)^k .                        \tag{906}
$$
确实此时 $d\log U=N\,dY_0/Y_0-cq\,dF/F$，外积右侧为 $\kappa F^{1-c}(dF/F)\wedge dz/F'(t)$。固定 $Y_0$ 反解 $z$ 的首项满足 $Y_0^B=G_b(z)$。把底参数换成 $F$ 仅在各 $b$ 附近作，因为 $F'(b)\ne0$。$T_b$ 在 $z$ 上的首项系数仍为 $c_\ell$。

## G906b　规范化根间距离

令 $z=\beta_b v$。由 G773 的唯一性，$F'(b)T_b(\beta_b v)/\beta_b$ 是与 $b$ 无关的同一个 $\ell$ 次多项式。由最高项
$$
             \boxed{\quad F'(b)\,\beta_b^{\ell-1}
                            =\gamma\in\mathbb C^* \quad(b\in\Gamma).\quad}
                                                               \tag{906a}
$$
这里的 $\beta_b$ 已减去根的平均值。若用未平移的根，须改用两首根之差除以 $B$。
