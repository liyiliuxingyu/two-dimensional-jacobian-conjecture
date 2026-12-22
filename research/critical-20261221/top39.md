# 把全部逃逸射线相乘

## G1244a　有限个常数决定最高横项

令 $\psi(t)=\sum_{j>1-a}h_jt^j$，$G=\{\epsilon:\epsilon^a=1,\ \psi(\epsilon t)=\psi(t)\}$，$h=|G|$。取
$$
 \begin{gathered}
        L=h(a-b)/a,\qquad
        n_\epsilon=\deg_t(\psi(t)-\psi(\epsilon t))\quad
                                         (\epsilon^a=1,\ \epsilon\notin G),\\
              N=h(1-a)+\sum_{\epsilon\notin G} n_\epsilon ,
                    \qquad m=bN/a ,
 \end{gathered}
$$
其中次数可为负，求和只取 $a$ 次单位根。由 G1234b，$h$ 是 $a/\gcd(a,b)$ 的倍数，所以 $L$ 是正整数。

将 $u=P(X,Y)=t^a,\ v=Q(X,Y)$ 代入 (1243)，按 $t$ 展开，$X$ 取 (1234) 的分支。不在 $G$ 的因子贡献 $n_\epsilon$ 次的常数首项。在 $G$ 的各项取 $1-a$ 次项相乘，除非零常数外为
$$
       \prod_{\epsilon\in G}
         \big(Y^{(a-b)/a}-\epsilon S^{(a-b)/a}\big)
                         =Y^L-S^L .
$$
使用 $t\sim XY^{b/a}$，故这一多项式的横次数为 $N$，首系数为
$$
      [X^N]H(S,P,Q)=C\,Y^m(Y^L-S^L),\qquad C\ne0 .          \tag{1244}
$$
特别 $N,m$ 是非负整数。

## G1244b　与局部判据对照

G1239b 的例外非恒等射线恰为 $\lambda^L=1,\lambda\ne1$。因为允许的 $\epsilon$ 恰为 $G$，而 $\epsilon\lambda^{(a-b)/a}=1$ 等价于所选分数幂的倒数属于 $G$。每条这样的射线只给 (1244) 一个简单因子，$S=Y$ 的因子已经由对角用去。
