# 多项式参数必处在三项共振的次数上

## G3188a　导数的真因子

在 (3187) 中记
$$
           S_0=A_0'(T)+P B_0'(T)+P^u Q C_0'(T).
$$
它是 (3184a) 中 $S$ 的非零常数倍，因为 $U$ 已是常数。由 G3185b，$S_0\mid B_0(T)$。对一元式定义 $W(F,G)=F'G-FG'$，置
$$
           E=W(A_0,C_0),\qquad W=W(B_0,C_0)\ne0 .
$$
消去 $Q$，并对 (3187) 与 $P$ 取雅可比，分别给
$$
 \begin{aligned}
    S_0 C_0(T)&= E(T)+P W(T),\\
       S_0[P,T]&=-\kappa P^u C_0(T) .
 \end{aligned}                                                \tag{3188}
$$
因此 $P,T$ 代数无关，第一式又表明 $S_0\notin\mathbb C(T)$。故
$$
           H=B_0(T)/S_0\in\mathbb C[x,y]\setminus\mathbb C,
                    \qquad \deg S_0<bd .
$$
这里 $d=\deg T$，所以 $b\ge1$。特别 $u=1$ 也已排除，因为此时 (3185) 使 $S_0$ 为常数。

## G3188b　最高次数必须三项相同

在 (3187) 比较
$$
                         nd,\quad p+bd,\quad up+q+cd .
$$
若只有两项达到最大值，这两项的一元次数不同。涉及 $A_0$ 时由 $b,c<n$，只涉及后两项时由 $up+q>p$。在 $T S_0$ 中，两项的最高齐次部分分别乘以对应的一元次数，不能再相消。即使其中一个次数为零，另一项也不会消失。故 $\deg S_0\ge(n-1)d$，与严格界矛盾。

因此三项相同。置 $i=n-b,\ j=n-c$，得
$$
             p=i d,\qquad up+q=j d,\qquad
                 j>ui,\quad b>c,\quad i\ge1 .               \tag{3188a}
$$
特别 $\deg W=b+c-1$，$\deg E=n+c-1$。
