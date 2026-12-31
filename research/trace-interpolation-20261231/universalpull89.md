# 从三个投影中去掉一次假设

## G5787a　一个可以直接检查的现象

将 [affineslope.log](affineslope.log) 三行分别记为 $\Lambda_4,\Lambda_5,\Lambda_*$，但作如下改写。第一行先约去公共因子 $z$。在另两行，$u,v$ 的出现只通过 $uz+v$，故把它们合并记作 $T$。把所有 $z$ 记作 $C$。于是每个行都可直接在 G5759 的 $\mathbb C[C,T]$ 上使用。

写 $L$ 为相应线性泛函。由 [dualcheck89.py](dualcheck89.py) 单独按单项式递推得
$$
  L(1)=L(J)=0,\qquad L(J^2 X^aY^b)=0\quad(a+b\le2).
$$
此外 $L(JX),L(JW)$ 的值分别为
$$
        (1/8,-C/8),\qquad(0,-1/8),\qquad(0,0).
$$
因等式在两个自由变量上已经成立，代入 $C=C(T)$ 后无须 $C'$ 可逆。第一行也允许 $C=0$。

## G5787b　新的首项

回到 G5757，$A=B'/B$，导数对 $T$。把 G5782 的计算用于 $E=C'JX-1$，得
$$
  \frac HB\sum_{n\ge0}B^{-n}U_n\in\mathbb C[T],
    \qquad U_n=L\big(W^n(AJW+C'JX-1)^2\big).
$$
由上式，三个行的 $U_0$ 分别恰为 $(CA-C')/4,\ A/4,\ 0$。这给出了直接比较首项的第二种方式。
