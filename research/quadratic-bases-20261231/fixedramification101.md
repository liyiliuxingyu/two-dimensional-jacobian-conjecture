# 固定顶点模型的共轭根为什么各自分开

## G6759a　第一级循环作用

依 G6738 至 G6739，$I^\sharp=\mathbb C(Y,H)$，其中
$$
           z=b+Y^a,\qquad a Y^{a-1}u=H+G(Y),
                    \qquad T^d=1/H .
$$
每个 $\zeta^a=1$ 诱导 $I^\sharp/I$ 的自同构
$$
       Y\longmapsto\zeta Y,\qquad
                  H\longmapsto H_\zeta
               =\zeta H+\zeta G(Y)-G(\zeta Y).
$$
记 $E_\zeta=\zeta^{-1}G(\zeta Y)-G(Y)$，则 $H_\zeta=\zeta(H-E_\zeta)$。

## G6759b　两个共轭分母不能成比例

若 $E_\zeta=E_\eta$ 且 $\zeta\ne\eta$，则 $G((\zeta/\eta)Y)=(\zeta/\eta)G(Y)$。于是相应非平凡自同构在 $(Y,H)$ 平面上为线性对角变换，固定原点，与 $U,V$ 多项式且面积处处非零矛盾。

所以这些关于 $H$ 的一次因子互不相伴。更强地，任一非平凡商 $\xi$ 的 $G(\xi Y)-\xi G(Y)$ 不可能是常数，否则同样产生仿射不动点。这里使用了目标正则性，并非任意有理函数 $G$ 都会分开这些因子。
