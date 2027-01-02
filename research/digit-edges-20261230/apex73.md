# 若第三个方程的指数不共线

## G4489a　环面的顶点必须被交换

设 $G$ 的指数在 $(i,j,0)$ 平面内不共线。记 $\varepsilon_a,\varepsilon_f,\varepsilon_g$ 为标准基，$H=\psi(\varepsilon_g)$，并写
$$
       A=M_{ag},\qquad B=M_{fg},\qquad D_0=M_{gg}.
$$
若 $H=\varepsilon_g$，则 $\psi$ 置换 $G$ 的全部指数。其差张成前两坐标的平面，故 $A=B=0$。但由 G4487 去掉 $N\varepsilon_g=u+H$ 得
$$
       N((1-r)\varepsilon_a+\varepsilon_f)=e+w_0-H ,
       \qquad B-(r-1)A=e_g+1-H_g .
$$
右端的第三个分量至少为一，矛盾。因此 $H=(i_H,j_H,0)$ 为 $G$ 的一个指数，且 $B-(r-1)A=e_g+1$。

## G4489b　两条直线和两个负特征向量

由 $\psi^2=1$，$\psi(H)=\varepsilon_g$。比较第三个分量可知
$$
  iA+jB=
  \begin{cases}
       D_0+1 & ((i,j,0)=H),\\
       D_0 & (\text{其余指数}).
  \end{cases}
$$
故 $\gcd(A,B)=1$，且至少两个指数落在第二行。又 $N(\varepsilon_g-H)=-(\varepsilon_g-H)$。此向量不会与 $e$ 成比例，因为它的第三坐标是正数，第二坐标 $-j_H$ 非正，而 $e_f,e_g$ 均正。

于是 G4488 的本原向量确实存在，必满足 $kA+tB=0$。因 $G$ 的指数不共线，它不能与任意本原二项式在环面上相伴。
