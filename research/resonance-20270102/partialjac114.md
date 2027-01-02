# 一个目标进入第三图即可带入另一个

## G7791a　保证两条限制都非常值的支撑条件

设 [G7790](basecoefficient114.md) 中 $F\in\mathbb C[P,t]$ 满足
$$
            P^i t^j\ \text{出现}\quad\Longrightarrow\quad i+a_0j\le u,
                       \qquad [P^u]F=c\ne0 .
$$
因 $a_0>0$，$P^u$ 的系数是常数。在 $t=0$ 的限制为 $u$ 次多项式。在第二图的 $z=0$，代入 $P=C q^3-dq^2+Bq,\ t=1/q$。$P^u$ 给出 $c C^u q^{3u}$。其他项的 $q$ 次至多 $3i-j<3u$，无法相消。

## G7791b　第二次应用极部引理

由 [G7790](basecoefficient114.md)，$G\in\mathbb C[z,q]$。代入 $z=C-dt+Bt^2-Pt^3$ 得 $G\in\mathbb C[P,t,t^{-1}]$。用 [G7788](branchscope114.md) 于 $t=0$，因 $F(P,0)$ 非常值且第三图雅可比正则，推出 $G\in\mathbb C[P,t]$。

同样的证明允许交换两目标，并把 $u$ 改成相应的正次数。这里没有假定缺失除子只有一条，全程分别检查了 $z=0$ 与 $t=0$。
