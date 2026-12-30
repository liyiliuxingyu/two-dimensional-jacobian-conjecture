# 求出全部允许的等权首方向

## G4234a　偶项的单一余式

写 $m=2r+\epsilon,\ \epsilon=0,1$。在 $(X-cY^\nu)^m$ 中只看 $X$ 的偶次项，因为奇次项已在像内。偶次项去掉二项系数和常数后为
$$
              M_l=X^{2r-2l}Y^{\nu(2l+\epsilon)},\qquad 0\le l\le r .
$$
对 $l\ge1$ 用 $\mathcal L$ 作用在 $X^{2r-2l+1}Y^{\nu(2l-2+\epsilon)+1}$ 上，得到
$$
                M_l\equiv
                 \frac{2l-2+\epsilon+1/\nu}{2r-2l+1}\,M_{l-1}.
$$
$M_0$ 的类非零。事实上以 $X^{2r-1}Y^{\nu\epsilon+1}$ 为输入，用 $Y^{2\nu}=V-X^2$ 可将 $M_0$ 化成 $V X^{2r-2}Y^{\nu\epsilon}$ 的正有理数倍。重复后归到 $V^rY^{\nu\epsilon}$，其中 $\nu\epsilon\le2\nu-2$，由 G4227 得证。

## G4234b　系数比

置
$$
 A=\frac{\epsilon}2+\frac1{2\nu},\qquad
 B=\frac{\epsilon+1}2-\frac1{2\nu},\qquad
                   (a)_l=\prod_{i=0}^{l-1}(a+i).
$$
连同二项系数，每一步的相邻系数比为
$$
                  \frac{(r-l+1)(A+l-1)}{l(A+B+l-1)} .
$$
除去 $\binom m\epsilon(-c)^\epsilon$ 后，首部方程有解恰当
$$
                     \sum_{l=0}^r\binom rl
                           \frac{(A)_l}{(A+B)_l}c^{2l}=0 .
$$
