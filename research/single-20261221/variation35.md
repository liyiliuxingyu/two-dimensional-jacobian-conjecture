# 次高项确定一个低次多项式

## G879a　先把两条线性方程同时用上

比较 (878a) 的最高两项，
$$
 \begin{aligned}
       pP'Q-2P Q'&=c,\\
      p B'Q-B Q'+(p-1)P'D-2P D'&=0 .
 \end{aligned}                                                \tag{879}
$$
故 $P,Q$ 各自只有单根，且无公根。令
$$
          \phi_0=(pB Q-2P D)/c,\qquad \psi=(P'D-B Q')/c .
$$
直接相乘得 $B=P'\phi_0+2P\psi$，而第二式给 $\phi_0'=-(p+1)\psi$。因此
$$
              B=P'\phi_0-\frac{2}{p+1}P\phi_0' .
$$

## G879b　去掉一次共振

设 $m=(p+1)/2$。算子 $\phi\mapsto P'\phi-P\phi'/m$ 杀掉 $P^m$。若 $\phi_0$ 次数恰为 $2dm$，先减去 $P^m$ 的常数倍消去最高项，否则不动。所得 $\phi$ 非零，因为 $h\ne0$。此时其次数不为 $2dm$，故
$$
             2d+s=\deg B=2d-1+\deg\phi .
$$
所以
$$
        \boxed{\quad \deg\phi=s+1,\qquad
          h=-\frac{\phi P'}{2P}+\frac{\phi'}{p+1} .\quad}     \tag{879a}
$$
由 $P$ 的单根性，$h$ 有有限极点当且仅当 $P=0,\ \phi\ne0$，而且这些极点都单纯。记其数为 $t$，则
$$
                     t\ge2d-s-1\ge3s+3 .                    \tag{879b}
$$
这里若某个 $P$ 根同时是 $\phi$ 根，只扣去一个点。
