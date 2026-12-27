# 高重根第一条边以前的统一环带

## G2914a　不用逐项控制无限逆级数

取 $A_c>B$，写 $X=x-c$。G251 中从 $(A_c,B)$ 出发的第一条边给出
$$
 \begin{gathered}
          0<K<R,\qquad W=RB-KA_c>0,\qquad j=R-K,\\
          \nu_1=j/W=l/B,\qquad 2\le l<B/B_c,\qquad
          \Lambda=W/(BK)>0 .
 \end{gathered}                                                  \tag{2914}
$$
本节 $R$ 为整数。G2905 的辅助多项式另记 $R_0$。对任何非零项 $X^i y^k$ 有
$$
           Ki\ge Rk-pW,\qquad
      i-(A_c/B)k\ge-\Lambda(pB-k).
$$
取 $u=Y^{pB}$，$\lambda^{pB}=P(c+X)$，令
$$
               y=(\zeta Y/\lambda)z,\qquad
                  \epsilon(X)=|Y|^{-1}|X|^{-\Lambda}.
$$
当 $|X|\le r$，$r$ 固定充分小而 $X\ne0$ 时，$|\lambda|\asymp|X|^{A_c/B}$。故 $U/u$ 的 $z^k$ 系数对 $k<pB$ 为 $O(\epsilon(X)^{pB-k})$，最高项恰为 $z^{pB}$。

## G2914b　全部简单根

只要 $\epsilon(X)$ 充分小，方程 $U=u$ 对每个 $\zeta$ 有唯一 $z=1+O(\epsilon(X))$ 的解，且相应的 $pB$ 个 $y$ 根两两不同。可先在固定的互不相交的单位根小盘上用 Rouché 定理，再以导数下界和方程得到误差。于是从固定小圆到 $|X|\ge C|Y|^{-1/\Lambda}$ 的整个环带均为这些解。这里 $C$ 可取任意充分大的常数。它们的底旋转标号保持 G2906 所用的同余关系。
