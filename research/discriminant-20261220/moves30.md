# 两种可逆的坐标变换

## G623a　带参数的坐标环

返回 G611–619 的几何假设，仍允许任意多个节点线，但取消 $C=1$。本章将把次数降到一或零。为区别原来的 $w,Y$，以 $W,Q$ 表示每一步新用的有理坐标。以 $b'$ 表示常数，与 (611) 的次数 $b$ 无关。取首一 $a$ 次多项式 $D$。置
$$
 \begin{gathered}
 f=WQ^2-b'Q,\qquad S=QD(f),\qquad u=D(f)/S=1/Q,\\
 \qquad
 \mathcal R(b',D)=\mathbb C[W,WQ,f,S]\subset\mathbb C[W,Q].
 \end{gathered}
                                                               \tag{623}
$$
其中 $W=fu^2+b'u$。可分别倒置 $S$ 或 $W$，得到 $\mathbb C[S,S^{-1},f]$ 或 $\mathbb C[W,W^{-1},Q]$。例如 $WQ=fu+b'$。两对坐标的外积关系是
$$
             dW\wedge dQ=-D(f)S^{-2}dS\wedge df .              \tag{623a}
$$
使用 $D$ 时只要求次数为 $a$，中途允许常数项为零。

从 G615 开始时取 $b'=0,\ W=y,\ Q=x,\ f=z=x^2y$ 和原来的 $D$。此时 $\mathcal R(0,D)$ 就是 $\mathcal O(\mathcal Z)$。先由 (614a) 看出四个生成元均正则。倒置 $D(f)$ 后 $x=S/D(f)$，给出平面中相应的开集。倒置 $f$ 后 $u=WQ/f$ 在环中，给出 (615a) 倒置 $z$ 的开集。这两块覆盖两边，因为 $D(0)\ne0$。两边相同也说明这是一个包含全部特殊点的计算。

## G623b　固定 $S$

给定多项式 $P$ 满足 $P(0)=0$，换成
$$
 f_1=f+P(S),\quad b'_1=b'-D(0)P'(0),\quad
 u_1=D(f_1)/S,\quad W_1=f_1u_1^2+b'_1u_1,\quad Q_1=1/u_1 .
                                                               \tag{623b}
$$
则 $\mathcal R(b'_1,D)$ 在原函数域中仍是同一个环。写 $P=S p(S)$，$\pi=u_1-u\in\mathbb C[f,S]$。显然 $f_1,S,W_1 Q_1=f_1u_1+b'_1$ 在原环。再展开
$$
 W_1-W=u\{D(f)p(S)-D(0)p(0)+2f\pi\}
                     +2D(f)p(S)\pi+f_1\pi^2+b'_1\pi .
$$
花括号属于 $(f,S)$，且 $uf=WQ-b',\ uS=D(f)$ 都在环中。反向用 $-P$ 即可。

## G623c　固定 $W$

对任意多项式 $R$，包括常数项，取
$$
 Q_1=Q-R(W),\quad f_1=WQ_1^2-b'Q_1,\quad
 D_1(t)=D(t+b'R(0)),\qquad S_1=Q_1D_1(f_1).                  \tag{623c}
$$
这次 $b'$ 不变。前三个生成元显然在环中，而
$$
 f_1+b'R(0)-f=-2(WQ-b')R(W)+W R(W)^2+b'(R(0)-R(W)).
$$
乘以 $Q$ 后仍在环中，故 $Q(D_1(f_1)-D(f))$ 在原环。由此 $S_1$ 在环中。反向取 $-R$。这里的平移量不能直接省略，否则常数项可能改变分母消去条件。
