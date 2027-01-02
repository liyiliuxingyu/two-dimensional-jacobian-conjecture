# 节点图排除整除的接触阶

## G548a　两个截距中必有一个整除另一个

考虑 G546 的前两类收缩线 $E_c$，即 $\zeta\ne0$ 时的正号线，或 $\zeta=0$ 时 $c\ne c_*$ 的线。写
$$
      l=\begin{cases}
         k_c,&\zeta\ne0,\\
         k_c/2,&\zeta=0 ,
      \end{cases}
      \qquad U-c=\xi\eta,\qquad w=\xi^{k_c}\cdot\text{单位}.
$$
$E_c$ 由 $\xi=0$ 给出，线上 $M$ 是 $\eta^l$ 的非零常数倍。图的原点 $P_c$ 即 $M=0$，包括 $l=1$ 的光滑图。$V$ 在两条坐标轴上都非常值，否则有限映射收缩一条曲线。减去 $V(P_c)$，在 $\xi=0$ 和 $\eta=0$ 上的首阶分别写成 $lf,lg$。这些阶为 $l$ 的倍数来自循环不变性，且 $1\le f\le r$。

差符号后雅可比系数是
$$
            B=(\xi\partial_\xi-\eta\partial_\eta)V .
$$
它在原点为零，两轴上的首阶仍是 $lf,lg$。由 G547a，恰有一条真轴通过，且在图上 $B$ 为其光滑方程的 $\lambda_i$ 次幂乘单位。该方程可以写成 $\eta=h(\xi)$ 或 $\xi=h(\eta)$，$h(0)=0$ 且不恒零。令 $j=\operatorname{ord}_0 h$，轴的稳定性给出 $l\mid j+1$。记 $N=(j+1)/l$，则
$$
\begin{array}{c|c|c|c|c}
 \text{图}&\lambda_i&\text{首阶比}&
       \operatorname{ord}_{D_i,P_c}(U-c)&
       \operatorname{ord}_{D_i,P_c}w\\ \hline
 \eta=h(\xi)&lf& g=j f&N& k_c/l\\
 \xi=h(\eta)&lg& f=j g&N& jk_c/l
\end{array}                                                    \tag{548}
$$
限制在轴上，从图到商的参数次数为 $l$。表中 $\operatorname{ord}_{D_i,P_c}$ 表示限制到这条光滑轴后在该点的阶。下文用 $v=\min(f,g)$。

## G548b　缺少全部对角项

**必要条件。**
$$
           N\nmid v,\qquad N\ge2,\qquad j\ge 2l-1 .            \tag{548a}
$$
只证第一行，第二行交换坐标。按正权 $(1,j)$，$B$ 最低项为
$$
             C(\eta-A\xi^j)^{lv},\qquad CA\ne0 .
$$
每个二项式系数都非零。取 $\xi^j$ 共 $t$ 次时成为对角单项式的条件是 $(j+1)t=lv$，即 $Nt=v$。而 $B$ 的每个对角项都被求导算子消灭，矛盾。这个论证在 $j=1$ 时也保持两个非零截距。特别 $l>1$ 时必有一条切向阶严格大于一的方向。

## G548c　限制到轴上仍能读出另一个阶

还可减去 $U$ 的多项式 $P$ 使
$$
        \operatorname{ord}_{D_i,P_c}(V-P(U))=jv,\qquad
                  \mu_{P_c}=N\lambda_i.                       \tag{548b}
$$
这里 $\mu$ 是中间面到目标在该点的局部次数。确实去掉权至多 $jlv$ 的全部对角项后，$V-P(U)$ 的首部由上面的二项式逐项除以 $(j+1)t-lv$ 得到。代入 $\eta=A\xi^j+\cdots$，首系数除去非零因子后是
$$
           \sum_{t=0}^{lv}
             \frac{(-1)^t\binom{lv}t}{(j+1)t-lv}\ne0 .
$$
对 $h=lv$，将 $h!/\prod_{t=0}^h(z+t)$ 对单根作部分分式，再取 $z=-lv/(j+1)$ 即得。除以参数次数 $l$ 给第一式。第二式在图上以 $U-c=\xi\eta$ 取交，局部次数为 $lf+lg$，再除以 $l$。第二行仍交换坐标。

因此轴到像的正规化在该点的局部次数必整除
$$
                 \gcd(N,jv)=\gcd(N,v).
$$
式 (548a) 只排除 $N$ 整除 $v$，没有推出这两个数互素。
