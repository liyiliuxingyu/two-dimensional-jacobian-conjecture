# 一个不含变长循环的系数公式

## G4090a　把有理指数只降有限次

取 $A_0=A,\ A_1=B$，以 $i$ 为 $0$ 至 $5$ 中的层号。用 G4089 的 $z_3,z_4$，定义四行参数
$$
 \begin{array}{c|c|c|c}
       j&\lambda&r&v\\\hline
       0&1/\alpha&0&-1\\
       1&1&1&0\\
       3&z_3&0&0\\
       4&z_4&1&1
 \end{array}
$$
对每个 $j\le i$，枚举非负整数 $a,l'$ 满足 $a+2l'=i-j$。该行对应的项为
$$
     \lambda\binom{\alpha_j}{a+l'}\binom{a+l'}{l'}
              c^{l'} G^a\,\frac{A_r}{F^{v+a+l'}} .
$$
取和即得 $J_i$。第一行的因子 $F A/\alpha$ 是 $F^\alpha/(\alpha l)$，第四行的因子 $z_4 B/F$ 用了 $\alpha_4=\beta-1$。中间两行同样逐项来自 G4082，整次层已置零。

## G4090b　只算尾部

在 $[t^{n-k}]$ 上，最后两因子只需
$$
       \sum_{\nu=0}^a \binom a\nu u^\nu
          [t^{n-k-\nu}]\left(A_r/F^{v+a+l'}\right) .
$$
G4086 可从每行的 $n,n-1$ 两项递推，计算步数与 $h$ 无关。$v=-1$ 只出现在首行，本章实际计算 $i\ge1$ 时 $v+a+l'\ge0$。因此得到的是关于 $h,u$ 的有理函数恒等式。
