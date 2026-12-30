# 一次模型的全部有限导子阶

## G5045a　逐个比较同一第一坐标的共轭

现在取 [G4986](../shift-relations-20261230/compstatement79.md) 的一次模型。记 $f=V^\circ,\ g=U^\circ,\ n=4N,\ l=4M=6N-2$，其中 $N=2q+1,\ M=3q+1,\ d=3N,\ q\ge2$。取 $t=b$ 为临界线参数。令 $C(t)$ 为 G5037 的导子多项式，取 $\gamma$ 关于第二坐标首一。由 [G4972](../shift-relations-20261230/primitive79.md)，在一般 $t$ 有
$$
      C(t)=\frac{\prod_{f(v)=f(t),\ v\ne t}(g(t)-g(v))}{f'(t)} .
$$
在 [G4971](../shift-relations-20261230/stationary79.md) 的 $s$ 参数下，$f$ 是 $s^{-n}$ 的常数倍，故所有 $v$ 由 $s\mapsto\zeta s,\ \zeta^n=1$ 给出。下文无穷次数按 $s$ 的首指数取负，允许为负整数。

## G5045b　分成两组

$\gcd(n,l)=4$，故 $n-4$ 个差的次数为 $l$。另外三个非平凡四次单位根保持 $H(-cs^{-4},0)$ 不变，最早不同的项恰是 $s^{n-3}$，因为 $n-3$ 与四互素。因此
$$
 \begin{aligned}
      \deg C&=(n-4)l-3(n-3)-(n-1)\\
             &=24N^2-48N+18=96q^2-6 .
 \end{aligned}
$$
它是所有有限分析支的导子阶之和，等于有限点的正规化余长之和的两倍。下文记该余长之和为 $\delta=48q^2-3$。
