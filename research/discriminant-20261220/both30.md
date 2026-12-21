# 一组在两个方向都能计次的函数

## G618a　逐行看 $S$ 的系数

取 G615 中的 $P_i$，令
$$
      H_i=(z-\alpha_i)P_i,\qquad
          Q_0=\frac{x}{\prod_i P_i^{l_i}}=\frac{S}{\prod_i H_i^{l_i}} .
$$
每个 $H_i$ 在 $\mathcal Z$ 上正则，因为在 $D_i$ 的一阶极点被 $z-\alpha_i$ 消去。$Q_0$ 的除子是 $C_0-\sum_i l_i E_i$，所以在 $w\ne0$ 正则，关于 $Y$ 为 $C$ 次多项式。事实上一般 $w$ 上全部零点在 $C_0$，而 $w|_{C_0}$ 为 $C$ 次。

在 $S\ne0$ 时，$w,H_i$ 是关于 $z$ 的多项式，系数在 $\mathbb C[S,S^{-1}]$ 中。由 (617) 求得
$$
\begin{array}{c|cc}
  &\deg_z&\text{首系数}\\ \hline
  w&m C&\mathrm{const}\cdot S^{-2C}\\
  H_i&C&\mathrm{const}\cdot S^{-2J_1}
\end{array}                                                    \tag{618}
$$
具体地，$P_i$ 中的单项式 $x^u y^v$ 变成
$$
         S^{u-2v} z^v D(z)^{2v-u} .
$$
其关于 $z$ 的带符号次数为 $mv-au$，且 $gv-Lu\le g J_1$，所以
$$
               mv-au\le mJ_1-Cu/g .
$$
再乘 $z-\alpha_i$ 即得次数界。等号只在 $u=0,v=J_1$ 取到。$w$ 用 $C$ 代替 $J_1$ 同理。还可读出 $S$ 的最低项
$$
  w\sim c_w S^{-2C}(z D(z)^2)^C,\qquad
  H_i\sim c_i S^{-2J_1}(z-\alpha_i)(z D(z)^2)^{J_1} ,
                                                               \tag{618a}
$$
这里 $S\to0$ 而 $z$ 一般，$c_w,c_i\ne0$。确实 $2v-u\le2J_1-(1-2L/g)u$ 且 $g>2L$。以上计次可先在有理函数中逐项完成，再用正则性保证总和没有 $z$ 的分母。

## G618b　$C=1$ 时的一个共同平移

现在要求 $C=1$，等价于 $J_1=0$。由 (618)、(618a)，将各 $P_i$ 乘常数使 $c_i=1$，有
$$
              H_i=z-\alpha_i+P^{(i)}(S),\qquad P^{(i)}(0)=0 ,
$$
其中 $P^{(i)}$ 是多项式。它的次数恰为 $n_0$。把 $P_i$ 按 $x^n$ 及 $z$ 整理为 $\sum x^n p_n(z)$。给定 $n>0$，$H_i$ 中该行是 $S^n (z-\alpha_i)p_n(z)/D(z)^n$。此系数是多项式，若非零则 $an\le\deg p_n+1\le r+1$，所以 $n\le n_0$。在 $n=n_0$ 处 $z^r$ 的系数来自矩形顶点，非零。

由 (615a)，$S\ne0$ 图上 $H_i=0$ 恰为 $E_i$ 的相应部分，因为 $z-\alpha_i=0$ 在图上只有 $D_i$，其重数一被 $P_i$ 抵消。两条直线 $E_i,E_j$ 不交，故若 $i\ne j$，多项式 $P^{(i)}-P^{(j)}$ 不取非零值 $\alpha_i-\alpha_j$。它只能恒为零。于是全部 $P^{(i)}$ 为同一个 $P$，并有
$$
               f=z+P(S),\qquad H_i=f-\alpha_i,\qquad
                       Q_0=S/D(f).                          \tag{618b}
$$
