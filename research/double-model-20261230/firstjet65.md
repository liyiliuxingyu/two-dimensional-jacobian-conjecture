# 一阶方向系数也是内在常数

## G3880a　确定差函数

令 $D_\varphi=h_\varphi-\varphi(\gamma)h$。由 G3879，固定一般 $V$ 后，在每条长截面它至多有 $l-1$ 阶极点。短截面用 [G3803](../split-scales-20261230/monomial64.md) 的本原参数 $s^{-g}$，因 $l<g$ 无极点。在全曲线上总极阶至多一，故由 G3878 的正亏格，$D_\varphi\in\mathbb C(V)$。

在一条短截面上，$D_\varphi$ 的常数项与 $V$ 无关。确实写 $r=s^{-1}, y=r^{ql}V$，在相应的简单根附近 $s^{1-l}D_\varphi$ 解析，代入 $y$ 的每个正次项都至少降低 $ql>l-1$ 个单位。因此 $D_\varphi$ 是复常数。

## G3880b　完整公式

先取 $\varphi(a)=a-\gamma$，称对应常数为 $c$。由 G3879，在每条真轴无穷处 $H_*(a-\gamma)\to c$。故 $H_*(a-\gamma)^2\to0$。一般 Taylor 余项再用 (3879) 即得
$$
             \boxed{\quad h_\varphi=\varphi(\gamma)h
                                      +c\varphi'(\gamma).\quad}       \tag{3880}
$$
特别 $c$ 由同一条真轴和同一个根 $H_*$ 决定，也与圆柱无关。若 $q$ 次根选择使 $(V/a_0)^{1/q}=H_*(\gamma/a)^{1/(pq)}$ 在方向盘内成立，其中末因子在 $\gamma$ 取一，则
$$
            [(V/a_0)^{1/q}]_{\ge0,v}=h-\frac{c}{pq\gamma}.
$$
比较两个多项式部分时保留了平移常数，并未证明它必须为零。
