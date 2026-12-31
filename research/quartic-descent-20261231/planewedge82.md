# 不除以变量的行列式证明

## G5211a　求导时消除分母的幂

设 $\partial$ 为 $t,y$ 中任一偏导，记 $\epsilon_\partial=R\partial m-m\partial R$。设
$$
\begin{aligned}
 a_1&=A'm^2-2D'mR+G'R^2,& b_1&=2Am-2DR,\\
 a_2&=h'm^3+r'm^2R+k'mR^2+l'R^3,&
 b_2&=3hm^2+2rmR+kR^2.
\end{aligned}
$$
将 G5210b 两式求导、乘 $R$，再依次减去原式乘 $2\partial R,3\partial R$，得
$$
 R^3\partial\widehat V=a_1R\partial w+b_1\epsilon_\partial,\qquad
 R^4\partial\widehat U=a_2R\partial w+b_2\epsilon_\partial .
$$

## G5211b　两个因子

用 G5206 五行及 $cR^2-t^4g-t^2=R$，
$$
 a_1b_2-b_1a_2=wm^4-4m^2R^2+16cR^4=16R^3 .
$$
另一因子按 G5210a 直接求偏导可得
$$
            w_t\epsilon_{\partial_y}-w_y\epsilon_{\partial_t}=2R^3 .
$$
例如右式左边可先写成 $-2t w_t R_y-2w_y(R-tR_t)$，再用 $R_y=t^4,\ R_t=2t+4t^3y$ 展开。两行取行列式遂得
$$
  R^7\operatorname{Jac}_{t,y}(\widehat V,\widehat U)
              = R\cdot 16R^3\cdot 2R^3=32R^7 .
$$
消去 $R^7$ 即证。
