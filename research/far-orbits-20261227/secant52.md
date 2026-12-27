# 两点间的差商恒等式

## G2393a　逐点使两项消失的参数

简写 $a=a_*, h=h_*, b=b_*, g=g_*$，仅在 G2393–2395 中用作函数。定义
$$
       \lambda_P=-d_0(P)/a(P),\qquad
       \mu_P=-\big(e_0(P)+\lambda_P g(P)\big)/h(P).
$$
则在 $P$ 处有
$$
   d_P=a(P)(\lambda-\lambda_P),\qquad
   e_P=h(P)(\mu_*-\mu_P)+\frac{g(P)}{a(P)}d_P .
$$
$\lambda_P$ 是非常数函数。否则以其常值代入，(2390) 中的 $yT=y+b\xi+O(\xi^3)$，故到第二阶与 $w=yt+\nu b$ 一致。在一般点也可按 $\nu/w$ 改写，因 $y\ne0$，且 $A(z),B(z)$ 在 (2390) 中只作给定常数。于是 (2379a) 在整条 $\mathscr T$ 上成立，违反 G2381。

## G2393b　先在两个独立点上消元

对 G2391b 的重复点配置，置
$$
      R=\frac{b(Q)-b(P)}{y(Q)-y(P)},\qquad
      L_P=\frac{g(P)}{a(P)h(P)}+\frac R{h(P)}
$$
并同样定义 $L_Q$。因 $d_Q=-n_*d_P,\ e_Q=-n_*e_P$，第三个迹条件给 $e_P=-R d_P,\ e_Q=-R d_Q$。于是
$$
 \begin{aligned}
      \mu_P-\mu_Q&=(L_P+n_*L_Q)d_P ,\\
   (1/a(P)+n_*/a(Q))d_P&=\lambda_Q-\lambda_P .
 \end{aligned}
$$
得到有理恒等式
$$
   (\mu_P-\mu_Q)(1/a(P)+n_*/a(Q))
              =(\lambda_Q-\lambda_P)(L_P+n_*L_Q).             \tag{2393}
$$
$R$ 的分母只在 $y(P)\ne y(Q)$ 时可直接使用。下节先将这一分母乘回。
