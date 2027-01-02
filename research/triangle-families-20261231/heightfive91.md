# 五次高度的四个系数

## G5897a　这里无需不同斜率

在 G5888 的族中取 $m=5$，写
$$
       P=w x^3+d x^2+k x+q,\qquad Q=x^5+t x^3+v x^2 .
$$
以下将证明整个二参数族中有多项式参数的成员至多两条，连斜率相同者也一起计数。按 [G5878](../cubic-minors-20261231/pencil90.md)，每个本原参数必有次数 $(3,5)$。由 G5888 可写
$$
      x=u^3-3au+A,\qquad y=L u+H(u^2-2a),
             \qquad H=x+g,\quad L=w x+B .
$$
其中 $L$ 的一次系数由 $P$ 的三次项确定，允许为零。置 $W=x-A$。

## G5897b　把两个最高的条件先用掉

由 [G5694](../outer-parity-20261231/tracenorm88.md)，记 $Q_i=Q+\alpha_i x+\beta_i$，有
$$
 \begin{aligned}
         P&=a L^2+W L H+a^2H^2,\\
         Q_i&=W L^3+6a^2L^2H+3aWLH^2+(W^2-2a^3)H^3 .
 \end{aligned}
$$
由 $Q_i$ 的四次项和 $P$ 的二次项，
$$
       A=(w^3+3aw+3g)/2,\qquad B=d-aw^2-a^2+w(A-g).
$$
因此固定 $w,d$ 后，只须分析 $(a,g)$ 到 $(t,k,v,q)$ 的多项式映射。不同成员必须来自不同的 $(a,g)$。下面不给 $w,d$ 任何一般位置限制。
