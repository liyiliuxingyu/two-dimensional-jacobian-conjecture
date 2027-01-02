# 倒数换元及其行列式

## G4770a　先在有理函数域计算

将 G4769 的五项合并，写 $S=(Y+B(w))/2$。于是
$$
 \operatorname{Jac}_{w,Y}(\mathcal V,\mathcal U)
     =16L,\qquad L=wS^4-S^2+c .
$$
在独立变量 $t,y$ 上作如下定义，分母只有非零常数 $c$。
$$
\begin{gathered}
 z=1+t^2y,\quad r=c^{-1}+t^2 z,\quad g=c z^2+y,\\
 w=-r^2 g,\quad M=2t-rB(w).
\end{gathered}
$$
有 $1+t^2g=crz$ 和 $cr^2-t^4 g-t^2=r$。在 $r\ne0$ 上取 $S=t/r,\ Y=M/r$，得到 $L=1/r$。

## G4770b　导数的次序

在 $tr\ne0$ 上可再用中间变量 $x=1/t,\ b=r/t$。此时
$$
      w=b^3x+b^2-cb^4,\qquad S=1/b .
$$
相应两个行列式为
$$
  \operatorname{Jac}_{t,y}(x,b)=-t,\qquad
  \operatorname{Jac}_{x,b}(w,S)=-b .
$$
由 $Y=2S-B(w)$，得 $\operatorname{Jac}_{t,y}(w,Y)=2r$。因此复合后得到常数 $16L\cdot 2r=32$。还须证明两个复合坐标本身没有极点。
