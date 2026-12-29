# 固定开根多项式后使用较小的圆盘

## G3102a　同一单项式的两种极阶

回到 G3069 的全部 $b=3$ 情形，先设 $r>W$，即 $m<p$。保持 G3087 的坐标和未平移的 $Z$。在第 $i$ 个正方向，除 G3050 的终式代入外，另用
$$
       X=u^m,\qquad T=\alpha_i+u^W\eta,\qquad
                    y=u^{-3m}(\alpha_i+u^W\eta).
$$
这里 $X=x-c,\ T=X^3 y$。因为 $W/m=r/p+1/(mp)$，新盘比终式的盘小。以后在本盘以 $u^{-1}$ 计极阶。

设单项式 $X^{-H}(T-\alpha_i)^a$ 在终式上给出 $s^k w^a$，在新盘上给出 $u^{-e}\eta^a$，其中 $H$ 可以为非正整数。直接有
$$
                  k=pH-ra,\quad e=mH-Wa,\qquad mk=pe+a .
$$
于是对每个 $F\in\mathcal F_j$，在新盘的极阶至多为 $\lfloor mj/p\rfloor$。不同单项式不能在终式上相消。本结论不限制 $j$ 或 $y$ 次数。

## G3102b　三件准确的首式

仍将 G3087 的 $H_i,K_i$ 用作两目标的终式首多项式。置 $u_i=H_i(0),\ v_i=K_i'(0)$，有 $u_i v_i=-1$。存在 $z_i\in\mathbb C$ 使
$$
 \begin{aligned}
   Z&=z_i+\gamma_i\eta^m+O(u),\\
   U&=u^{-m}\big(u_i+O(u)\big),\\
   V&=u^{-d}\big(v_i\eta+O(u)\big).
 \end{aligned}
$$
对 $Z$，有 $e\le0$，若 $e=0$ 则 $m\mid a,\ a\le m$，给常数及 G3087 的首项。对 $U$，若 $e=m$ 则 $a=0$。对 $V$，由 $mq=pd+1$ 知 $e\le d$，取等时 $a\le1$，且 $a\equiv 1\bmod m$，故 $a=1$。后二者分别由 $H_i,K_i$ 的指定非零项实现。这里的余项在固定 $\eta$ 次数下均为 $u$ 的整幂。
