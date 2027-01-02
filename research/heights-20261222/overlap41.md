# 在同一角点比较两种反演

## G1368a　两种固定项

仍令 $A_0(X)=[Y^b]P$ 首一。取纵向反演的 $\ell_0(X)=A_0(X)^{1/b}$ 在 $X=\infty$ 的首项为 $X^{a/b}$。按 [G1255](../action-20261222/vertical40.md)，在 $Y=\infty$ 有
$$
 \begin{aligned}
 Q&=\sum_{i>1-b} v_i P^{i/b}
       -\frac{K G(X)}{b\ell_0(X)}P^{(1-b)/b}
       +\text{纵次数至多 }-b\text{ 的项},\\
          G'-\frac{A_0'}{b A_0}G&=1 .
 \end{aligned}                                                \tag{1368}
$$
若 $v_i\ne0$，则 $\ell_0^i$ 有理，故 $ai/b\in\mathbb Z$。横向反演给
$$
        Q=\sum_{j>1-a} h_j P^{j/a}
                           +\text{横次数至多 }1-a\text{ 的项}.
$$
若 $h_j\ne0$，则 $bj/a\in\mathbb Z$。所有显式幂都取
$$
         P^\alpha=X^{a\alpha}Y^{b\alpha}
                \big(P/(X^aY^b)\big)^\alpha .
$$
最后的括号在 $(X^{-1},Y^{-1})=(0,0)$ 的常数项为一，可以逐项使用二项式展开。

## G1368b　换序限度

这里比较的是两种有限截断之差。横向截断的余项等于 $Q$ 减去有限和，因而在同一个双变量 Laurent 展开中没有横指数大于 $1-a$ 的项；纵向同理。该判定可以先在一个变量的 Laurent 域中进行，再对系数在另一变量无穷展开。显式幂的尾项坐标分别有上界。没有交换两条任意无穷级数的求和次序。
