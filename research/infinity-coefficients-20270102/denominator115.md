# 不同横次不能替换彼此的极点

## G7835a　按横次分别检验

沿 [G7828](simplerow115.md) 的记号，换元后的一次列为 $hA(\sigma),hB(\sigma)$，二次列为 $h^2U(\sigma),h^2V(\sigma)$。如果结果为多项式，则下列四个有理函数都是多项式，
$$
  \frac{A(\sigma)^2}{\sigma'},\qquad
  \frac{B(\sigma)^2}{\sigma'},\qquad
  \frac{U(\sigma)}{\sigma'},\qquad
  \frac{V(\sigma)}{\sigma'}.
$$
每一个分母都只依赖已证为多项式的 $\sigma$。不同 $X$ 次的系数之间不发生抵消。

## G7835b　共同零点使一次行消失

若 $\sigma'(\alpha)=0$，令 $\beta=\sigma(\alpha)$。上节每个分子都在 $\alpha$ 为零，故
$$
                 A(\beta)=B(\beta)=U(\beta)=V(\beta)=0 .
$$
由 [G7828](simplerow115.md) 得 $J_1(\beta)=0$，与 $J_1=\lambda\ne0$ 冲突。于是 $\sigma'$ 是非零常数。因 $\sigma=s+O(s^2)$，得到 $\sigma=s$，再由 $h(0)=1,\ h^2=1$ 得 $h=1$。

检验高于二次的各列没有必要。这也说明 [G7827](boundary115.md) 的三次例子不能把满足本章假设的一对多项式送到另一对多项式。
