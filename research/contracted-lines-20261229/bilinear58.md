# 四个顶点的双一次方程

## G3266a　方程与退化情况

继续取 $P,Q$ 为任意复平面 Keller 对。研究同次 $n\ge2$、无共同射影零点的四个齐次式所给的方程
$$
       \Phi=A+P B+Q C+P Q D=0 .                             \tag{3266}
$$
设有射影根 $(U:V)$，其中 $U,V$ 是互素多项式，$w=U/V$。根非常值，因为 $1,P,Q,PQ$ 线性无关。若 $D=0$，用 [G3176](../projection-gap-20261228/familytheorem57.md)。以下设 $D\ne0$，置
$$
            b=B/D,\quad c=C/D,\quad H=bc-A/D .
$$
式中三个商是参数直线上的有理函数。原方程给
$$
                         (P+c(w))(Q+b(w))=H(w).
$$
若 $H$ 恒零，则 $P=-c(w)$ 或 $Q=-b(w)$，由 G3176 或 G3265a，$w\in K$。这种情况确实可能有高次方程的根，例如 $(P\xi+\eta)(Q\xi+\eta)=0$。

## G3266b　只留两个变动比值

设 $H\ne0$。若 $b=\lambda$ 为常数，取 $\widetilde Q=Q+\lambda$。原式为
$$
                    (A-\lambda C)+\widetilde Q C+
                                      P\widetilde Q D=0 .
$$
三个齐次式仍无共同零点，用 G3192 取 $u=1$ 排除。同理排除 $c$ 为常数。下文 $b,c$ 都非常值，不假定 $A,B,C,D$ 线性无关。本组推导独立于一般有符号三角形的分类。
