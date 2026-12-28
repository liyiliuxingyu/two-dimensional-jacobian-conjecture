# 一个五次和二次的等价系统

## G286a　给出系统

设 $r\ge1,\ p=5r+2,\ q=2r+1$。取复数 $a,b,\gamma$，要求 $ab\gamma\ne0$，允许 $a=b$。记
$$
     \pi=ab,\qquad \sigma=a+b,\qquad \kappa=\gamma\pi .
$$
未知量为一元多项式 $X_0,\ldots,X_4,Q,E$，按 $L,w$ 写成
$$
 \begin{gathered}
         X=\sum_{i=0}^4 L^i X_i(w)+L^5 w^2,\qquad
                   Y=Q(w)+L E(w)+L^2 w,\\
         \deg X_0=p,\qquad \deg Q=q,\qquad
         \deg X_i\le p-ri,\qquad\deg E\le r+1,\qquad
                          E(0)=\kappa .                     \tag{286}
 \end{gathered}
$$
要求
$$
 \begin{aligned}
       X_LY_w-X_wY_L&=D_a D_b,\\
       D_c&=L^3w+\kappa L^2+cL-1/\gamma .                   \tag{286a}
 \end{aligned}
$$
在前述归约下，存在归一顶点参数 $(A,B)=(15,6)$ 的矩形反例，等价于某个正整数 $r$ 上 (286)–(286a) 有解。先证必要性。下一章的充分方向独立于前述边界理论。

## G286b　从二次曲面回到仿射直线

用 [G285](surface19.md) 的变量，置
$$
 \begin{aligned}
       L&=1/R,\qquad
       w=R^2(\theta-\sigma)+R^3/\gamma-\kappa R ,\\
       \theta&=L^2w+\kappa L+\sigma-1/(\gamma L),\qquad
                       T=L h_2(\theta) .                    \tag{286b}
 \end{aligned}
$$
先在 $x=0$ 核查。由原始变量有
$$
 \begin{aligned}
       R&=\gamma^2/x+\gamma\sigma+\pi x
                    -2\gamma x^2y-\sigma x^3y+x^5 y^2,\\
       w&=R^2(\pi x/\gamma-x^2y-\sigma x^3 y/\gamma+x^5 y^2/\gamma)
                       -\kappa R .
 \end{aligned}
$$
因此 $L$ 在此有单零，$w$ 的负次恰消去，$w(0,y)=\gamma^2\sigma\pi-\gamma^4 y$。将 G285c 的 $U,V$ 按 (286b) 表示为 $X,Y$，本来只有 $L$ 可能有负幂。最低负幂的系数不可能在这个一次函数上恒零，故两者都是多项式。由 G248a 及首边终点 $(0,1)$，原线上的次数为 $p,q$，因此 $X_0,Q$ 的次数恰如 (286)。

## G286c　支撑和行列式

给 $L,w$ 权 $r,1$，这使 (286b) 的 $\theta$ 权为 $q$、$T$ 权为 $p$。故 $X,Y$ 权次数至多 $p,q$。项 $R^k\theta^j$ 的最高 $L$ 次是 $2j-k$，首系数 $w^j$。在 $P$ 中若 $2j-k\ge5$，则 $j\ge3$，且 $qj-rk=r(2j-k)+j>p$，矛盾。故 $X$ 的最高 $L$ 次只由 $T$ 贡献，是 $L^5w^2$。在 G285c 的 $Q(R,\theta)$ 中若 $2j-k\ge2$，同理只有 $j=1,k=0$，系数为一，得 $L^2w$。本章单变量 $Q(w)$ 专指 $Y$ 的 $L$ 常数项。由 (286b) 的 $w=-\kappa R+O(R^2)$，$Y$ 在 $R=0$ 无负幂迫使 $E(0)=\kappa$。

最后 $d\theta\wedge dR=dL\wedge dw$，所以
$$
          dX\wedge dY=L^2 h_2(\theta)\,dL\wedge dw .
$$
又 $L(\theta-b)=D_a,\ L(\theta-a)=D_b$，得到 (286a)。
