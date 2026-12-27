# 有理插值的第四项

## G1195a　把两种算法都降到模平方

令 $e_1=3/B,\ \nu=(B+1)/2$。在 G1194 的环内对 $F^2$ 取模，开根给
$$
  J_4\equiv x^4+\frac{e_1(e_1-1)F}{c_4}
            \left(BxU_3+\frac{e_1-2}{2}B^2 x^2 U_2\right).
                                                               \tag{1195}
$$
另一方面，G1190 对 $u=2$ 去掉 $F^2 K_0$ 并未使用多项式截面。低次部分这次选 $-LJ_2/\nu$，在全部 $b$ 处仍给正确值，因 $\deg(LJ_2)\le M+1$，余下为 $F$ 乘至多一次式。所以对某个至多一次的多项式 $m$，
$$
           J_4\equiv F'L J_2-\frac F\nu(LJ_2)'+F F'm
                                               \pmod {F^2}.  \tag{1195a}
$$

## G1195b　在共同底值环内作差

用 $L F'=x^2-vF$ 和 $J_2=x^2+(a-v)F$。在 (1195a) 的导数项内可用 $J_2'\equiv 2xx'+(a-v)x^2/L\bmod F$。两式作差，除以 $F$ 后对 $F$ 取模，得
$$
 \begin{gathered}
       0\equiv A_0 L x x'+x^2(C_0 v+\eta-m/L),\\
       R=\frac{16(B-2)}{3B(2B-3)},\qquad A_0=2/\nu-R,\\
       C_0=\frac{4(B-2)}{3(2B-3)}-\frac1\nu,\qquad
       \eta=(1/\nu-R)L'+\left(1+1/\nu-\frac{4(B-2)}{2B-3}\right)a .
 \end{gathered}                                                \tag{1195b}
$$
$\eta$ 为常数。[符号复算](rational39.py)按 (1194a) 前的两种 $J_3$ 表达式重算，见[记录](rational.log)。
