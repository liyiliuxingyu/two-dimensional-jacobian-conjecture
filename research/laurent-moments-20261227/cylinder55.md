# 从有限搭配到完整柱面

## G2757a　标准化及坐标变化

选择 G2741 的第三种情形，用一次目标变换归一 $H=z$，把常数吸收到 $F,\gamma$。在本节重设 $p,q,a$，
$$
 \begin{gathered}
   A=qa,\qquad d=pa,\qquad \gcd(p,q)=1,\quad p\ge1,\quad q\ge2,\\
   F=R^q,\quad B=R^p,\quad r=\deg R\ge1,\quad N=pr,\qquad
       U=z+X^{-qa} R(z)^q .
 \end{gathered}
$$
选用 (2744) 的特解 $V$，其他解只差一个目标剪切。整个源空间为 $X\in\mathbb C^*,\ z\in\mathbb C$。先令 $x=X^a$，在 $R(z)\ne0$ 的开集引入
$$
                    t=R(z)/x,\qquad S=U=z+t^q .
$$
于是 $(S,t)$ 是 $(x,z)$ 的双有理坐标。原来的 $a$ 次开根在此步保留为单独一层。

## G2757b　固定首目标的外积

因为 $x=R(z)/t$，有
$$
  dU\wedge dV=\frac{\gamma}{a}x^p\,d\log x\wedge dz
          =\frac{\gamma}{a} t^{-p-1} B(S-t^q)\,dS\wedge dt .
$$
由 (2744) 可知 $V$ 属于 $\mathbb C(S,t)$ 且在 $t\mapsto\zeta t,\ \zeta^q=1$ 下乘 $\zeta^{-p}$。因此固定 $S$ 的积分常数由这个非平凡特征唯一确定。
