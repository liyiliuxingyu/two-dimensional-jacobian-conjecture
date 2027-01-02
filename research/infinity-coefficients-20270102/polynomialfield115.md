# 多项式参数的初等中间域引理

## G7829a　从极小多项式提取一次生成元

设 $\mathbb C\subsetneq L\subseteq\mathbb C(s)$ 包含非常数多项式 $f(s)$。令 $M(T)\in L[T]$ 为 $s$ 的首一极小多项式，次数 $e$。它整除 $(f(T)-f(s))/\operatorname{lc}(f)$。首一因子的系数对 $\mathbb C[s]$ 整，且在其分式域内，故实际属于 $\mathbb C[s]$。余下的首一因子也如此。

被分解多项式的总次数等于 $T$ 次数，二者在乘法下都可加，且每个因子的总次数至少是 $T$ 次数。故 $M$ 的总次数为 $e$。它至少有一个系数 $\theta(s)$ 非常数，否则超越元 $s$ 满足复系数代数方程。因而 $1\le\deg\theta\le e$。

## G7829b　生成元已给出整个中间域

记 $d=\deg\theta$。$1,s,\ldots,s^{d-1}$ 在 $\mathbb C(\theta)$ 上线性无关。若有关系，清去分母后，非零项 $s^j p_j(\theta)$ 的次数模 $d$ 互异，最高项不可能消去。反向由 $\theta(T)-\theta(s)$ 得扩张次数至多 $d$，故恰为 $d$。

由于 $\mathbb C(\theta)\subseteq L$，乘法公式给 $d=e[L:\mathbb C(\theta)]$，所以 $d=e$ 且 $L=\mathbb C(\theta)$。其中的多项式都属于 $\mathbb C[\theta]$，因为约分后的非恒定分母有有限根，而非常值复多项式 $\theta$ 必取到该值。
