# 有界坐标必须有一次极限

## G4783a　不允许有严格负的最高权

设 $V,U$ 满足 G4782b 末尾条件，$\lambda(V)\le0$。若零权部分只是常数，先减去它。记两者最高项为 $H(T)S^{-d}$ 和 $E(T)S^j$，$d\ge0$，且 $H$ 非常数。确实当 $d>0$ 时 $T\mid H$。以 $a\ne0$ 记行列式乘子。换到 $T,S$ 后
$$
            \operatorname{Jac}_{T,S}(V,U)=a(T-1)+acS^{-2}.
$$
故 $j\ge d+1$。最高可能幂 $S^{j-d-1}$ 的系数为 $jH'E+dHE'$，它非零，否则 $H^jE^d$ 导数恒零，与 $H$ 非常数矛盾。因此 $j=d+1$，且上述系数恰为 $a(T-1)$。

## G4783b　比较多项式次数

设 $u=\deg H\ge1,\ v=\deg E$。由 G4781，$v\ge j$。最高系数含乘子 $ju+dv>0$，故
$$
                 u+v-1=1,\qquad 1\le j=d+1\le v .
$$
只有 $u=v=j=1,\ d=0$。于是 $V$ 的零权部分必须为 $\alpha T+\beta,\ \alpha\ne0$，而 $U$ 的最高项为 $\gamma(T-1)S$，$\alpha\gamma=a$。

由 G4782 的正则性和负次项的形状，沿 $r=0$ 有 $V=\alpha+\beta,\ U=\gamma/t+\delta$。故如 G4772，不存在多项式逆。这个结论允许 $V,U$ 关于 $S$ 具有任意次数。
