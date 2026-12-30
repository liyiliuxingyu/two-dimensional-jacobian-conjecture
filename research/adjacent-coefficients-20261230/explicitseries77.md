# 近似平方根的底式

## G4820a　先展开参数

用 $s=1-x$，$\mathcal L$ 仍取 $H=L,\ m=M$。有
$$
       T_4(W^2)=s^{-4}\mathcal L\big((s-\mu x^D/q)^4\big).
$$
故其 $\mu^j$ 系数，$0\le j\le\min(4,J)$，为
$$
    (-1)^j\binom4j \sum_{i=0}^{4-j}
      (-1)^i\binom{4-j}i\, q^i\Delta^i\lambda_{jD}\,
                \frac{x^{jD+i}}{(q s)^{j+i}} .
$$
这是 G4814 展开式对 $r=4-j,\ A=x^{jD}$ 的应用。若 $j>J$，相应项全部超出截断。对固定的 $i,j$，乘子极限为
$$
                  q^i\Delta^i\lambda_{jD}\longrightarrow
                         \frac{4i!}{(4-jd)^{i+1}} .
$$
因 $jd\le2$，分母始终离零有正距离。

## G4820b　偏离一的各项

当 $j=i=0$，上述项恰为一。其余项的 $n=j+i$ 均为正。取 $T_4(W^2)-1$ 的任意固定次幂时，每个乘积仍是常数乘 $\mu^j x^{jD+i}/(q s)^n$，其中 $j,i$ 已为总和，$n=j+i$ 至少等于幂次。

不同乘积的 $x$ 次数可以碰巧相同。保留全部乘积分别求极限并相加，因而不用选择下降量的表示。
