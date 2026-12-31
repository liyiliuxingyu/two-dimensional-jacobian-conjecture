# 从混合系数全为常数的情形开始

## G5968a　独立的复合方程

取复多项式 $B,Q,R,S$，次数依次为 $q,m,d,e$。设
$$
     m>q\ge3,\quad 1\le 2e\le d,\quad e>0,\qquad
                         N=md,\quad \gcd(q,N)=1 .
$$
本节将直接证明不存在次数为 $q,N$ 的两个多项式 $t=t(u),Y=Y(u)$ 满足
$$
                    B(Y(u))=F(t(u)),\qquad F=Q(R)+S .
$$
这里的 $B$ 是单变量多项式，未指定临界点种类。证明只用复数上的局部分歧与多项式代数，不预设两个复合的分类定理。

## G5968b　为何正好补足一个缺口

在 [G5967](../triangle-families-20261231/scope91.md) 的本原多项式参数曲线上，取低、高坐标分别为 $X,Y$，次数为 $qd,md$。若坐标环中有次数 $q$ 的 $t$ 且 $d>1$，由 [G5876](../cubic-minors-20261231/leastdegree90.md)、[G5877](../cubic-minors-20261231/baseverify90.md) 有 $\gcd(q,N)=1$，并可取
$$
          X=R(t),\qquad K(X,Y)=S(t),\qquad 1\le e<d,\ e\mid d .
$$
按 [G5964](../triangle-families-20261231/tiltweight91.md) 共用坐标归一后，若所有混合系数为常数，则 $K(x,z)=B(z)-Q(x)$。上述方程正是这种情况。特别这里还允许 $e=1$。关于更一般的 $K$，需另用临界环等方法，不能先拆成两个单变量函数。
