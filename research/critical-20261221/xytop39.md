# 横向的局部对应

## G1229a　横坐标高次项

以下额外使用 [G247d](../rulings-20261219/rectangle18.md) 和 [G248b](../rulings-20261219/orders18.md) 的两个支撑性质。经平移，设
$$
      [X^a]P=\gamma Y^b,\quad \gamma\ne0,\qquad
                    Y^{b-1}\mid[X^{a-1}]P .                  \tag{1229}
$$
第二条可从权 $(1,-d)$ 在 $0<d<1$ 无换边直接读出。若 $X^{a-1}Y^j$ 非零且 $j<b-1$，取 $1/(b-j)<d<1$ 就会严格超过顶点。由 (1220) 还知首两项给出的中心
$$
                    m(y)=-[X^{a-1}]P/(a\gamma y^b)
                            =m_0+m_1/y .
$$

## G1229b　一个分量不依赖横变量的情形

在二维开集上若 $F(H)=F$ 且 $H_2=\varphi(y)$，则由 $\det DH=1$ 以及 $P$ 的首两项
$$
 \begin{gathered}
   H_1=\psi(y)x+\eta(y),\quad \psi\varphi'=1,\qquad
   \varphi^b=y^b(\varphi')^a,\qquad
             \eta=m(\varphi)-\psi m(y).
 \end{gathered}                                                \tag{1229a}
$$
取 $y,\varphi$ 都非零的小圆盘，选定分数幂。以 $\delta=(a-b)/a$ 表示正数，存在常数 $\xi,C$，使
$$
                  \varphi^\delta=\xi y^\delta+C,\qquad
                                \xi^a=1 .
$$
这是把 $\varphi' \varphi^{-b/a}=\xi y^{-b/a}$ 积分而得。单位根的选择不随局部变量变动。
