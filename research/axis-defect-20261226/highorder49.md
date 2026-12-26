# 二阶式只须一个分母组

## G2111a　最小的变化频率

两种 $m$ 都已得到 $S_1^\pm=0,\ S_P^\pm\ne0$，差只在 $pP$ 的倍频出现。重新记 $A=p^d$ 为 $\gcd(b,h)$ 在 $\Delta_{Pb}\ne0$ 中的最小值。则 $1\le d<e$，令 $H=h/A=p^n$。指标差 $d_x$ 只依赖 $x\bmod H$，满足
$$
  \begin{gathered}
   \Delta_{PAu}=PA D_u,\qquad
       D_u=\sum_{x=0}^{H-1}d_x(\alpha^A)^{Pux},
        \quad 1\le u<H,\\
                       D_u\ne0\quad(p\nmid u).
 \end{gathered}
$$
至少有一个 $K$ 满足 $K\equiv1\bmod P,\ p\mid K,\ 1\le K<D$ 且 $S_K^+\ne0$。否则在 $P\nmid j$ 的每个可能的最大公因子类都无贡献，两组都沿 $y$ 恒定，与 G2108b 的 $b=P$ 下降矛盾。这里的代表可取 $K=1+P(h-t)$，其中 $1\le t<h,\ Pt\equiv1\bmod p$。对 $1\le i<e$ 可选 $Pt\equiv1+p^i\bmod h$，对 $i=e$ 选 $Pt\equiv1\bmod h$。

## G2111b　所有分母先一起计算

仍用 G2104a 的二阶式。对所有 $t$ 满足 $Pt\equiv1\bmod p$，令
$$
 \begin{gathered}
    v=h-t,\quad K=1+Pv,\quad a=Au,\quad
       \delta=\mathbf1_{a>t},\quad b=t-a+\delta h ,\\
                          I=Pa,\quad J=Pb .
 \end{gathered}
$$
$1\le u<H$，允许有些 $D_u=0$。此表覆盖全部有贡献的项，因 $a\equiv0\bmod p$ 使得 $b$ 必为单位。和的分界及 $P^2 R$ 仍为 (2104b)。记 $B_b=B_b^+$。从 (2104) 约去公因子 $A$ 后得
$$
          \sum_{t,u}\frac{U_{tu}(P)}{abK}D_u B_b S_K^+=0 ,
$$
其中 $U_{tu}$ 仍为 (2104b) 的分子多项式。这次没有对最后一个幂和约去 $p$。
