# 非零平移下的一次分量

## G2443a　先固定什么数据

沿用 [G317](../contact-20261220/cover20.md) 的两图系统及 [G2369](../far-orbits-20261227/units52.md) 的归一化。始终固定正整数 $d,n,i,j$，记
$$
 \begin{gathered}
       i+j=n+1,\qquad m=dn+2,\qquad N=m+d,\\
       a=mi,\quad b=mj-1,\quad K=a+b=Nn+1,\\
       p=ar+i,\qquad q=br+j,\qquad (p,q)=1 .
 \end{gathered}
$$
只考虑足够大的 $r$，阈值可依赖固定数据。置 $z=\mu L/w^r$，两个目标写成
$$
     X=w^p\sum_{l\ge0}w^{-l} A_l(z),\qquad
     Y=w^q\sum_{l\ge0}w^{-l} B_l(z)
$$
并把 $A_0=A,B_0=B$ 称为首式。此处已对两个目标各自选单位，$A(0)=B(0)=[z^a]A=1$，$K_0=\mathbb Q(\text{首式的全部系数})$。不再给归一化的 $X,Y$ 加波浪号。

## G2443b　未被前卷排除的对象

由 [G2396](../far-orbits-20261227/large52.md)，若 $\mathcal E$ 上仍有一个预先固定的次数界内的普通分量，则只有一条且次数为一，满足
$$
                  w=ct+b_0,\qquad b_0\ne0 .
$$
取该分量在无穷处的标号 $x\ne0$，有 $A(x)=c^{-p},\ B(x)=c^{-q}$。以下给定首式、$x$ 和 $b_0$，问其余数据有多少种。此处 $c$ 已由 $x$ 确定，因为 $p,q$ 互素。
