# 由行列式到五个系数

## G5206a　明确两个变量

令
$$
 V=A X^2-2D X+G,\qquad U=h X^3+r X^2+k X+l .
$$
用撇表示 $w$ 的导数。在多项式环中，$V_w U_X-V_X U_w=wX^4-4X^2+16c$ 等价于
$$
 \begin{aligned}
 3A'h-2Ah'&=w,\\
 A'r-3D'h-Ar'+Dh'&=0,\\
 A'k-2Ak'+3hG'&=E,\\
 Al'&=Dk'-D'k+rG',\\
 kG'+2Dl'&=16c .
 \end{aligned}
$$
第三行中的 $E$ 是 G5205 所定义者。行列式的三次系数是第二行左端的两倍，一次系数是第四行右端减左端的两倍。首行在 $A=wC,\ h=wH$ 时约去 $w$ 正是 G5205 的首式。

## G5206b　归一的起点

在交环内由 [G4786](../adjacent-coefficients-20261230/quadratics77.md) 和 [G4787](../adjacent-coefficients-20261230/Wronskian77.md) 得 $w^2\mid D,\ C(0)H(0)=1$。用互逆常数缩放 $V,U$ 使 $H(0)=C(0)=1$，此举不改变行列式。第二、三行在零点依次给 $r(0)=0,\ k(0)=-4$。故可写
$$
           D=wd,\quad r=wb,\quad k=wJ-4H .
$$
下面的双向参数化只需这些表示和五行等式。尤其在反向推导中仅假定 $w\mid D$ 也够，第二行会恢复 $w^2\mid D$。
