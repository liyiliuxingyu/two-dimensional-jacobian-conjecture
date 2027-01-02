# 从两列系数恢复层指标的互素性

## G4454a　两个约分方向分开

取 [G4351](../quartic-support-20261230/shiftsetup71.md) 的全部非整数条件。令 $\pi\mid q$，则 $\pi$ 为奇素数。$qA=q(M+\epsilon)-p$ 与 $q$ 互素，而
$$
              qA'=qA+i-q,\qquad q(A'-A)=i-q .
$$
若 $\pi\mid i$，则 $\nu(A'-A)>\nu(A)$，与 G4453 中的条件相符。故后段某非整指数层若有共同根，必须满足
$$
                             \gcd(q,i)=1 .
$$
这与 [G4361](../quartic-support-20261230/threeresidue71.md) 对 $\gcd(q,p-i)$ 的限制使用了不同的参数差。后者至多为三，且取三时须有 $\epsilon=1,\ M\equiv2\bmod3,\ i\equiv-2h\bmod9$。

## G4454b　一族不依赖下标形状的排除

取 $q=15,\ d=7,\ i=12,\ a=1$，$h$ 为任意满足 $\gcd(h,15)=1$ 的正整数。$p=22h$ 与 $q$ 互素，故 $\alpha'=(p+3)/15$ 非整数。$n=3h+1$，取 $\ell=h+1$，则 $k=3\ell-2=n$，满足 [G3912](../volume-form-20261230/critical66.md) 的整除及商的同余。由 $3\mid i$，这个层在全部此种 $h$ 下两列可逆。

这里选取的整数只用于说明系数条件。没有从给定整数反推出几何对象。若 $\alpha'$ 是整数，系数前的普通二项式因子可为零。这种情况仍按 [G4270](../axis-contact-20261230/latesystem70.md) 另查。
