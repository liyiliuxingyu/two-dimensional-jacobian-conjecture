# 从行列式本身缩短反向正则检查

## G270a　先允许 Laurent 极点

本章直接用 [G264](leading19.md) 中的 $L,w$ 次数、最高项及完整的 (264)，先不要求逆图正则，也不假设 $R$ 的系数关系。记
$$
        X=\sum_{j\ge0} x_j(T) Z^j,\qquad
        Y=\sum_{j\ge0} y_j(T) Z^j
$$
为代入 $L=1/T,\ w=T^4Z-\Phi(T)$ 后的 Laurent 多项式。记 $\operatorname{ord}$ 为 $T=0$ 的阶，零元阶无穷大。由 $\Phi(0)=0$ 和最高项 $L^a w^2,L^b w$ 得
$$
 \begin{gathered}
 y_1=T^{4-b}(1+O(T)),\qquad \operatorname{ord} y_2\ge8-b,\\
 x_2=T^{8-a}(1+O(T)),\qquad \operatorname{ord} x_1\ge5-a,\\
      \operatorname{ord} y_0\ge1-b .
 \end{gathered}
$$
对 $j\ge2$，$x_j,y_j$ 都正则。$Z^0,Z^1$ 的行列式系数必须为零。设 $\psi=x_1/y_1$，依次给出
$$
 \begin{aligned}
         x_0'&=\psi y_0',\\
         \psi'&=\frac{2(x_2-\psi y_2)}{y_1^2}\,y_0'
                  =2T^{-\epsilon}(1+O(T))y_0'.             \tag{270}
 \end{aligned}
$$
第二式由 $x_1'y_1-x_1 y_1'+2x_0'y_2-2x_2 y_0'=0$ 得到。因 $\operatorname{ord}\psi\ge1+b-a$，$\psi y_2$ 比 $x_2$ 至少高一阶。这里不对 $y_0'$ 作除法。

## G270b　两项等价条件

在上述前提下，下列各条件等价。

1. $X,Y$ 在 $T,Z$ 图中都是多项式。
2. $y_0$ 正则。
3. $x_1$ 正则。
4. $[T^{1-b}]y_0=[T^{2-b}]y_0=0$。

先设 $y_0$ 正则。第一行 $\epsilon=-1$ 使 $\psi'$ 正则，故 $\psi$ 正则。第二行 $\epsilon=2$ 时，若 $y_0'(0)\ne0$，$\psi$ 有一阶极点，从而 $x_0'$ 有非零留数，矛盾。若 $y_0'$ 恰为一阶零，则 $\psi'$ 有非零留数，也矛盾。因 Laurent 多项式或有理函数的导数留数为零，$y_0'$ 必为零或至少二阶零，$\psi$ 仍正则。两行中 $x_0'$ 正则，从而 $x_0$ 正则，又 $x_1=\psi y_1$ 正则。这证明第二项给第一项。

若 $y_0$ 有 $l$ 阶极点，$1\le l\le b-1$，则 $\psi'$ 的阶为 $-l-1-\epsilon$。第一行 $l=1$ 不可能，否则导数有非零留数。其余情形 $\psi$ 有 $l+\epsilon$ 阶极点，故
$$
                  \operatorname{ord} x_1=4-b-l-\epsilon<0 .
$$
这证明第三项给第二项。第四项使第二行无极点，在第一行只容许前面已排除的一阶极点，故也给第二项。其余蕴含显然。

换回系数多项式，下列两个标量等式足以取代 G261 的三组负幂检查，
$$
     Y_{b-1}(0)=\eta,\qquad
     Y_{b-2}(0)=\delta+\eta Y_{b-1}'(0).                    \tag{270a}
$$
求导在这里指 $w$ 导数。还会自动有
$$
     X_{a-1}'(0)=2\eta,\qquad
     X_{a-2}'(0)=2\delta+\eta X_{a-1}''(0),                 \tag{270b}
$$
因为这两式来自 $x_1$ 的 $T^{5-a}$ 与 $T^{6-a}$ 项。第一行和第二行这两个指数都严格为负。单独拿 (270a) 而不核验 (264)，不能推出这些结论。

## G270c　参数关系也由两图正则性强制

现在假定上节的等价条件之一。由 $dX\wedge dY=-\epsilon Z^2\,dT\wedge dZ$，在 $T,Z$ 平面上
$$
                  X\,dY-\epsilon Z^3\,dT/3
$$
是闭多项式形式，故有多项式原函数。后一事实只要先对 $T$ 逐项积分，再修正一个 $Z$ 的多项式。限制到 $w=0$，有
$$
                    Z=\alpha T+\beta+\gamma/T+\delta/T^2+\eta/T^3 .
$$
$X,Y$ 限制后都是 $1/T$ 的多项式，所以 $X\,dY$ 在 $T=0$ 留数为零。原函数的微分也没有留数，故 $[T^{-1}]Z^3=0$，即
$$
            \gamma(\beta^2+\alpha\gamma)+2\alpha\beta\delta+\alpha^2\eta=0 .
$$
这就独立恢复 G261a 的等式。反向构造仍须另查 $\alpha\ne0$。本节没有删去该非零条件，也没有把先前的三项检查视为在任意输入下都可省略。
