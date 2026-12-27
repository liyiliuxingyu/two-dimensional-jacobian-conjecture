# 同一截断已不可能

## G693a　不能把端点误当成整个多项式的最高次数

令 $J=\deg_u\Delta$，$D_+$ 为 $\Delta$ 在权 $(q,1)$ 下的次数。由 (692) 有
$$
          J\ge2b-\delta,\qquad D_+\ge qJ+2r-1 .              \tag{693}
$$
事实上任取 $[u^J w^k]\Delta\ne0$。即使 $J>2b-\delta$，仍有
$$
         \delta k\ge J-2b+2r\delta\ge(2r-1)\delta .
$$
用 $\delta>0$ 得第二式。这里若只保留一个非零系数而漏掉 (692) 第一行，会在 $J>2b-\delta$ 时失去所需的下界。

由 G670b 的中心根数估计和 (668b)，
$$
 \begin{aligned}
   \deg_Y\Delta(Y^N,\psi)
     &\ge D_+ B_t-J(qB_t-A_*)\\
     &\ge (2r-1)B_t+(2b-\delta)A_* .
 \end{aligned}                                                \tag{693a}
$$
因为 $A_*> B_t/m$，$b=mr$，$0<\delta\le m$，在这两张图上有
$$
 \boxed{\quad
   \deg_Y(V-V^\iota)
     \ \ge\ \frac{(2b-\delta)A_*-(2r+1)B_t}{2}
     \ >\ -\frac{1+\delta/m}{2}B_t\ \ge\ -B_t .
       \quad}                                                 \tag{693b}
$$
这里 $B(\psi)$ 次数为 $2r B_t$。这个估计不需要 (691c) 中各收缩项的符号，也不要求 $ed=2$。

## G693b　排除 G680a 的全部余项

回复 G650 的一般情形 II，设 $ed=2$，两份 G679a 的 $V$ 截断相同。由 G680a 必满足 G686 的输入，允许 $g$ 是常数。按 (669) 有
$$
          \deg_Y(V-V^\iota)\le1-qB_t<-B_t,
$$
与 (693b) 矛盾。因此
$$
             ed=2\quad\Longrightarrow\quad
            \chi(\epsilon_1Y)\ne\chi(\epsilon_2Y),
             \qquad h_0=2h_\lambda .                         \tag{693c}
$$
最后的等号见 G680b。两个提升具有相同底值时也包括在内，因为 (669) 在这里使用 G679a 的实际两张提升。没有在只变一根时使用 (669)。
