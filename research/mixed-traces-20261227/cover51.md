# 首式是平面单项式雅可比映射的循环商

## G2238a　分次环的一个覆盖

取独立变量 $x,y$，置
$$
                  w=x^m,\qquad L=y/x,\qquad k=y/x^h .
$$
则 $L^a w^b=x^{mb-a}y^a$。G2235 给
$$
           R_0=\mathbb C[x,y]^{\mu_m},
                  \qquad (x,y)\mapsto(\zeta x,\zeta y).
$$
$M_0$ 乘 $x^{m-2}$ 后是全体总次数模 $m$ 为 $m-2$ 的单项式张成的空间。这个变换保持模乘法。取权 $\operatorname{wt}(x,y)=(1,h)$，权差要除以 $m$ 才是原来的权差。

交换两目标使 $a=mi,\ b=mj-1$，此时 $p=hi,\ mq=hb+1,\ \epsilon=i,\ M=aq$。G317 的首式变为
$$
               f=x^{mp}A(y/x^h),\qquad
               g=x^{mq}B(y/x^h).
$$
两者都是多项式。$x=0$ 时 $f=y^a$。$x\ne0$ 时两者不共零，由 (317b)。故它们只在原点同时为零。

## G2238b　雅可比单项式

以变量顺序 $y,x$ 求行列式。因为 $dL\wedge dw=m x^{m-2}dy\wedge dx$，有
$$
      \boxed{\qquad
              J_{y,x}(f,g)=m\epsilon\, y^{Nn} .\qquad}       \tag{2238}
$$
事实上 $L^{Nn}w^n x^{m-2}=y^{Nn}$，用到了 $m-2=dn$。此处是首式的恒等式。对完整映射直接作同一代换，可能产生 $x$ 的负幂，不能声称也给出一个多项式覆盖。

记 $D=Nn=K-1=m(n+1)-2$，
$$
                t_0=rD+n=p+q-r-1=n(Nr+1).
$$
则 $J_0=L^D w^n$ 是 $M_0$ 中权 $t_0$ 的单项式，而 $J=H(L,w)^n$ 是 $\mathcal M$ 中的一个提升，因为 $J\,dL\wedge dw=\epsilon^{-1}dX\wedge dY$。
