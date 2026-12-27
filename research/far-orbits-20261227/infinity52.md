# 无穷远的相容式必有非零首项

## G2381a　再去同一分量的无穷处

仍反设 G2379 的相容式在某一分量恒成立。取该分量 $z=\infty$ 上方一点。因 $A^b/B^a$ 在那里趋于有限非零值，$y$ 也趋于有限非零值。由 $\deg C,\deg U<a$ 和 $\deg D,\deg V<b$，有
$$
  \frac{Z}{zy}\longrightarrow\frac1i,\qquad
     \frac{b_*}{y}-\frac{c_0}p\longrightarrow-\frac a{pi},\qquad
     \frac{b_*}{y}-\frac{d_0}q\longrightarrow-\frac b{qi} .
$$
第一式用 $z\Delta/(AB)\to aq-bp=i$，后两式用 G2379a 的线性方程。由 G2380 的两个系数，配方得
$$
 \begin{aligned}
   \frac{E_X}{Ay^2}&\longrightarrow
                    \frac{a}{2i^2}(1-a/p),\\
   \frac{E_Y}{By^2}&\longrightarrow
             \frac{b}{2i^2}(1-b/q)-\frac{q-1}{2p^2q}.
 \end{aligned}
$$
例如第一式来自 $\binom p2 a^2/(p i)^2-a(a-1)/(2i^2)$。项 $C'Z/(Ay^2)$ 与 $U/(Ay^2)$ 均趋于零。

## G2381b　与单根条件冲突

因此
$$
       \frac{z\mathcal L}{AB y^2}\longrightarrow
             \frac{ab}{2ipq}-\frac{a(q-1)}{2p^2q}
                       =\frac{a(a-i)}{2ip^2}\ne0 ,
$$
因为 $a=mi>i$。矛盾。故对**任意**复数 $\lambda$，(2379a) 都不可能在 G2378b 的任一不可约分量上恒成立。该结论在第一层方向固定后只用第二层的次数和常数项，不要求辅助曲线的分量数为一。
