# 重新核查最高两项

## G931a　两个首系数

设
$$
               A=WP,\qquad T=W^{m-1}R,\quad N=2m+3 .
$$
二者均是多项式，次数分别为 $N,(pN-1)/2$。由 (930) 的最高项
$$
       pP'R-2P R'=\kappa W^{-m-1},\qquad
                    pW A'T-2W A T'-A T=\kappa .              \tag{931}
$$
所以 $A(0)T(0)=-\kappa$，二者根均单纯且无公根。在无穷处选 $s=\sqrt P$。则
$$
       (R/s^p)'=-\frac{\kappa W^{-m-1}}{2s^{p+2}} .            \tag{931a}
$$
从而存在常数 $b_0\ne0$ 满足
$$
   R=b_0 s^p+O(W^{-3m-2}),\quad
          [W^{-j}]s^p=0\quad(m\le j\le3m+1) .                 \tag{931b}
$$
确实积分后乘 $s^p$，余项的最高次数为 $-m-2(m+1)$。消失区间下端用 (930a)。

## G931b　平移项

沿 [G927](../single-20261221/twolines35.md) 的直接比较，令
$$
  \phi_0=W^{m+1}(pBR-2PD)/\kappa,\qquad
          B=P'\phi_0-\frac Pm\big(\phi_0'-(m+1)\phi_0/W\big).
$$
$\phi_0$ 是 $W$ 的倍数。减去适当常数倍的核元素 $W^{m+1}P^m=WA^m$ 后，最高项不再消失。由 $\deg B=\deg P+1$，余项恰为二次，故
$$
 \begin{gathered}
   \phi=dW^2+eW,\qquad d\ne0,\quad
   M=(\phi'-(m+1)\phi/W)/(2m),\\
   h=-\phi\,s'/s+M=-\phi A'/(2A)+dW/(2m).
 \end{gathered}                                                \tag{931c}
$$
