# 在形式无穷点比较常数系数

## G843a　作为独立的代数问题

用 G842 的下降及 $fw=v+H$ 写
$$
 \begin{aligned}
       U&=A(f,T)+a v,\qquad V=B(f,T)+vD(f,T),\\
       D&=C(T)+b f,\qquad \deg C\le r,\quad a,b\in\mathbb C .
 \end{aligned}                                               \tag{843}
$$
$A,B$ 都是 $f,T$ 多项式，分别关于 $T$ 首一且次数为 $q,p$。又 $\deg_T A_f\le q-r$，因为偶数下降项满足 $a'+rb'\le q$，而平移引入的额外项仅含 $f$。用 $df\wedge dv=-f^3 dX\wedge dw$ 和 (842)，在 $f,v$ 及 $f,T$ 两种次序中分别得到
$$
           J_{f,v}=c f^{-6}(v+H)^3,\qquad
           J_{f,T}=c(v+H)^3/(2v),\qquad c\ne0 .             \tag{843a}
$$
本章到 G846 只假定 (842)、(843)、(843a) 和上述次数界。

## G843b　两个根之间的符号

在 $\mathbb C(f)((v^{-1}))$ 中取 $Y=U^{1/(2q)}$，首项为 $v/f^3$。于是可按 $Y^{-1}$ 展开 $V$，系数在 $\mathbb C(f)$ 中。固定 $Y$ 对 $f$ 求导就是 $-J_{f,v}/U_v$，关于 $v$ 的最高次为 $4-2q$。所以
$$
             V=\sum_{j=5-2q}^{2p} d_j Y^j+O(v^{4-2q}),
                            \qquad d_j\in\mathbb C .          \tag{843b}
$$
这里和下文的大 $O$ 只指形式级数的最高次数界。令 $P(u)=\sum_{j\in2\mathbb Z}d_j u^{j/(2q)}$，其首项是 $u^{p/q}$。处理奇数 $j$ 时须记住 $Y$ 在 $v\mapsto-v$ 下的首符号会变，不能将整个级数直接当成 $U^{1/q}$ 的级数。
