# 将公共正多边形投影到一个小群

## G1851a　整除与互不相交

反设 $C_0=z\mu_R$。取
$$
          e=\gcd(R,g),\quad H=R/e,\quad
              w=D/(gH),\qquad X=(a/z)^{gH},\quad Y=(b/z)^{gH}.
$$
这里 $gH=\operatorname{lcm}(g,R)$ 整除 $D$。故 $w$ 为奇数，$X^w=Y^w=1$。又 $X,Y$ 均不等于一。事实上 $X=1$ 等价于 $a/z\in\mu_g\mu_R$，从而 $a\mu_g$ 与 $z\mu_R$ 相交，违反不交并。对 $Y$ 同理。特别 $w>1$。

## G1851b　第一个有用的频率

在 (1850) 取 $n=R$，这是允许的，因为 $R<s$。若 $R\nmid n-gu$ 则 $S_{n-gu}=0$，否则 $S_{n-gu}=R z^{n-gu}$。所以只剩 $u=Hj,\ 1\le j<w$。除去 $Rz^R/(gH)$ 得
$$
       f(X)=f(Y),\quad f(Z)=\sum_{j=1}^{w-1}
         Z^j\left(\frac1j+\frac1{w-j+x}\right),\quad
                     x=R/(gH)>0 .                            \tag{1851}
$$
整数部分的频率选为 $R$ 的目的在于得到第二个分母中严格为正的平移。若写成零，这个函数会在共轭根上取相同值。
