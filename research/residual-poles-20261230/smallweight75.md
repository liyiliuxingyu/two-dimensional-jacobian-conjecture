# 小权次数恰好保留一个平方项

## G4684a　不变式和沿直线的系数

由 G4683 及 $q\ge2$，$V$ 关于 $S$ 的次数至多二。它在 $Y=2S+A(w)$ 反号下不变，故
$$
                    V=F_0(w)+(c_0+c_1 w)Y^2,\qquad
                             \deg F_0\le 2q+1 .
$$
在 $\mathcal L$ 处 $w=0$，$Y$ 有极，而 $V$ 正则，所以 $c_0=0$。又因 $w=b^3x+g(b)$ 不变且 $b'=-b+O(b^2)$，$g$ 的一次项必为零。若 $c_1=0$，则 $dV$ 沿整条 $\mathcal L$ 消失，违反 $dV\wedge dU$ 在 $x\ne0$ 处非零。因此 $D=2q+1$。

## G4684b　选取代数方程的归一化

可在以下外积方程内独立缩放两个目标。记 $B(w)=-A(w)$，于是 $S=(Y+B)/2$。写
$$
 \begin{split}
     w&=b^3 x+\kappa b^2-\delta b^3-c b^4,\qquad c\ne0,\\
     V&=F_0(w)+wY^2,\\
     \operatorname{Jac}_{w,Y}(V,U)
                &=8\big(w S^4-\kappa S^2+\delta S+c\big).
 \end{split}
$$
此处 $B$ 是多项式。若 $\kappa=0$，则在 $w=0$ 上 $x=\delta+c b$，可将原平面的这条直线沿 $S=1/b$ 与第三平面的 $w=0$ 直线粘合为到 $Z$ 的非常值射影直线，违反仿射性。故 $\kappa c\ne0$。
