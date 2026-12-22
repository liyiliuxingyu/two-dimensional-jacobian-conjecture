# 体积权为零时的唯一首项

## G1233a　留数直接排除非零根

设 $J(P,Q)=K\ne0$，本条不要求矩形。任取 $c\in\mathbb C$，代入 $Y=1/t,\ X=c+tu$，设
$$
     P(c+tu,1/t)=t^{-D}(f(u)+tG(t,u)),\qquad D>0,\ f\ne0 .
$$
则 $f$ 必为单项式。确实，若有非零根 $\alpha$，固定一个常数 $p$，方程 $f(u)+tG(t,u)=pt^D$ 在 $(0,\alpha)$ 处有曲线分支。这一点在代数曲线上，且 $t=0$ 不为分量。于正规化取 $t$ 零阶 $e>0$ 的一点，$u$ 的值为 $\alpha$。多项式一形式 $P\,dQ-K(X-c)dY$ 闭，在仿射平面上正合。在这条分支上 $P=p$，故 $(X-c)dY$ 的留数为零。但
$$
          (X-c)dY=-u\,dt/t,\qquad
                    \operatorname{Res}=-e\alpha\ne0 .
$$
矛盾。此论证不要求 $Q$ 的值有限，亦不要求 $\alpha$ 单根。交换两方向同理。

## G1233b　严格的支撑不等式

在 (1229) 和 [G248b](../rulings-20261219/orders18.md) 的权条件下，所有非零项 $X^lY^m$ 满足 $l-m\le a-b$，因可令权 $(1,-d)$ 的 $d$ 上升到一。对 $X=1/t,Y=tu$ 应用 G1233a，顶点已经给出 $u^b$ 项，故
$$
     (l,m)\ne(a,b)\quad\Longrightarrow\quad l-m<a-b .
                                                               \tag{1233}
$$
特别 G1229 的 $m_1=0$。同理，对任一 $c$ 只要 $P(c,Y)$ 非常数，则在 $(X-c,Y)$ 上使 $m-l$ 最大的项也唯一。
