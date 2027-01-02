# 用两个全乘积先控制第二个素数

## G2700a　小素数幂至多相差一项

记
$$
       U_0=\prod_{j\ne0}u_j,\quad V_0=\prod_{j\ne0}v_j,\qquad
        \psi(x)=\sum_{\ell^e\le x}\log\ell,\quad
        \vartheta(x)=\sum_{\ell\le x}\log\ell ,
$$
求和中 $\ell$ 为素数、$e\ge1$。本节 $\psi$ 为 Chebyshev 函数。用 Rosser 与 Schoenfeld 在 1962 年的定理十二
$$
                       \psi(x)\le1.04x\qquad (x>0).
$$
该外部不等式可核对 [TME–EMT 汇编第一章第 1.3 节](https://archimede.pages.math.cnrs.fr/tme-emt-wiki/_downloads/7c45357d156132d1bf94ff51ee6d5c75/tme-emt-wiki.pdf#page=10)，其中常数为 $1.03883$。无需黎曼假设。

对 $\ell^e\le P$ 且 $\ell\ne P,Q$，两条完整数列中被其整除的项数各为 $\lfloor P/\ell^e\rfloor$ 或其加一。删除 $u_0$ 不会增加项数，删除 $v_0$ 对全部小幂的总损失至多 $\log v_0$。大幂用 G2699a。$U_0$ 与 $PQ$ 互素，故
$$
                \log(U_0/V_0)\le \psi(P)+2\log P .
$$

## G2700b　首末项的粗界

直接按大小排列有
$$
     U_0\ge Q^{P-1}(P-1)!/(PQ),\qquad V_0\le P^P P! .
$$
代入得
$$
       \boxed{\quad (P-2)\log(Q/P)\le1.04P+6\log P .\quad}   \tag{2700}
$$
右端除以 $P-2$ 在 $P\ge5$ 上严格递减。
