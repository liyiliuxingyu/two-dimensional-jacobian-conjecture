# 任意除子赋值上的括号

## G6292a　统一的次数损失

令 $K=\mathbb C(U,V)\subset L=\mathbb C(x,y)$，取有限正规闭包 $\widetilde L$。固定其上一个除子赋值 $v$，值群归一为 $\mathbb Z$。在相应光滑模型的一般点，以 $s=0$ 给出该除子，取另一参数 $t$。写
$$
      d(H)=-v(H),\qquad
      \delta=1+\operatorname{ord}_v(dU\wedge dV),\qquad
      [F,H]=\frac{dF\wedge dH}{dU\wedge dV}.
$$
在 $dF,dH$ 中，$d$ 是外微分。对零函数取次数负无穷。因 $s$ 的偏导至多降低赋值一，$t$ 的偏导不降低赋值，楔积的每项只有一个 $s$ 偏导，所以
$$
                    d([F,H])\le d(F)+d(H)+\delta .
$$
这是除子的一般点结论，不涉及所有非离散赋值。

## G6292b　延拓与归一

若先在 $L$ 上取除子再作有限扩张，分歧指数为 $r$，则 $d$ 与 $\delta$ 同乘 $r$。对后者，在一般点用 $s=s_1^r$ 乘单位，剩余域扩张可分，故二形式阶数由 $a$ 变成 $ra+r-1$。可在上层统一除以 $r$ 继续使用同一不等式，此时次数允许分数。下文均在这样的共同尺度上比较。

这里使用了 [G243](../rulings-20261219/hamilton18.md) 的除子计算。每个 $K$ 嵌入都保持括号，因为分母也固定。共轭 $X=\sigma x$ 的导子 $H\mapsto[X,H]$ 因此仍满足 [G6279](../omitted-exponents-20261231/allconjugates95.md) 的多次微分等式。
