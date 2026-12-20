# 四次与三次一元系统的首项

## G312a　先在纯代数方程内工作

考虑第十九卷 [G306](../square-20261219/systems19.md) 甲行。取任意正整数 $r$，令
$$
         p=4r+1,\qquad q=3r+1,\qquad S=p+q,\qquad z=p/q .
$$
本章的 $z$ 只表示有理数，$5/4\le z<4/3$。给 $L,w$ 权 $r,1$，写
$$
 \begin{gathered}
 X=P+L A_1+L^2 B_2+L^3 C+L^4 w,\qquad
 Y=Q+L E+L^2 D+L^3 w,\\
 R(L)=\sum_{s=1}^6 \alpha_s L^{6-s},\qquad \alpha_6\ne0,\qquad
          X_LY_w-X_wY_L=L^6w+R(L).                         \tag{312}
 \end{gathered}
$$
各个大写系数是 $w$ 多项式，要求 $X,Y$ 权次数至多 $p,q$ 且 $\deg P=p,\ \deg Q=q$。由 [G308](../square-20261219/onecheck19.md)，另外只需 $Y(1/T,-\sum_s\alpha_s T^s)$ 没有负幂。这一条件也可直接核对。令 $w=T^4 Z-\sum_s\alpha_s T^s$，有 $[Z]Y=T+O(T^2)$，更高次 $Z$ 的系数均正则。若 $X$ 有极，首项为 $T^{-k}a(Z)$，$k>0$，则在 $J_{T,Z}=-Z$ 的 $T^{-k}$ 项中，$k a b'+a'b$ 必为零，其中 $b(Z)$ 是 $Y$ 的 $T$ 次项，恰为一次。这里 $Y$ 的常数项与 $Z$ 无关。故 $(a b^k)'=0$，与次数矛盾。两者正则后 $[L^5]R^2=0$ 由 G308b 的正合形式得到。

比较 (312) 的 $L^5$ 项，再比较反向 $Y$ 的两个负次项，得
$$
 \begin{aligned}
     3C-3wC'+4wD'-2D&=\alpha_1,\\
     D(0)&=\alpha_1,\qquad E(0)=\alpha_2+\alpha_1 D'(0).
 \end{aligned}                                              \tag{312a}
$$
因此 $D'(0)=0,\ C(0)=\alpha_1,\ E(0)=\alpha_2$。以 $X\mapsto X-cY$ 令 $C'(0)=0$，再平移目标使 $P(0)=Q(0)=0$。这些操作保持全部要求。对 $i\ge2$ 还可逐项读出
$$
              3(i-1)[w^i]C=(4i-2)[w^i]D .                  \tag{312b}
$$
特别地，把 $D'(0)$ 当作独立的自由系数会破坏行列式。

## G312b　归一首项与五次方程

令 $k=L/w^r$，以 $w^{p-j}A_j^*(k)$、$w^{q-j}B_j^*(k)$ 为两目标第 $j$ 层。首项记为 $A=A_0^*,B=B_0^*$，它们首一，次数为四、三，均有非零常数项。由最高权方程
$$
           q A'B-p A B'=k^6,\qquad
                A/A(0)\equiv(B/B(0))^z\pmod{k^7}.           \tag{312c}
$$
这里导数针对 $k$。因 $4q-3p=1$，两式在所列次数下等价。$A,B$ 各自无重根且无公共根。取
$$
           B/B(0)=1+u k+v k^2+b k^3,\qquad b\ne0 .
$$
定义 $f_n(t)$ 为 $n![k^n](1+uk+vk^2+bk^3)^t/(t(t-1))$，只用 $n=5,6$，两者皆为整系数多项式。需 $f_5(z)=f_6(z)=0$。若 $u=0$，两式成为
$$
               120vb=0,\qquad 120(z-2)v^3+360b^2=0 ,
$$
矛盾。用 $X\mapsto u^4 X(L/u,w),Y\mapsto u^3Y(L/u,w)$ 归一到 $u=1$。$R$ 变成 $u^6R(L/u)$，$\alpha_s$ 乘 $u^s$，在逆图正好把 $T$ 换成 $uT$。因此未丢解。

以下固定 $u=1$。置 $f_5(z)=U+Vb$，这里 $U,V$ 只依赖 $v,z$。有
$$
 \begin{gathered}
     V=60(2v+z-2),\qquad
     \operatorname{Res}_v(U,V)=14400(z-2)(2z-3)(3z-4),\\
     \mathcal D(v,z)=\frac{\operatorname{Res}_b(f_5(z),f_6(z))}
                       {-360(z-2)},\qquad [v^5]\mathcal D=-4800.    \tag{312d}
 \end{gathered}
$$
故任何解必有 $V\ne0,\ b=-U/V$，$\mathcal D=0$。反过来若 $\mathcal D=0$ 且 $V=0$，则 $360U^2=0$，仍不可能。给出 $v$ 后可唯一还原 $b$、$B$ 和 $A$。须检查 $b$ 及四次首系数非零。只对实际首项继续求解。这些公式的开根与结式核验见 [layers20.py](layers20.py) 和[记录](layers.log)。
