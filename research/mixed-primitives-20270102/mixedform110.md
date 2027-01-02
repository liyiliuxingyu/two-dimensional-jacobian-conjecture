# 在固定目标首根下取得的精确微分

## G7412a　不固定横向首一变量

沿 [G7409](rootchoice110.md) 固定 $Y$，原行列式为 $c_*\ne0$。由 $G=\lambda+Y^m$，
$$
            \partial_x F\big|_Y
                    =\frac{c_*}{mY^{m-1}}\partial_Y y .
$$
确实右侧来自 $dF\wedge dG=c_* dx\wedge dy$ 的 $dx\wedge dY$ 项。$\theta$ 随 $x$ 变动，固定 $Z$ 将使这一步多出一项。用 $y=\bar y+h^{-3}t$ 求导，
$$
       \partial_Y y=h^{-3}\left(\theta+
                 \sum_{j\ge2}(1-j)a_j\theta^{1-j}Y^{-j}\right).
$$
$\bar y$ 不贡献此微分。若没有先求导就把均值代入同一公式，会多出一个没有依据的约束。

## G7412b　每一项都来自一个确定的系数

将多项式 $F$ 代入 $y$ 的 Laurent 展开。因系数属于 $K=\mathbb C(x,\theta)$，左边正是对其中各项系数在 $K$ 内求导。因此
$$
      \omega_j=a_j h^{-3}\theta^{1-j}dx,
          \qquad j=0,2,3,\ldots
$$
都是 $K$ 内的全微分。仅在该记法中 $j=0$ 规定 $a_j=1$，与 [G7408](mixedinput110.md) 的目标参数区分。特征零确保右边被除去的系数 $1-j$ 非零。没有从不存在的 $j=1$ 导数项推断任何结论。
