# 用 Hessian 行列式分离固定部分

## G5885a　把扣去的数写成一个多项式

沿 G5878，$P\ne0$。记 $H(a)$ 为 $F$ 的 Hessian 行列式限制到 $C$ 后，对 $\mathbb C[a]$ 取乘法行列式。在各分量的函数域中，由 $F_Y=0$ 的隐微分，
$$
          F_{XX}F_{YY}-F_{XY}^2
                           =6z\,\frac{da}{dx}.
$$
对 $p$ 上方每条支，右边零阶为 $\operatorname{ord} z+e_a-e_x$，$e_a,e_x$ 是相应函数在支参数上的局部次数。有限点上的范数阶即这些阶数之和，可对一般纤维的各共轭相乘后取极限计算。

$z_0\ne0$ 时在 $p$ 得 $\mu_p-1$。$z_0=0$ 时 $\sum \operatorname{ord} z=r,\ \sum e_x=2$，故贡献为 $\mu_p-1+\eta_p$。因此 $\deg H=2m+\ell-4$。

## G5885b　先筛选斜率

由 G5881 可知
$$
            J(a)=D(a)/H(a)^3\in\mathbb C[a],\qquad
         \operatorname{ord}_{a_0}J=\sum_b C_{a_0 b}.
$$
每个 $C_{ab}$ 为偶数，所以 $J$ 差一个常数因子为平方。任何有多项式参数的成员，其斜率使 $J$ 至少有 $(m-1)(m-2)$ 重零。这个判据只是必要条件。在所余斜率仍要找至少 $m-1$ 重的临界值，因为 $\sum\mu_p\ge m-1$。
