# 二次曲线模型的重复参数次数至少为二

## G6544a　中间的二重扩张

记 $F^+=\mathbb C(w,z)$。由 G6537、G6538，
$$
     L=\mathbb C(x,z),\qquad [L:F^+]=a,\qquad [F^+:F]=2 .
$$
最后一式也可以由
$$
           D=z^2,\quad u=2w-Dw^2,\quad T=z(1-Dw)
$$
直接检查。固定 $D,u,T$ 的换片为
$$
                z\longmapsto-z,\qquad w\longmapsto 2/z^2-w .
$$
已知 $F$ 与 $w$ 可恢复 $z=T/(1-Dw)$，故 $F(x)=L$。

## G6544b　原平面的长边是指定的

若 $a=1$，则 $L=F^+$。上述换片固定 $F$，也固定 $K$。由 [G346](../contact-20261220/symmetry20.md)，原平面的长边 $x$ 在任何 $K$ 自同构下都变成 $x$ 的仿射一次式。因此 $\mathbb C(x)$ 中的 $w$ 必仍被送到 $\mathbb C(x)$ 中。但 $2/z^2-w$ 由于 $z$ 超越于 $\mathbb C(x)$ 不属于该域，矛盾。

故排除 G6543a 的仿射一次式，也排除 G6543b 的一次分式。所有二次曲线模型必须有
$$
         a\ge2,\qquad w=\lambda+cX^{-a},
              \qquad z=\gamma(X)+C_* X^{a+1}y
$$
其中 $C_*\ne0$。这里的 $\gamma$ 已包括横向平移。$L/F^+$ 是循环扩张，$F^+/F$ 的非平凡自同构不能提升成保持 $K$ 的原自同构。
