# 多底值模型落在矩曲线的哪一支

## G1066a　换到首一变量

恢复 [G905](../single-20261221/many35.md) 和 [G976](../lines-20261221/axis36.md) 的假设，改用 $N=qB$ 表示 G1056 的 $n$。在光滑射影曲线 $C$ 上取
$$
        \lambda^u=F(t),\qquad v=z/\lambda,\qquad
            d_0=\ell-1=k-u,\qquad e=kh-1 .
$$
$F$ 无重根，次数 $M=uh$。曲线对 $t$ 的次数为 $u$，在每个 $b\in\Gamma$ 全分歧，在无穷上有 $u$ 个不同点。$U=F^{-cq}\Phi(t,\lambda v)$ 为首一中心化 $N$ 次式，$V$ 的同类表达式也首一。用原式的雅可比得
$$
             J_{t,v}(U,V)=\kappa\lambda^{-k}.
$$
故 $Y=U^{1/N}$ 下 $V$ 的高次截断为常数系数 Laurent 多项式 $H(Y)$，同 G1065a。取 $V$ 的 $Y^{1-N}$ 系数的相反数为 $\tau$，则
$$
                   d\tau=(\kappa/N)\lambda^{-k}dt .           \tag{1066}
$$
这与 [G909](../single-20261221/equations35.md) 的零次方程相同。

## G1066b　开根变换

取本原 $u$ 次单位根 $\zeta$。当 $\lambda\mapsto\zeta\lambda$ 时，$U(v),V(v)$ 变为 $U(\zeta v),V(\zeta v)$，所以 $H$ 中非零指数均被 $u$ 整除，$\tau$ 乘 $\zeta$。又由 G906，$H$ 中 $\ell-N$ 次系数非零，最高次为 $pB$。因 $\gcd(N,pB,\ell)=u$，G1056 的 $d$ 恰为 $u$。
