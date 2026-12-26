# 一个整数平方和排除低重根

## G604a　两种图用同一个长度为 $a$ 的表

混合型中把每个 $d_c$ 重复 $k_c$ 次，奇重型把每个 $d_c$ 重复 $\lfloor k_c/2\rfloor$ 次，包括 $c_*$。所得 $a$ 个正整数记为 $z_1,\ldots,z_a$。则
$$
  \sum_j z_j=N,\qquad
     Q(n,n)=\sum_j z_j^2-2(B-N)N .
$$
奇重型中孤出的一个 $d_*$ 等于 $B-2N$，展开 $(\sum k_j d_j^2-B^2)/2$ 就得到第二式。令
$$
                    u_j=B-2N-z_j .
$$
这些有符号整数满足
$$
 \begin{aligned}
   \sum_j u_j&=\Delta,\\
   mP&=\sum_j u_j^2+2\sum_{i<j}(u_i-u_j)^2\ \ge\ \Delta .     \tag{604}
 \end{aligned}
$$
展开时可先用 $\sum_{i<j}(u_i-u_j)^2=a\sum_j u_j^2-\Delta^2$。不等式逐项用 $u_j^2\ge u_j$，没有假定 $u_j$ 非负。由于 $\Delta>0$，等号恰为所有 $u_j=1$。与 (603c) 合并得到
$$
                   \boxed{\ B\ge b+1=mr+1\ }.               \tag{604a}
$$
等号时 $I_\gamma$ 为空。设公共 $z_j=z$，则 $B=mz+1$，故 $z=r$。奇重型还要求 $k_*=1$，因为 $d_*=B-2N=r+1$ 不得在表内。

## G604b　消去第二个有限根

若 $P_B$ 有低重根，G246d 给出一条有限真轴。又由 G598b、G601b，此时 $I_\infty$ 为单条轴，次数 $B$。所以 $\sum_i\lambda_i K_i>B$，同 (547) 及 (604a) 矛盾。故
$$
      P_B\propto(t-\gamma)^A,\quad
     I_\infty\sqcup I_\gamma=\{\text{全部真轴}\},\quad
                        A=B+g+b+1-S_\gamma .                 \tag{604b}
$$
须保留 G245a 的 $R$ 的两种可能。若 $P_B\propto(t-\gamma)^A$，方程的特解为 $(t-\gamma)/(1-A/B)$，当 $A/B$ 为整数时还可加上常数乘 $(t-\gamma)^{A/B}$。因此，**仅凭首系数的形状不能断言具体的 $R$ 是一次**。若为高次，仍应用 (598c)，(604a) 迫使 $\ell=3,\ B=b+1$，没有其他轴。
