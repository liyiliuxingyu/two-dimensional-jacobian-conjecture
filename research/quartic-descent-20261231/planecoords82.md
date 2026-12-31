# 从一元输入写出平面坐标

## G5210a　显式公式

在 $K[t,y]$ 上按 [G4770](../adjacent-coefficients-20261230/rational77.md) 取
$$
\begin{gathered}
 z_0=1+t^2y,\quad R=c^{-1}+t^2z_0,\quad g=cz_0^2+y,\qquad
 w=-R^2g,\quad m=2t .
\end{gathered}
$$
用 G5206 的 $d=D/w,\ b=r/w,\ J=(k+4H)/w$。以下一元多项式均在上述 $w$ 取值。令
$$
\begin{aligned}
 \widehat V&=G-gm^2 C+2Rgm d,\\
 \widehat U&=l-gm^2 b-RgmJ-4c z_0m H .
\end{aligned}
$$
两式显然在 $K[t,y]$ 内。为了应用行列式计算，需要核对它们确实对应于 $X=m/R$。

## G5210b　只在多项式环计算

由定义 $1+gt^2=cz_0R$。代入上式可得
$$
\begin{aligned}
 R^2\widehat V&=A m^2-2D mR+G R^2,\\
 R^3\widehat U&=h m^3+r m^2R+k mR^2+lR^3 .
\end{aligned}
$$
第二式中需合并的两项为
$$
      wH m^3-4H mR^2=-4H mR^2(1+gt^2)=-4c z_0m H R^3 .
$$
所以整个代换没有遗漏 $R=0$ 时的多项式值。$R$ 的常数项为 $c^{-1}\ne0$，下文可从多项式恒等式中消去其幂。
