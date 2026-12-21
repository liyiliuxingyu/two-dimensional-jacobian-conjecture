# 同时改变方向和截距

## G1136a　从假想反例出发

若反例存在，沿 [G247b](../rulings-20261219/rectangle18.md) 取矩形归约。记两坐标为 $P(X,Y),Q(X,Y)$，按总次数递增排列，雅可比为 $K\ne0$。选互素正整数 $A>B$ 和正整数 $a,b$ 使
$$
 \begin{gathered}
     R=A+B,\qquad \delta=A-B,\qquad
     (a,b)=g(A,B),\quad n=gR,\qquad m=g'R,\\
     g'>g,\qquad g\nmid g',\qquad
     P_n=X^aY^b,\quad Q_m=h_m X^{g'A}Y^{g'B}.
 \end{gathered}                                                \tag{1136}
$$
矩形性指每个坐标的两个次数分别不超过其所给顶点坐标。$g,g'$ 未要求互素。通过平移 $X,Y$，可使 $P$ 的 $n-1$ 次齐次部分为零，因为只有 $X^{a-1}Y^b,X^aY^{b-1}$ 两项要调整。

## G1136b　行列式为一的直线坐标

取 $s\in\mathbb C^*$，截距参数 $t\in\mathbb C$，纵坐标 $v$，置
$$
   X=s^B\left(v+\frac B R s^\delta t\right),\qquad
   Y=s^{-A}\left(v-\frac A R s^\delta t\right).              \tag{1136a}
$$
$(X,Y)$ 对 $(t,v)$ 的雅可比为一，方向的横纵比为 $s^R$。写 $U=P(X,Y),\ V=Q(X,Y)$。因 $aB=bA$，$U$ 首一中心化。最高纵次数分别为 $n,m$，首系数不随 $s,t$ 变，$J_{t,v}(U,V)=K$。
