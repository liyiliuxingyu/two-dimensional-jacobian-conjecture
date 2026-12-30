# 补曲线的开集确实是整个平面

## G4974a　从平面到曲面

使用 [G4770](../adjacent-coefficients-20261230/rational77.md) 的变量 $t,y$。为避免同 $U$ 的二次系数混淆，记
$$
      r_*=c^{-1}+t^2+t^4y,\qquad g_*=c(1+t^2y)^2+y .
$$
当 $r_*\ne0$，取 $w=-r_*^2g_*,\ S=t/r_*$，则 $L=1/r_*$。当 $t\ne0$，取 $x=1/t,\ b=r_*/t$。这两处覆盖平面，并由 G4973 的过渡式相接。因此得到平面到 $\mathcal X\setminus\mathcal E$ 的态射。

## G4974b　两图上的逆及行列式

在 $L\ne0$ 上取 [G4776](../adjacent-coefficients-20261230/openisom77.md) 的逆
$$
             t=S/L,\qquad y=L^2(wS^2-1-wL)/c .
$$
在 $x\ne0$ 上取 $t=1/x,\ y=b x^3-x^2-c^{-1}x^4$，这是把 $r_*=bt$ 解回 $y$。两逆在交叠上相同，故确为同构。

若 $V,U$ 满足 G4956，记 $\pi=(V,U)$。在第一图行列式为 $32L$。在第二图 $\operatorname{Jac}_{x,b}(w,S)=-b$，行列式为 $-32x$。所以 $\mathcal E$ 是唯一的雅可比零曲线且系数为一。限制到平面上的行列式为 $32$。
