# 沿二次方程的两根取迹

## G1391a　一般公式

统一用 $s$ 表示 $t$ 或 $s$。设
$$
       J_{s,w}(P,Q)=\lambda(a s^4+b s^3+c s^2)
$$
其中 $a,b,c$ 在第一种图为 $1,0,0$，其余为 $w,\beta,\Delta$。取超越的 $v$，记 $Q(s,w)=v$ 的两根为 $s_1,s_2$。则
$$
 \begin{aligned}
       S(w,v)&=P(s_1,w)+P(s_2,w)=S_0(w)+v S_1(w),\\
       S_1&=2d_2/G-3d_3 F/G^2 .
 \end{aligned}
$$
这由 $s_1+s_2=-F/G,\ s_1s_2=(E-v)/G$ 展开。又因
$$
 \frac{d P(s_i,w)}{dw}=-\frac{J_{s,w}(P,Q)(s_i,w)}{Q_s(s_i,w)},
               \qquad Q_s(s_i,w)=G(s_i-s_{3-i}),
$$
相加并比较 $v$ 得
$$
 \begin{aligned}
 S_1'/\lambda&=2a F/G^3-b/G^2,\\
 S_0'/\lambda&=a F^3/G^4-2aFE/G^3-bF^2/G^3+b E/G^2+cF/G^2 .
 \end{aligned}                                                \tag{1391}
$$
整个运算在 $\mathbb C(w,v)$ 及其二次扩张中进行，分母零点留待有理函数恒等式处理。

## G1391b　为什么要取两个系数

一次系数给 $F$ 的形状。常数系数则必须为有理函数的导数，它将给出额外的线性相容条件。两者都是从原雅可比恒等式抽取的必要条件。即使二者都成立也不意味着存在原映射。
