# 在两套坐标中保持次数资料

## G624a　每次进入 $S$ 坐标时的条件

从现在起 $w,Y$ 固定，$S,f,W,Q$ 可按 G623 改变。用 $w$ 作超越元，在 $Y=\infty$ 取首项。规定 $m=2a+1$，$C$ 为正整数且 $C\equiv1\bmod m$，$J_1=(C-1)/m$。定义
$$
  dw\wedge dY=K S^{-2}dS\wedge df
                =J_2\,dW\wedge dQ,\qquad J_2=-K/D(f).
$$
我们要在每次进入本步时有以下资料，符号 $\sim$ 在本章的首项公式中允许相差非零常数。
$$
\begin{array}{c|cc}
       &Y\to\infty\ (w\text{ 固定})& f\to\infty\ (S\text{ 固定})\\ \hline
 S & w^{aC}Y^{mC}&\\
 K & w^{a(C-J_1)}Y^{2aC}& S^{-2aJ_1} f^{aC}\\
 w & & S^{-2C} f^{mC}
\end{array}                                                     \tag{624}
$$
另要求 $K$ 在 $S\ne0$ 正则，其零点只能在 $w=0$。同样 $J_2$ 在 $W\ne0$ 正则且零点只能在 $w=0$。这两项性质一直成立。事实上 $dw\wedge dY$ 在 $\mathcal Z$ 的光滑部分正则，零点只能在 $w=0$。由 G615b 及 $\omega\propto T^{-1}dw\wedge dY$ 得其除子为 $\sum_i l_i E_i$，或直接在每条 $E_i$ 一般点算。两张倒置图都光滑，故 $K$ 和 $J_2$ 分别是相应 Laurent 多项式环中 $w$ 的某个幂的因子。这里只说整除，未假设它们有相同的全部因子。

## G624b　初始值

初始 $f=z$。由 (595a)、G617a，在 $Y=\infty$ 有
$$
 x\sim w^{-aL}Y^{-mL},\qquad y\sim w^{ag}Y^{mg},
 \qquad z\sim w^{a(g-2L)}Y^{m(g-2L)} .
$$
第三式的 $Y$ 指数为正。故 $S=xD(z)\sim w^{aC}Y^{mC}$，其中 $C=ag-mL$。由 G615b 得
$$
        H_i\sim w^{a(g-2L)-r}Y^{m(g-2L)-g}
                   =w^{C-J_1}Y^{2C}.
$$
又 $K\propto\prod_i H_i^{l_i}$，由 (618) 核对右栏，即得 (624)。

## G624c　反解时的两个细节

固定超越的 $w$，$S$ 是 $Y$ 的 $mC$ 次多项式。取 $S=T^{mC}$，由 (624) 在无穷反解，首项 $Y\sim w^{-a/m}T$，所有系数在 $\mathbb C(w^{1/m})$。这是因约去最高幂后首根非零且简单，逐项反解的分母只用这首根及常数。用 $T$ 的全部 $mC$ 次旋转得到全部根。$w$ 关于 $f$ 为 $mC$ 次，固定一般 $S,w$ 后，反解出的 $f$ 也恰为全部互异的根，因为 $S,f$ 生成函数域。也可由扩张次数和特征零的可分性看出。

设 $\epsilon$ 是本原 $m$ 次单位根。把 $w^{1/m}$ 乘 $\epsilon$ 对反解的效果等于把 $T$ 乘 $\epsilon^{-a}$，两者给出同一首项且 $S$ 不变。故任何有理函数在这一展开中若某幂的系数为非零常数，则幂指数为 $m$ 的倍数。以后用 $W$ 的反解时也会用到这个事实。
