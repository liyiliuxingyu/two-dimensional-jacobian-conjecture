# 一次分量上的原函数与轴交同余

## G2329a　先在整张第一图求原函数

记
$$
 I(L,w)=\int_0^L H(z,w)^n dz,\quad
 J(L,w)=\int_0^L X(z,w)Y_L(z,w)dz,\quad J_0'=P Q'.
$$
直接求导并对 $z$ 分部积分得到
$$
                X\,dY=d(J+J_0(w))+\epsilon I\,dw .
$$
在任意仿射式块的各正规化上，$\epsilon I\,dw$ 因此正合，原函数为
$J_0(s(w))-J_0(w)-J(L,w)$。只要求这是有理函数的等式。若代入 G2328，右边为 Laurent 多项式，在 $w=0$ 处微分留数为零。$w=\infty$ 时 $I$ 以 $\kappa^K w^{rK+n}/K$ 开头，故原函数的最高次数恰为 $p+q$。

## G2329b　一个常数同时用于所有根

对 (2328) 令 $l(w)=g(w)+\eta_0/w$，取 $\epsilon I(l(w),w)$ 的任一 Laurent 原函数 $U_*(w)$。有常数 $a_*$ 使
$$
  J_0(s(w))-J_0(w)-P(w)(Q(s(w))-Q(w))-U_*(w)
                         \equiv a_*\pmod{l(w)^2} .            \tag{2329}
$$
若 $\eta_0=0$ 在多项式环取同余，否则用 Laurent 环。确实 $J-P(w)(Y-Q(w))$ 中的被积式含因子 $z$，积分后被 $L^2$ 整除。另一方面，沿 $l$ 有
$$
   \det(\Gamma'(w),\Gamma'(s(w)))\equiv
                         -c\epsilon\alpha^n l'(w)\pmod{l(w)} .
$$
这是沿曲线对 $F(l(w),w)=\Gamma(s(w))$ 求导，再模 $l$ 取行列式。第一式中的常数不能在不同交点分别选择。两种同余都只给必要条件。
