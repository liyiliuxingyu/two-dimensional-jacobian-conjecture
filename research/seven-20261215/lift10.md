# 从单一恒等式重新构造两个多项式

## G150　配方消元的逆向

取任意复多项式 $D,E$，仍用 [G149](completed10.md) 的 $d_i,e_i$ 表示它们的系数，未出现的系数记作零。假设 (149) 作为多项式恒等式成立，且
$$
\begin{gathered}
   e_0=\eta,\qquad e_1=0,\qquad d_0=-\eta^2/4,\qquad d_1=\delta,\\
   \delta d_2\ne0,\qquad \alpha=\delta d_2/3,\qquad \beta=-\eta d_2/3 .
\end{gathered}
$$
以下不加次数假设。要构造 [G147c](short10.md) 中的五个多项式，使四条系数方程与 G148 的正则条件全部成立。特别要检查消元后在 $w=0$ 有没有额外障碍。

**恢复 $C,B$。** 写 $C=C_2$，它的一次项系数取零，置
$$
   C=\eta+\sum_{i\ge2}\frac{3i-1}{2(i-1)}e_i w^i,\qquad
   B=\frac{D+CE-3E^2/4}{w}.
$$
第一式使 $2C+3wE'-2wC'-E=\eta$。第二式分子常数项为零，故 $B$ 为多项式，且
$$
   B(0)=\delta=\delta+\eta C'(0),\qquad
   B'(0)=d_2+2\eta e_2 .
$$
这里用到 $[w^2]C=5e_2/2$。

**恢复 $Q,P$。** 依次取
$$
\begin{aligned}
 Q'&=\frac{\delta-B-2CE'+2wB'+EC'}{3w},\\
 P'&=\frac{BE'+2CQ'-EB'-\beta}{2w}.
\end{aligned}
$$
第一式分子的常数项为零，一次项系数为 $B'(0)+\eta e_2$。因此 $Q'$ 为多项式，且 $Q'(0)=d_2/3+\eta e_2$。第二式分子的常数项为
$$
    2\eta(d_2/3+\eta e_2)-\eta(d_2+2\eta e_2)-\beta
               =-\eta d_2/3-\beta=0 .
$$
故 $P'$ 也是多项式。两者在特征零下均有多项式原函数，积分常数任取。至此 G147c 后三式已成立。

**核对首式。** 将构造出的 $P,Q,B,C,E$ 代入 G147b 的短式，令
$$
  \Delta(w)=BQ'-EP'-\alpha .
$$
其雅可比行列式与规定的 $wV^4+\eta V^3+\delta V^2+\beta V+\alpha$ 仅相差 $\Delta(w)$。按 G149a 置 $h=E/(2w)$，$v=V+h$，$d=D/w$，$A=Q-wh^2$。差项与 $V$ 无关，故在 $\mathbb C(w)$ 中比较 $v^2$ 及常数项得
$$
\begin{aligned}
 d-2wd'+3wA' &=\delta-3\eta h+6wh^2,\\
 dA'&=\alpha-\beta h+\delta h^2-\eta h^3+wh^4+\Delta(w).
\end{aligned}
$$
把第一式乘 $d$ 并代入第二式，(149) 的左端恰为 $3w^3\Delta(w)$。故 $\Delta=0$，没有除以 $D$ 或忽略它的任何零点。

这说明带上述低次条件的 (149) 足以恢复 G148 所用的全部方程。若存在这样的解，便能按 G148 构造二维多项式反例。此逆推没有给出恒等式的实际解，也没有断言任一假想反例均满足这组条件。
