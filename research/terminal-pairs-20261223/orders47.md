# 先把余数为一的目标单列

## G1847a　固定高度下的三个次数

令 $\epsilon=0$ 若 $qL=Cd$，否则 $\epsilon=1$。由 (1842) 有
$$
   kq=dm+\epsilon,\qquad kp=dl+1-\epsilon,\qquad
   \{m,l\}=\{kC/L,(kA-c)/L\}.
$$
因为 $k\tau=cd-L$，这两个表达式均有整数商。$p>q$ 且 $k>1$ 保证 $m<l$。并且
$$
   D=m+l=\frac{2(c-1)^2-1}{L},\qquad
           \gcd(D,k)=1 ,\qquad D\text{ 为奇数}.               \tag{1847}
$$
事实上 $2LD=k^2-2k-1$。给定 $c,A,C,L$ 后，$m,l,D$ 和两目标的次序与 $r_0$ 无关。

## G1847b　两种首式的逆多项式

令 $t=Y^{-d}$。在 (1844) 取 $h=0$，$\gcd(d,\tau)=1$ 给出
$$
   P_\pm=Y^{kq}F_\pm(t),\qquad Q_\pm=Y^{kp}G_\pm(t),\qquad
                     F_\pm(0)=G_\pm(0)=1 .
$$
$F,G$ 次数上界为 $m,l$。把 $pL P'Q-qL P Q'=K$ 在 $Y=0$ 取值，知余数为零的首式在零非零，另一个首式在零恰有单根。故这两个次数上界都取到。代回首式方程有
$$
        F_\pm G_\pm'-\theta F_\pm'G_\pm
              =\frac K{dqL} t^{D-1},\qquad \theta=p/q.       \tag{1847a}
$$
这里 $kS-1=dD$，两端具有相同的右端。
