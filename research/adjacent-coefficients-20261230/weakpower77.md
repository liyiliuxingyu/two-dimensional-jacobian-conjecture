# 截断负幂的连续极限

## G4821a　黎曼和

取固定的 $j\le J,\ i\ge0,\ n=j+i\ge1$。对 $[0,R]$ 上连续函数 $\phi$ 有
$$
 \lim_{q\to\infty}\sum_{k=0}^M\phi(k/q)
       [x^k]\frac{x^{jD+i}}{(q s)^n}
       =\int_{jd}^R \phi(t)\frac{(t-jd)^{n-1}}{(n-1)!}\,dt .
$$
设 $a=jD+i$。$k<a$ 时系数为零，$k\ge a$ 时为
$$
           q^{-n}\binom{k-a+n-1}{n-1}
            =\frac1q\frac{((k-a)/q)^{n-1}}{(n-1)!}+O(q^{-2}) .
$$
后式在所需范围内一致，$n=1$ 时误差为零。由 $a/q\to jd$ 即得。$j=i=0$ 对应单独的测试值 $\phi(0)$。

## G4821b　便于乘法的形式记号

使用 $z$ 计总参数次数，$u^{-1}$ 计 $n$。按 G4820 将底式的各乘子换成极限，把 $\mu^j x^{jD+i}/(q s)^n$ 记成 $z^j u^{-n}$，乘法即普通形式乘法。至 $z^J$ 的结果写成
$$
 \frac1{u^4}\sum_{j=0}^{\min(4,J)} R_j(u) z^j,\qquad
 R_j=(-1)^j\binom4j\sum_{i=0}^{4-j}
     (-1)^i\binom{4-j}i\frac{4i!}{(4-jd)^{i+1}}u^{4-j-i}.
$$
实际测试时仍须保留每项下端 $jd$。
