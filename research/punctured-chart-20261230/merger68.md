# 两个表面独立的约束再次合并

## G4113a　保留两个修正

G4102 的 $D$ 仍可使用，此处它表示二项展开中的级数。现在
$$
               J_2=(c+\gamma t)A+D .
$$
消去 $c$。用 $1+2b A_{n-3}=(n-1)T$ 和 $-2b-b A_{n-3}=(\alpha-n+1)T$，G4112 的三项给出
$$
 \begin{aligned}
     0&=-n\Delta/2+(n-1-2w)\gamma T,\\
     0&=(3n-3\alpha-1)\Delta/6\\
       &\qquad+(\alpha-n+1+w)\gamma T-w\gamma(1-4b)/n.
 \end{aligned}
$$
代入 $n=2w+h+1,\alpha=w+h/3$，这两个右侧分别等于 $-n/2$ 和 $(3n-3\alpha-1)/6$ 乘同一个数
$$
                     \Delta_\gamma=\Delta+
                             \frac{6\gamma(1-4b)}{n}.
$$

## G4113b　这一步不能消去混合型

[residual68.py](residual68.py) 将两条式子在有理函数域中检查，见[记录](residual.log)。因此仅得 $\Delta_\gamma=0$。若遗漏 G4111 的一项，计算会错误地迫使 $\gamma=0$。在 $\gamma\ne0$ 时，新等式还给出 $G\ne0$，但不能再用 G4102 的参数化 $b=u^2/(4u-1)$。

这也说明不能把 $\beta=0$ 的结论直接写成所有 $q=3$ 的结论。余一类的 $c_2$ 本来可以非零，同样不能使用本章化简。

[LayerWeights.lean](LayerWeights.lean) 检查八条局部命题，包括下降量的分类、余数和混合型两残差的相关性，见[日志](layerweightslean.log)。
