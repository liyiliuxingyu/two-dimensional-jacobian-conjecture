# 变化的两根必须在哪一阶相消

## G672a　额外极点在同一 H 值上

继续假设两个底值不同。由 G671，两个因子相同，必有 $\epsilon=1$，故用共同的 $m,r,b=mr$。按 G653a 两个额外极点的 $H$ 值记为 $\beta_1,\beta_2$，各有 $V$ 极阶 $r$。若它们不同，则 $\deg B=2r$ 且
$$
 [u^{2b}]\Delta\ \propto\
     \big(c_1(w-\beta_2)^r-c_2(w-\beta_1)^r\big)^2,\qquad c_1c_2\ne0 .
$$
括号次数至少为 $r-1$，因为一次消去最高次后下一项非零。于是 $\Delta$ 的权次数至少为 $2(qb+r-1)$，中心根数至多 $2b$。由 G669a、(668b)，
$$
             1-qB_t\ \ge\
           (qb-r-1)B_t-b(qB_t-A_*)\ \ge\ -B_t ,
$$
末步用 (668a)。与 $q>2$ 矛盾。故 $\beta_1=\beta_2=\beta$。同一估计也排除该值相同而 $c_1\ne c_2$。特别 $B\propto(w-\beta)^{2r}$。由 G652b，$D(u,\beta)$ 是非零平方，在一般 $U$ 处两张图皆以 $H-\beta$ 作参数。故 $E$ 至少含 $(w-\beta)^r$，因 $B(V-V^\iota)=E Z$。

## G672b　用 z 的无穷端复核极阶

写 $f=C_0/A_0$，在曲线 $z^{h_0}=f(t)$ 上考虑 $d=v_J(t)$，其中 $J=1-N$。由 G667，$\lambda^{h_0}$ 和 $c\lambda^I$ 属于 $\mathbb C(t)$，$\gcd(h_0,I)=1$，故 $\lambda$ 属于 $\mathbb C(t,c)$。把 $c$ 写成 $z$，则 $d$ 在此曲线上是有理函数。按 G669a 的最高项线性无关论证，独立 $z$ 代换下两根的
$$
              Y^{-J}(V-\chi)
$$
的剩余分别是 $d$ 和它在 $\mathbb C(z)$ 上的共轭 $\bar d$。具体地，$f_1+g_1t=V-\chi$ 的两个系数均至多 $J$ 次，取出 $J$ 次项再令 $z=c(t)$ 恢复 $d$，另一根给 $\bar d$。此处上横线指域共轭。

当 $z\to\infty$，两张图分别趋于 $\gamma_1,\gamma_2$，因 $f$ 在两点各有单极点。按 G671a 的 $A_i'$，两项的极阶分别为
$$
                        h_0 A_i'> h_0 b/B_t .
$$
若两个首项不完全相消，$(d-\bar d)^2$ 的极阶严格超过 $2h_0 b/B_t$。另一方面它正比于 $\operatorname{in}_\psi\Delta$，与 (670a) 矛盾。因此必有
$$
      A_1'=A_2'=\nu,\qquad
      v=h_0\nu\in\mathbb Z_{>0},\qquad
      d/z^v\ \text{在这两点有相同的非零极限}.                \tag{672}
$$
这也包括 $d=\bar d$ 的可能性，此时不用判别式在 $Y^{2J}$ 处有非零项。
