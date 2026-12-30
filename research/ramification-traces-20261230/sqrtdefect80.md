# 平方根项在哪里第一次露出

## G5083a　把线性部分精确提出

仍取 $z\ge2j-1$。设一个 Laurent 级数 $Q(T)$ 的最高次为 $s$，首系数归一为一。记
$$
           \theta=N-t=5j/2-1,\qquad 0<\theta<s .
$$
在 $X$ 不定时，用无穷首项的符号选取开根。因为 $V=AB^2(1-X/B)^2+F$，令 $T_X=(V/a)^{1/N}$，有
$$
 \begin{aligned}
 T_X^s={}&D_0(w)(1-X/B)
       +\frac{F}{2aD_0(w)}(1-X/B)^{-1}+\cdots ,\\
      &D_0(w)=\sqrt{AB^2/a}\sim w^s .
 \end{aligned}
$$
此处 $D_0(w)$ 为局部 Laurent 级数。省略项在每个 $X^i$ 的系数上次数至多 $s-2\theta-iz$。因第一项精确为一次式，$i\ge2$ 时必须看第二项，其在 $w^{s-\theta-iz}$ 处的系数为 $F_t\beta^{-i}/(2a)$。

## G5083b　较低整数幂的作用

写 $Q=T^s+\sum_{k\ge1}d_k T^{s-k}$。取 $1\le k\le\theta$ 满足 $d_k\ne0$ 的最小下标。若没有，取 $k=\theta,\ d_k=0$。令 $\alpha=(s-k)/s\in(0,1)$。对 $i\ge2$，$Q(T_X)$ 的 $X^i$ 系数次数至多 $s-k-iz$，该次系数乘 $\beta^i$ 后为
$$
           C_i=\mathbf1_{k=\theta}\,F_t/(2a)
                                    +d_k(-1)^i\binom{\alpha}{i}.
$$
只有这一项较低整数幂可能在该次抵消。
