# 常数项为零时的二进首面

## G155a　首面必须丢失最高次项

研究 [G150](../seven-20261215/lift10.md) 的多项式恒等式和低次条件，取 $\eta=0$。这里 $E(0)=E'(0)=0$，$D(0)=0$，$\delta=d_1\ne0,\ r=d_2\ne0$。由 [G152b](../seven-20261215/abel10.md) 有 $\deg E=n\ge2,\deg D=2n$。用 [G149b](../seven-20261215/completed10.md) 的伸缩取 $\ell=\delta/r,\ k^2=\delta\ell$，在本章最初令 $\delta=r=1$。以下 $e_i$ 是这个归一后的 $E$ 系数。

可以逐个讨论代数数解上的二进或三进赋值，必要时扩大数域以作开根。对固定 $n$ 的存在性问题这样做已足够。因为将非零条件用引入逆元表达，都是有理系数的有限多项式方程，若有复解则由零点定理也有代数数解。实际论证也适用于满足下列赋值条件的特征零系数域。

**命题。** 取 $\nu(2)=1$ 的二进赋值，令
$$
 t=\max_{2\le i\le n}\frac{1-2\nu(e_i)}{2i-1}
$$
忽略零系数。则 $t>0$，且达到最大值的指标中最大的 $d$ 满足
$$
                 d<n,\qquad d\ \text{为偶数}.
$$
若同时有奇数指标达到最大值，则最大的奇数指标 $b$ 满足 $d=3b-1$，还必须满足下述首式关系。此处无需事先假设好约化。

取 $\ell$ 使 $\nu(\ell)=\max(t,0)$，再次作 $w_{\rm old}=\ell w,\ k^2=\ell$ 的伸缩。保留 $\delta=1$，现在 $r=\ell$。令
$$
 X=\frac{E_{\rm old}(\ell w)}{\sqrt{2\ell}},\qquad
 S=D+X^2/2,\qquad U=D-w-X^2/2,\qquad \theta=w\,d/dw ,
$$
其中 $D$ 已伸缩。$X,r$ 均整，且二者至少有一个约化非零。这里整指各系数赋值非负，记多项式最小系数赋值也为 $\nu$。它对乘法可加，$\theta$ 不降低赋值。

将 (149) 分别改写为
$$
\begin{aligned}
 0={}&-3S^2+S(2\theta S-2X\theta X+w+6X^2)\\
          &-X^2\theta S+X^3\theta X-2wX^2-rw^3-3X^4,\\
 0=G(U,X)={}&-3U^2+2U\theta U+2UX\theta X-3wU\\
             &+X^3\theta X+X^2\theta U+2wX\theta X+2w\theta U-rw^3 .
\end{aligned}                                                    \tag{155}
$$
若 $\nu(S)<0$，第一式的 $-3S^2$ 将是唯一最小项，故 $S,U$ 均整。

## G155b　奇偶分解

本节先在剩余域内计算，暂不写约化符号。若 $X=0$，则 $S^2+wS+rw^3=0$ 且 $r\ne0$，比较次数不可能。令 $d=\deg X\ge2$。第一式约化为
$$
 S^2+wS+X^2\theta S+X^3\theta X+X^4+rw^3=0 .
$$
同样比较次数有 $\deg S\le2d$。写 $X=A+B,\ S=C+H$，其中 $A,C$ 只含偶次幂，$B,H$ 只含奇次幂。$S$ 一次项是 $w$，$A,B$ 分别被 $w^2,w^3$ 整除。偶次项给出 $wH=(S+XA)^2$，故
$$
 J=(S+XA)/w,\qquad H=wJ^2,\qquad J(0)=1,\qquad \deg J\le d-1 .
$$
对任一多项式用下标 $0,1$ 记偶、奇部分。此时 $C=A^2+wJ_1,\ H=AB+wJ_0$。把它代入奇次项 $wC+X^2(H+AB)+rw^3=0$ 得
$$
           A^2+wJ_1+X^2J_0+rw^2=0 .
$$
比较次数即 $J_0=1$，故 $J_1=B^2/w+rw$。又 $H=wJ^2$，于是
$$
                        B(B^3+wA)=r^2w^4.
$$
左端被 $w^6$ 整除，所以 $r=0$，这证明了 $t>0$。余下两类为
$$
\begin{array}{lll}
 B=0,& X=A,&U=0,\\
 B\ne0,& A=B^3/w,&U=AB .
\end{array}
$$
第二行有 $d=3b-1$，其中 $b=\deg B\ge3$ 为奇数。因此两行的 $d$ 都是偶数。

## G155c　提升中的次数检验

回到特征零，以下反设 $d=n$。用上横线表示约化，$X=A+B$ 仍按奇偶分开。若 $U_0$ 是整多项式，满足 $\overline{U_0}=\overline U,\ \deg U_0\le2n$，则对任何 $m>0$ 和赋值为 $m$ 的 $\pi$，当 $\nu(G(U_0,X))\ge m$ 时，有
$$
  \nu(U-U_0)\ge m,\qquad
  f=\overline{G(U_0,X)/\pi}=wN+\overline X^2\theta N,\qquad
  N=\overline{(U-U_0)/\pi}.
$$
确实按 (155) 展开，若差的赋值为较小正数，则在那一层的首部由上述线性算子给出。算子单射，因为偶部为 $wN_1$，再由奇部恢复 $N_0$。故不可能提前出现非零首部。特别地
$$
    w f_1+\overline X^2 f_0=w^2 N_0,\qquad
          \deg(w f_1+\overline X^2 f_0)\le2n+2 .                 \tag{155c}
$$
这里与以下的约化等式均在特征二，正负号相同。

**第一类。** 假定 $\overline B=0$，取 $U_0=rw^2$，令
$$
 \rho=\nu(r)>0,\qquad m=\min\{\nu(\theta X),2\rho,1+\rho\}>0 .
$$
按此 $m$ 取 $\pi$，记 $T=\overline{\theta X/\pi}$，$c_2=\overline{r^2/\pi},\ c_1=\overline{2r/\pi}$。直接代入 (155) 得
$$
 f=\overline X^3 T+c_2w^4+c_1w^2\overline X^2.
$$
故 (155c) 左端为
$$
   w\overline X^3 T_1+\overline X^5 T_0
        +c_2w^4\overline X^2+c_1w^2\overline X^4.
$$
若 $T_0\ne0$，则第二项至少 $5n+2$ 次，而其他至多 $4n+2$ 次。于是 $T_0=0$。又因 $n$ 为偶数，$\deg T_1\le n-1$，故第四项若非零必唯一最高，推出 $c_1=0$。若 $T_1\ne0$，第一项至少 $3n+4$ 次，高于第三项，故 $T_1=0$。剩下的第三项若非零也超过 $2n+2$，所以 $c_2=0$。矛盾于 $m$ 的定义。

## G155d　第二类的提升

现在假定 $\overline B\ne0,\ \overline A=\overline B^3/w$。由于 $B$ 的高次项约化后可能消失，以下只对 $\overline B$ 使用 $b=(n+1)/3$ 的次数，原来的 $B$ 次数可能更高。为使用 (155c)，先处理这种可能。

令 $B_*$ 为 $B$ 的 $b$ 次截断，$X_*=B_*-B_*^3/w$。定义
$$
 L=A+B_*^3/w,\qquad K=B-B_*,\qquad T=\theta B_*+B_* .
$$
$L$ 为偶次多项式，$K,T$ 为奇次多项式。三者都有严格正的赋值，允许为零多项式。取
$$
\begin{aligned}
 U_0&=-3B_*^4/w+2B_*^2+B_* L+rw^2,\\
 m&=\min\{2,\nu(L),\nu(K),\nu(T),2\rho,1+\rho\}.
\end{aligned}
$$
这里 $\rho=\nu(r)$。于是 $\deg U_0\le 2n$ 且 $\overline U_0=\overline U$。

取 $\nu(\pi)=m$。设 $c_0=\overline{4/\pi}$，$c_1,c_2$ 与 G155c 同样定义。用 $l,k,h$ 依次表示 $L,K,T$ 除以 $\pi$ 后的约化。以下仅在剩余域用字母 $a,y,x$ 分别代表 $\overline A,\overline{B_*},\overline X$，故 $a=y^3/w,\ x=a+y$。代入 (155) 得
$$
\begin{aligned}
 f={}&c_0(y^{12}/w^4+y^{10}/w^3+y^8/w^2+y^4)
             +c_1w^2ax+c_2w^4\\
      &+w y l+x^2 a k+x^4 h/y .
\end{aligned}
$$
末项是多项式，因为 $y\mid x$。

具体核对如下。先写 $z=B_*$，取 $X_*=z-z^3/w$ 和 $U_*=-3z^4/w+2z^2$，把 $\theta z$ 暂代为 $-z$，令 $r=0$，得到
$$
  -4z^{12}/w^4+52z^{10}/w^3-212z^8/w^2
                 +168z^6/w+12z^4-16wz^2 .
$$
把 $\theta z$ 改回 $-z+T$，对 $T$ 的系数约化正是 $x^4/y$。加入 $rw^2$ 并恢复 $r$ 后，差为
$$
  2rw^2(-U_*+\theta U_*+X_*\theta X_*+X_*^2)+r^2w^4 ,
$$
括号内约化为 $ax$。再加 $L,K$ 和相应的 $B_*L$，只需比较一次变化。$l$ 在 $X$ 的变动中给 $x^2yl$，在 $U$ 中给 $wyl+x^2yl$，两项相加为 $wyl$。$k$ 给 $x^2 yk+x^3 k=x^2ak$。这也核实了 $\nu(G(U_0,X))\ge m$。参见[代数核验](adic11.py)。

在 (155c) 中，用 $y^{10}/w^2=x^2y^4+y^6$ 可将左端改写为
$$
 x^2(f_0+c_0y^4+w a k)+c_0y^6+c_1 w^3ay.
$$
末两项次数至多 $6b=2n+2$。因 $\deg x=n$，括号中次数至多二，但每项都被 $w^4$ 整除。于是括号为零，即
$$
  x^4(h/y+c_0)+c_0(y^8/w^2+y^4)
    + c_1 w^2a^2+c_2w^4+w(yl+ak)=0 .                            \tag{155d}
$$
若 $h+c_0 y\ne0$，首项的次数至少 $4n-b+3=11b-1$，而其余各项的次数至多 $8b-2$，矛盾。又 $8b-2>6b$，故依次有 $c_0=0,h=0$。因 $\deg k\le n-1$，$w a k$ 次数至多 $2n=6b-2$，故 $c_1=0$。由 $yl+ak$ 被 $w^5$ 整除知 $c_2=0$。若 $k\ne0$，则 $\deg k\ge b+2$，所以 $l=ak/y=y^2 k/w$ 次数至少 $3b+1>n$，不可能。因此 $k=l=0$，再度违反 $m$ 的定义。

这证明 G155a。特别地，若 $E$ 本身只有一项，或在某个二进素位最大比值由最高次项取得，此类解便已排除。其余情形可有多个不同的二进尺度，不能让首面上的 $d$ 自动等于整个次数 $n$。
