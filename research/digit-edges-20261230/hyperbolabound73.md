# 无次数上界的双曲线排除

## G4526a　取整矛盾

由 G4524、G4525 得
$$
                b\ge2,\qquad bK+a\le h,\qquad K=k\ell/d .
$$
若 $\ell<d$，则 $h\le\ell$ 且 $h\le d-\ell=k-t<k$。由 $d=k+\ell-t<k+\ell$，
$$
                   2k\ell\ \ge\ h(k+\ell)\ >\ hd .
$$
故 $bK>h$，矛盾。若 $\ell\ge d$，有 $K\ge k$。由 $h\mid d,\ h\mid\ell$ 和 G4522 的 $d\mid bt$，可知
$$
                        h\mid b(d-\ell+t)=bk .
$$
于是 $h\le bk<bK+a$，仍矛盾。等号 $\ell=d$ 已包含在第二种情形中。

## G4526b　对两条支撑的应用

综上，在 G4515 规定的条件下，一条支撑不能在某组平面坐标下写为 $AB-1$，即使另一条的次数任意。若另一条本身是坐标，另由 [G4406](../coordinate-support-20261230/twosupport72.md) 排除。故结合 [G4029](../conjugate-axis-20261230/conic67.md) 的两种二次正规形，可排除所有 $2+n$ 的双支撑。

这里关于任意双曲线的论证没有用 G4505 至 G4512 的五次根分类。它与 G4513 在 $2+5$ 上给出两条不同的检验路线，但都要保留最初的几何条件。此结论仍列为手写证明候选。
