# 固定顶点必经过一次底函数扩张

## G6713a　中间层真正的长边

在 G6712 的平面上，$U$ 关于 $H$ 的次数是 $pB_I$，最高系数为
$$
                    P_I(b+Y^2)/(2Y)^{pB_I},
$$
其中 $P_I=[u^{pB_I}]U$ 的次数为 $pA_I$。因为 $U$ 已是多项式，该系数确为多项式，次数 $p(2A_I-B_I)>pB_I$。另一目标同理。由 [G344](../contact-20261220/shrink20.md) 的剪切可保留 $Y$ 为长边。由 [G350](../orbits-20261220/rigid21.md) 及 [G6665](../vertical-centers-20261231/intrinsicbase100.md)，故可取
$$
      t_{I^\sharp}=Y,\quad B_{I^\sharp}=B_I,\quad
                        A_{I^\sharp}=2A_I-B_I .
$$

## G6713b　最后一步非平凡

若 $I^\sharp=J$，同一层的内在底 $Y,T$ 应相差仿射一次变换，但 $Y=\rho(w-\beta)$ 与 $T$ 独立。故 $I^\sharp\subsetneq J$。$Y$ 在 $T$ 一般纤维上次数为一，且 $dH\wedge dY=dw\wedge dT$。由 [G6670](../vertical-centers-20261231/reciprocalpower100.md)，平移缩放后有
$$
         H=T^{-d},\quad \rho=T^{d+1}/d,\qquad
                 d=[J:I^\sharp]\ge2 .
$$
可将 $H$ 的加法常数吸收到 $G$ 中。于是固定顶点正给一次二重底覆盖，后接一个真正的倒数幂扩张，$[J:I]=2d$。
