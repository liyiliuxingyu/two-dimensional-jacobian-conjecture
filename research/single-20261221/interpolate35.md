# 两个低次幂插出所有重根中心

## G907a　从首一多项式的系数读取

由 (905b)
$$
 \begin{aligned}
       [z^{N-2}]\Phi(b,z)&=-qk(k+1)\beta_b^2/2,\\
       [z^{N-3}]\Phi(b,z)&= qk(k^2-1)\beta_b^3/3 .
 \end{aligned}
$$
第二式的正号来自单根位置 $-k\beta_b$。令 $D_2,D_3$ 为相应系数分别除以这两个非零常数，作为 $t$ 的多项式。则
$$
           D_i(b)=\beta_b^i,\quad\deg D_i\le i h\ (i=2,3),
               \qquad F\mid D_3^2-D_2^3 .                   \tag{907}
$$
若 $u\ge7$，被除式的次数上界 $6h<M$，所以必有恒等式 $D_3^2=D_2^3$。此时
$$
             H=D_3/D_2\in\mathbb C[t],\quad
               \deg H\le h,\qquad H(b)=\beta_b .
                                                               \tag{907a}
$$
这是因为 $H^2=D_2$，写成既约分式可知分母恒定。对 $u=6$，只能把差写成 $F$ 的常数倍。

## G907b　小开根阶的判别

对任意 $u>1$，存在满足 (907a) 的 $H$ 的充要条件是
$$
      \sum_{b\in\Gamma}\frac{b^j\beta_b}{F'(b)}=0
                       \quad (0\le j\le M-h-2) .              \tag{907b}
$$
确实 $\sum_b\beta_b/(F'(b)(t-b))$ 就是次数小于 $M$ 的唯一插值式除以 $F$。在无穷点必须从 $t^{h-M}$ 或更低次开始。用 (906a)，还可把各被加数同时换成 $b^j\beta_b^\ell$。若 $M=2,u=2$，条件为空，自动有一次插值。
