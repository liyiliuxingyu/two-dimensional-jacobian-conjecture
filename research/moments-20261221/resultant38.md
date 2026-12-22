# 把显式曲线的一整条结式复算出来

## G1133a　清掉八次根

取 (1127) 中 $q=b^8=216 z^3(z^2-1)$，以 $X=b^3v$ 作变量。记
$$
 \begin{aligned}
    \bar T=b^4 T,\quad \bar R=b^8 R,\quad \bar W=b^{12} W,\qquad
    \bar U=b^{24}U,\quad \bar V=b^{36}V .
 \end{aligned}
$$
则 $A=X+3\sigma/4$，且
$$
 \begin{aligned}
   \bar T&=A^2-\sigma A+\pi,\quad \bar R=(\bar T^2-\pi^2)/A,\\
   \bar W&=(\bar R^2-q^2(1+A/6))/\bar T,\\
   \bar U&=\bar W^2+q^2\bar R,\quad
   \bar V=\bar W^3+\tfrac32 q^2\bar W\bar R+\tfrac38 q^4\bar T .
 \end{aligned}
$$
各式在 $\mathbb Q[z,X]$ 中，因为除式对 $X$ 首一。给 $z,X$ 权一、二，各加横线式的权依次至多为 $4,6,8,16,24$。除法保留界，由首一长除逐步可见。

## G1133b　精确恒等式

按先 $\bar U$ 后 $\bar V$ 的行序，有
$$
        \operatorname{Res}_X(\bar U',\bar V')
               =2^{119}3^{94}z^{90}(z^2-1)^{31}(19z^2-5).     \tag{1133}
$$
左边对 $z$ 的次数至多 $2\cdot7\cdot11=154$，因两导数首项为常数，根的权为二，或在 Sylvester 行列式中逐项计算。故在 $z=0,\ldots,154$ 核对足够。[有理数程序](cover38.py)用带余除法和实际结式得到[同一倍数](cover.log)。换回 $v$ 后乘 $b^{-231}$，因为每个 $\bar U'$ 的根上 $V_v=b^{-33}\bar V'$，两边首项因子相同。
