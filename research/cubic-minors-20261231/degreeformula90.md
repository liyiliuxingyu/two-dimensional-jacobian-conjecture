# 原子式的准确次数给出通用限制

## G5821a　计入被乘上的一次因子

由 G5818 至 G5820，取相同的四行。$A,xA,D_0,K$ 的子式次数依次按四个首坐标的贡献相加，再减一。这是因为把 $D_0$ 改成 $E$ 时已将行列式乘上 $mT$。于是原子式的次数为
$$
 \begin{aligned}
 &\left\lfloor\frac{a+2m-2}{m}\right\rfloor+
 \left\lfloor\frac{a+2m-1}{m}\right\rfloor+
 \left\lfloor\frac{a+m-1+k}{m}\right\rfloor\\
 &\qquad+\left\lfloor\frac a m\right\rfloor-d-1 .
 \end{aligned}
$$
此处 $k$ 是 G5819 选行时的整数，含 $z$ 的行只用其 $x$ 次数取商。原子式是非零多项式，故此数非负。

## G5821b　可复用的形式

定义非减函数
$$
 \mathcal L_k(a)=4+
 \left\lfloor\frac{a-2}{m}\right\rfloor+
 \left\lfloor\frac{a-1}{m}\right\rfloor+
 \left\lfloor\frac{a-1+k}{m}\right\rfloor+
 \left\lfloor\frac a m\right\rfloor .
$$
对任一满足 G5816b 且首部为 $x^a$ 的乘数，得到
$$
                           d\le\mathcal L_k(a).
$$
若 $Z=1$ 可用，$a=0$ 给 $d\le2$。最简单的普遍选择是 $a=\ell+s$，因而不论 $P$ 的次数奇偶都有 $d\le\mathcal L_k(\ell+s)$。
