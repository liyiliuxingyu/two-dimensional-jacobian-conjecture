# 再取分母一次项的两个系数

## G5987a　只需混合最高项

$\mathcal T$ 的分母一次项等于
$$
     \frac1R\left(h^2 x+y^2 C_2+
              \frac{2hy xW+y^2 C_1}{t}
                       +\frac{y^2 C_0}{t^2}\right).
$$
对 $i\ge2$，$-di+\lfloor i/m\rfloor<-d-1$。故先由负 $d$ 次系数及 $C_2\in\mathbb C\cdot1$ 得 $x\in E'$。再由 $t^{-d-1}$ 的系数，得到
$$
                  Z=2h_*d\,xW+d^2 C_1\in E' .
$$
由 G5984，$Z$ 的混合最高项是 $2h_* d c_* x^{\ell+1}z^b$。这里不要求单独证明 $xW$ 和 $C_1$ 都在 $E'$。

## G5987b　七个向量全部独立

按下列顺序给出向量和逐个消去的主元
$$
  \begin{array}{c|ccccccc}
   & Z&W&U&V&A_1&x&1\\ \hline
   \text{主元}& x^{\ell+1}z^b&x^\ell z^b&x^{m-1}
                         &x^{\ell-1}z^b&x^{m-2}&x&1 .
  \end{array}
$$
每个主元在其右边的向量中系数为零，见 G5983 和 G5984 的权及 $m>3$。各自本列的系数均非零。七个向量都在 $E'$，与其维数至多六矛盾。故 $d\ge3$ 时亦不可能。这一段没有使用非整倍数的余项，适用于恰为一次的 $S$。
