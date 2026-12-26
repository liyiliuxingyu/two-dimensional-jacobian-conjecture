# 与分母大小无关的两次数

## G866a　按 f 计次

对 (865) 中的 $T,f$ 赋权 $L,r$。$w$ 的最高权为 $d$，故由 (864a)，两目标的权至多 $mL,nL$。结合 G865b，其关于 $T$ 的次数正是 $m,n$。若 $r>0$，这两个最高系数都是常数。若 $r=0$，不作这个断言。

每个 $X^i w^j$ 在 $f$ 上的最高项为 $T^j f^{kj-i}$。用
$$
                        r(kj-i)+Lj=dj-ri ,
$$
可得
$$
     \deg_f U_0=kA-1,\quad \deg_f V_0=kC,\qquad
     [f^{kA-1}]U_0=T^A,\quad [f^{kC}]V_0=T^C .               \tag{866}
$$
这里已分别用常数缩放。确实第一式当 $j<A$ 时 $kj-i\le k(A-1)$，当 $j>A$ 时由权界不可能达到 $kA-1$。在 $j=A$ 时由 (864b) 恰有 $i=1$ 取等，$i=0$ 不出现。另一式同理只有 $i=0,j=C$。该推理包括 $r=0$。

## G866b　同一种右端

令
$$
  D(f)=-f^{k+1}g(1/f),\quad \deg D\le k,\quad D(0)\ne0,\qquad
                   Z=f w=T f^{k+1}+D(f).
$$
因 $dT\wedge df=X^{k-2}dX\wedge dw$，有
$$
    \boxed{\quad (U_0)_T(V_0)_f-(U_0)_f(V_0)_T
                          =C Z^{k-2} .\quad}                 \tag{866a}
$$
常数来自最高项 $AkC-(kA-1)C=C$，$T$ 次数 $A+C-1=k-2$，$f$ 次数 $k(A+C)-2=(k+1)(k-2)$。记号 $C$ 在本章指 (864) 的整数。
