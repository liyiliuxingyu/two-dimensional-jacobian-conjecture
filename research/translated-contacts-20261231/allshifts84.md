# 把所有非零平移放在一起

## G5336a　高度差的总次数

只取一条曲线，沿用 G5328 的 $n,g,h,R,K,P$。自比较去掉对角，仍按有序对计算。记所有保留分量上 $H$ 的次数之和为 $L$，在第一坐标无穷处取值零的局部次数之和为 $Z_\infty$。曲线仿射部分的总正规化余长记为 $\delta$。在有限处，$H=0$ 的总次数按不同参数对给两倍交数，按同参数点给 $2\delta_u+a_u-1$。故
$$
                     \boxed{L=2\delta+R+Z_\infty.}
$$
若 $n=1$，源是参数直线、曲线是图，所有数均为零。

## G5336b　对每个非零平移分配

对 $c\ne0$，令
$$
 \begin{aligned}
  M(c)&=\sum_{\substack{f(u)=f(v)\\y(u)-y(v)=c}}m_um_v,\\
  D(c)&=\sum_{\substack{f(u)=f(v)\\y(u)-y(v)=c}}
              (I^\dagger_{uv}-m_um_v)
       +\sum_{\substack{Q\text{ 在无穷}\\H(Q)=c}} q_Q .
 \end{aligned}
$$
$M(c)$ 计入的两点必不同。把每个 $H$ 的 $c$ 纤维按有限和无穷分开，得
$$
              M(c)+D(c)=L,\qquad D(c)\ge0 .
$$
零高度差需要不同的对角项，不能把 $c=0$ 直接代入。交换两个参数得 $D(c)=D(-c)$。除有限多个 $c$ 外，$D(c)=0$。
