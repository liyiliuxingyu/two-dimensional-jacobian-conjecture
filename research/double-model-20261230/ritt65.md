# 一次使用 Ritt 第二定理

## G3864a　得到两个复合

由 G3863 和 Newton 恒等式，$\prod_{P(t_i)=s}(Z-W(t_i))$ 除常数项外的系数都与 $s$ 无关。故存在多项式 $A,C_1$ 满足
$$
                  A(W(t))=C_1(P(t)),\qquad
                \deg A=\delta,\quad\deg C_1=L .              \tag{3864}
$$
次数由两边比较。这时 $\gcd(L,\delta)=1$ 同时给出两个外层次数和两个内层次数互素。由 [Zieve 与 Müller 定理 2.17](https://websites.umich.edu/zieve/papers/peter.pdf#page=11) 的 Ritt 第二定理，有以下可能。

* 幂型。某个右因子在仿射变换后为纯幂。若这个右因子是 $W$，另一个右因子 $P$ 在仿射变换后形如 $t^s H_*(t^L)$。
* Chebyshev 型。$W$ 经左右仿射变换后是 $T_L$。

这里的右因子指内层多项式。所用版本不要求四个多项式不可分解。

## G3864b　较短因子不可能被忽略

由 G3860，首个平移次数 $v_1$ 满足 $\delta\mid2v_1+1$。因此 $L\ge3v_1+1>\delta$。若幂型中 $P$ 等价于 $t^s H_*(t^L)$，就只能 $H_*$ 为常数。故幂型在两个方向上都给出 $P$ 经左右仿射变换后成为 $t^\delta$。

若为 Chebyshev 型，则因 $L=n_0D^-$，$W$ 是某个 $D^-$ 次多项式的多项式。下一节检验这个分解与最后一次交换是否相容。
