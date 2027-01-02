# 最后一行重新选择权

## G4681a　原目标和反不变函数

只余 $\chi=1,\ e=m=R=1$。设
$$
     S'=-S-A(w),\quad w'=w,\quad Y=2S+A(w),\quad
                L_0=Sx=S^4 w-S^4g(1/S).
$$
仍有 $\deg g=4,\ g(0)=0$。此时 $\mathcal J=f$，由 $F\sim f+1$ 得 $\Omega\sim Y\,dS\wedge dw$。在 $S,w$ 上对合行列式为负一，故
$$
       \operatorname{Jac}(V,W)\sim YW,\qquad
       \operatorname{Jac}(V,D_-)\sim L_0+L_0',\qquad
                              H=-L_0'/L_0 .
$$
前两式的 $\sim$ 表示差非零常数倍。给 $S,w$ 赋权 $q,1$，令 $a=[w^q]A\ne0$。第二式右端最高权式为
$$
                         w(S^4+(S+a w^q)^4) .
$$

## G4681b　不能漏掉纯幂

记 $D=\deg_{\mathrm{wt}}V$，最高权式为 $V_*$。若 $V_*(0,1)=0$，固定一般 $V=v$，令 $w\to\infty$ 并将 $S$ 写为 $w^q Z$。根特化给出 $Z\to0$ 的分支。这里 $w$ 全局正则，此分支必在 $Z$ 曲面之外。此时 $L_0/w^{4q+1}\to0$，$L_0'/w^{4q+1}\to a^4\ne0$，使 $H$ 有极，违反 [G3970](../conjugate-axis-20261230/ends67.md)。因此 $V_*(0,1)\ne0$。
