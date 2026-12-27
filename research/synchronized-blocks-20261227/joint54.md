# 全部联合置换的一条等式

## G2577a　先调整各组原点

按 G2573 的生成树取新原点，使 $G\subseteq W^n\rtimes P$。以 $\varepsilon:P\to\mathbb Z/2$ 记奇偶性，交错群上恒零。定义
$$
          B=\langle(a_s,\varepsilon(\sigma_s)):1\le s\le t\rangle
                                    \le W\times \mathbb Z/2 .
$$
在 G2572 的全部抽象假设下，
$$
    \boxed{\quad G=\left\{(v,\sigma)\in W^n\rtimes P:
                 \left(\sum_i v_i,\varepsilon(\sigma)\right)\in B
                                 \right\} .\quad}             \tag{2577}
$$

## G2577b　核和余下的两个坐标

向量总和在复合下相加，故 $G$ 投到 $W\times P$ 的像由 $(a_s,\sigma_s)$ 生成。其交换子群是 $\{0\}\times A_n$，因为第一坐标交换，第二坐标满射，且 $[P,P]=A_n$。再取奇偶性后，像恰为 $B$，给出所需的总和和置换。

只要这两项已实现，就能用 G2576 的反向平移把位移向量调整为任何有同样总和的向量。得证。特别纯平移群由 $\mathcal A(W)$ 以及使总和遍历 $\{w:(w,0)\in B\}$ 所需的代表生成。若只记录各个 $a_s$ 而省略可能的其他闭路，即使正确计算了 $B$，也可能低估整个群。
