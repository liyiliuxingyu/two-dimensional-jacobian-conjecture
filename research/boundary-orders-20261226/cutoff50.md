# 决定全部拉回次数的有限截断

## G2119a　首个可变项

对超越的一般 $x$，在 $y=\infty$ 用 $Y=U^{1/N}$，选根使 $Y=\lambda(x)y+O(1)$，$\lambda^N=P(x)$。据 [G245](../rulings-20261219/moving18.md)，
$$
 \begin{gathered}
  J=1-N,\qquad V=\psi(Y)+c(x)Y^J+\text{更低项},\\
   \psi(Y)=\sum_{a>J}v_aY^a,\quad v_a\in\mathbb C,
       \qquad c'(x)=-1/(N\lambda(x)),\\
   h=\gcd(N,\{a>J:v_a\ne0\}),\qquad
   c(x)^h=(-1/N)^h Z_0(x),\qquad
   Z_0(x)=R(x)^h/P(x)^{h/N}.
 \end{gathered}
$$
$R=-N\lambda c$ 为多项式，$P^{h/N}$ 取相应根。$c$ 非常数。$h\mid B$，用 $a=qB$ 的首项及互素性即可。旋转 $Y$ 得 $N/h$ 个不同截断。以下把以 $Y$ 为大变量的分数 Laurent 级数的最高指数记为 $\deg_Y$，零级数取 $-\infty$。

## G2119b　选定目标的所有共轭

把 $u(t)=Y^N$ 代入 $\gamma$，记 $v(t)$ 的全部 $d$ 个共轭为 $W_j(Y)$。用本原参数，故
$$
                      f(Y^N,v)=\prod_{j=1}^d(v-W_j(Y)).
$$
令
$$
 \begin{gathered}
  w_j=\max\{J,\deg_Y(\psi-W_j)\},\qquad
  T_\Gamma=\{j:w_j=J\},\qquad a_j=[Y^J]W_j .
 \end{gathered}
$$
则有精确等式
$$
  \boxed{\quad n_\Gamma=\sum_j w_j,\qquad
  [y^{n_\Gamma}]G=C_\Gamma\lambda^{n_\Gamma}
                    \prod_{j\in T_\Gamma}(c(x)-a_j) .\quad}    \tag{2119}
$$
这里 $C_\Gamma$ 非零常数。逐因子取最高项，等于阈值时用 $c(x)$ 非常数排除相消。转回 $y$ 只须乘相应的 $\lambda$ 次幂。因左侧来自多项式，总指数是非负整数，右端首系数必在 $\mathbb C[x]$ 中。
