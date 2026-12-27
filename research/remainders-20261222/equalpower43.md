# 等号下多出的一个有理函数

## G1548a　把负幂界提高一格

取 $P,Q\in\mathbb C(t)[Z]$，以 $Z$ 为次数变量。沿用 [G1522](../traces-20261222/ygap42.md) 的假设
$$
 \begin{gathered}
     \deg Q=2B,\qquad W=[\sqrt Q]_{\ge0,Z},\qquad R=Q-W^2,\\
     P=\sum_{j=0}^a c_j Q^{j+1/2}+c_{-1}Q^{-1/2}
                       +O_Z(-B-1),\qquad a\ge1,\quad c_a\ne0 ,
 \end{gathered}
$$
其中已减去任意常系数多项式 $L(Q)$，各 $c_j$ 为常数。$O_Z(b)$ 指次数至多 $b$，允许负值。本章先不假设行列式为常数。写
$$
 \begin{aligned}
 T(w,u)&=\sum_{j=0}^a c_j\sum_{i=0}^j
            \binom{j+1/2}i w^{2j+1-2i}u^i,\\
 \phi(u)&=c_{-1}+\sum_{j=0}^a c_j\binom{j+1/2}{j+1}u^{j+1},
                 \qquad G=P-T(W,R).
 \end{aligned}
$$
假定 $\deg R=d$，恰有 $(a+2)d=2B$。令 $A=[Z^B]W,\ r=[Z^d]R$。则
$$
   WG=\phi(R)+D(t),\qquad
   D(t)=c_a\binom{a+1/2}{a+2}\frac{r^{a+2}}{A^2},
                         \qquad \deg G=B-d .                 \tag{1548}
$$
证明是将各个二项式乘 $W$。首次超出 $\phi$ 的一项次数为 $(j+2)d-2B$，只在 $j=a$ 时为零。再往后每项降 $2B-d$ 次。两边相减得到严格负次的多项式，故为零。由 $(a+1)d-B=B-d$ 和 $\phi$ 的首项知 $G$ 的确切次数。

## G1548b　次数和导数

若 $G$ 有既约因子次数 $n$，则 $\phi(u)+D$ 在 $\mathbb C(t)$ 上有一个既约因子的次数整除 $n$。取该因子的一个 $Z$ 根 $\xi$，在 $\mathbb C(t,\xi)$ 中代 $u=R(t,\xi)$ 即可。由 G1523a 计算导数，又有
$$
          W[P,Q]_{t,Z}=-G[W,R]_{t,Z}+D'(t)Q_Z .             \tag{1548a}
$$
特别在常雅可比条件下若 $D$ 为常数，因 $B-d>0$，用 G1523b 中 $G$ 有根的论证，将 $\phi$ 换成 $\phi+D$ 即矛盾。因此临界等号会产生一个非常数有理函数。上式保留了它的导数，不能把 G1523 的整除结论原样移到等号。
