# 任意下标的根代数

## G4450a　缩放约定

设 $\pi$ 为奇素数，记 $\nu=\operatorname{ord}_\pi$、$\mathcal O=\mathbb Z_{(\pi)}$。设 $C\in\mathcal O,\ \nu(A)=-s<0$，取
$$
      \tau=\pi^s,\qquad u=\tau A,\quad v=\tau A',\quad
                  Z=X/\tau,\qquad F_u(Z)=H_M(A,C;\tau Z).
$$
$u$ 为单位，$v$ 为局部整数的情形将足够。记 $a_k$ 为 $F_u$ 的第 $k$ 项系数。由定义，
$$
       a_k=\binom Mk\frac{\prod_{i=0}^{k-1}(u+\tau i)}{(C)_k} .
$$
乘 $(C)_M$ 后系数全在 $\mathcal O$，最高系数是单位。故 $P=F_u/a_M\in\mathcal O[Z]$ 首一且次数为 $M$。

## G4450b　先在整环系数上取商

令 $\mathcal R=\mathcal O[Z]/(P)$，记 $z$ 为 $Z$ 的像。以 $1,z,\ldots,z^{M-1}$ 为基，它是自由 $\mathcal O$ 模。任意 $1+\pi w,\ w\in\mathcal R$ 都可逆，因为乘法矩阵模 $\pi$ 为单位矩阵，行列式在 $\mathcal O$ 中可逆，逆矩阵把一送到所需逆元。

后面还会在 $\mathcal R_{\mathbb Q}=\mathbb Q[Z]/(P)$ 中做除法。$\mathcal R$ 由上述幂基嵌入这个有理代数。特别地 $1+\tau z$ 在两处都可逆，$z$ 在有理代数中可逆，因为 $F_u(0)=1$。未假定 $z$ 在 $\mathcal R$ 内可逆。
