# 重算大中心的三次换底

## G7008a　只继承归约和首面

沿 [G6847](../rotating-centers-20270101/nextrotation102.md) 的假设，若不可逆，记归约后的对为 $U,V$，矩形顶点 $p(A,B),q(A,B)$，$p,q>1$ 互素，$e>1$ 为仿射对称的阶，$e\mid p,\ qB\equiv1\bmod e$。由 [G6994](../conjugate-differences-20270101/rotationplusfour104.md) 已有 $B\ge2e+4$。本卷先独立检查等号时 [G7006](../conjugate-differences-20270101/largefour104.md) 留下的简单轨道。

此行 $e\ge7$，$e\equiv1\bmod3$，$t=B/3$，分离面纵次数 $B$，非零方向组成一条简单轨道，零方向重数 $J=e+4$。由 [G7002](../conjugate-differences-20270101/uniquefour104.md) 和 [G7003](../conjugate-differences-20270101/firstbreakfour104.md)，唯一高重根已平移到零，$\beta$ 只有零处极点，$H=U(x,\beta)=H_\infty+\alpha x^{-k}$，$\alpha\ne0$，$k>0$。记 $S=p+q,\ \theta=k/p$。

## G7008b　顶点和面积

由 $A=tB-t$，$A/B=(B-1)/3$，故取
$$
          x=w^{-3},\qquad y=\beta(w^{-3})+w^{B-1}z .
$$
由 [G6856](../simple-directions-20270101/cornercriterion103.md) 得到多项式 $P,Q$，关于 $z$ 的最高系数均为非零常数。若先把原面积常数归一为一，则
$$
      dP\wedge dQ=-3 w^{B-5}dw\wedge dz ,
           \qquad P(w,0)=H_\infty+\alpha w^{3k},\quad Q(w,0)=0 .
$$
记 $R=Q/z$，由中心面积可知 $R(w,0)$ 是 $w^{2e-3k}$ 的非零常数倍。这里 $B-5=2e-1$，不可误取为 $B-3$。
