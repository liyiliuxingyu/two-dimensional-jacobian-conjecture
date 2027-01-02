# 一个二次的雅可比多项式

## G1295a　余下是两个零点

改取 $T=v^p(v-1)^q$。由零点处极阶和无穷处的消失，
$$
 \begin{gathered}
    M=v^{p-1}(v-1)^{q-1},\quad X=(a v+b)/M,\qquad
          R=(c v+d_0)/M,\qquad a d_0-b c\ne0 .
 \end{gathered}
$$
本节的 $a,b$ 是 $k$ 中系数。直接算
$$
 \begin{aligned}
 J(v)&=\frac{\partial(X,Y)}{\partial(v,z)}
            =\frac{\partial(R,S)}{\partial(v,z)}\\
   &=A'\{a v(v-1)-(a v+b)(2v-p+1)\}
                                -A(a'v+b')(4v-p).
 \end{aligned}                                                \tag{1295}
$$
换成 $B,c,d_0$ 得同一多项式。它次数至多二，且不恒零。

## G1295b　有限根只能在两个端点

在开集 $v\ne0,1,\infty$ 上，$Y,S$ 非零，原曲面关于第一源的投影局部同构，$S/Y$ 的一般纤维光滑。在本情形 $J$ 无零点。也可不调用一般光滑性直接计算
$$
                 -J(v)\,\partial_X S
                   =\frac{\partial(Y,S)}{\partial(v,z)}
                   = A^2 T' T .
$$
$\partial_X S$ 是 G1271a 的多项式，故 $J$ 的其他有限零点只能是 $p/4$。该点原底面投影恰为二次分歧，由 G1283 的局部图，$\partial_X S$ 在一般横截曲线上恰为单零。因为 $(Y,u)$ 与 $(X,Y)$ 都是局部坐标，固定 $Y$ 对 $X$ 求导只差单位因子。右端 $T'$ 在那里也只有单零，所以 $J$ 非零。
