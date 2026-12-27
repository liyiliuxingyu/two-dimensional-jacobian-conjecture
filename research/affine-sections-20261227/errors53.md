# 每个标号上的两个标量

## G2462a　保留全部早期项

给定整数 $1\le l\le r$。用前 $l-1$ 层的解计算
$$
 \begin{aligned}
 H_l={}&\sum_{u+v=l,\ u,v>0}
            ((p-u)A_u B_v'-(q-v)A_u' B_v),\\
 \mathcal L_l(C,D)={}&qBC'-(p-l)B'C+(q-l)A'D-pAD' .
 \end{aligned}
$$
本层雅可比方程为 $\mathcal L_l(C,D)=H_l$，因为第一个右端修正在第 $r+1$ 层。取 $z_{<l}=x+\sum_{k=1}^{l-1}\xi_k\theta^k$，定义
$$
 \begin{aligned}
  P_l=[\theta^l]\sum_{k=0}^{l-1}\theta^k\big(
       A_k(z_{<l})-A(x)c^k A_k(0)(1-\theta)^{p-k}\big),\\
  Q_l=[\theta^l]\sum_{k=0}^{l-1}\theta^k\big(
       B_k(z_{<l})-B(x)c^k B_k(0)(1-\theta)^{q-k}\big).
 \end{aligned}                                                \tag{2462}
$$
这里 $P_l,Q_l$ 是误差，未沿用轴像的坐标记号。

## G2462b　加上本层的贡献

记
$$
 \begin{aligned}
     U&=P_l+C(x)-c^l A(x) C(0),\\
     V&=Q_l+D(x)-c^l B(x) D(0).
 \end{aligned}
$$
还须有 $(U,V)+\xi_l(A',B')(x)=0$。等价地，先要求
$$
               A'(x)V-B'(x)U=0,                             \tag{2462a}
$$
再取 $\xi_l=-(q B(x)U-p A(x)V)/\Delta(x)$。这一层新加的参数只需通过 (2462a) 的一个标量方程。
