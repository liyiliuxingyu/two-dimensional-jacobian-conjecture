# 临界像的切线斜率

## G5248a　固定坐标和平移

考察 [G4956](../shift-relations-20261230/quadraticagain79.md) 的模型，取 $\deg A=2j>1,\ \deg h=3j$。系数域为复数域。要求两坐标在 [G4782](../adjacent-coefficients-20261230/generator77.md) 的交环内，且
$$
        V_wU_X-V_XU_w=wX^4-4X^2+16c,\qquad c\ne0 .
$$
按 [G4957](../shift-relations-20261230/centerreview79.md)、[G4958](../shift-relations-20261230/centernormal79.md)、[G4962](../shift-relations-20261230/smallcubic79.md) 和 [G4963](../shift-relations-20261230/fourdenom79.md) 归一化。特别是从 $U$ 减去适当的 $V$ 的倍数，调整 $V,U$ 的常数。保留
$$
 \begin{gathered}
   B=D/A,\quad Y=X-B,\quad V=F+AY^2,\quad U=e+pY+vY^2+hY^3,\\
   z=\deg_\infty B,\quad s=j+z,\quad N=2s,\quad
   \mu=5j-2,\quad t=2z+1-j/2,\quad \rho=3s-\mu .
 \end{gathered}
$$
由 [G4966](../shift-relations-20261230/thirddivdiff79.md) 和 [G5061](../ramification-traces-20261230/evensetup80.md)，$j$ 为正偶数，$z,t\ge1$，$2t=4s-\mu$。

## G5248b　先约去纵向偏导的公共零点

用上标圈表示在 $w=w_0=b^2-cb^4,\ X=2/b$ 上的限制。设
$$
  g=\gcd(V_X^\circ,U_X^\circ),\qquad
       A_1=V_X^\circ/g,\quad B_1=U_X^\circ/g .
$$
由 [G4959](../shift-relations-20261230/quarticcurve79.md) 和 [G4961](../shift-relations-20261230/exactlength79.md)，这三个量是多项式，$g(0)\ne0$，且
$$
       \deg_b g=4j-2+(j+t)=5j+t-2 .
$$
链式法则和行列式为零给
$$
       B_1(V^\circ)'=A_1(U^\circ)' .
$$
故 $B_1/A_1$ 是临界像的切线斜率。只在有理函数域里做除法，未要求有限点处临界像光滑。
