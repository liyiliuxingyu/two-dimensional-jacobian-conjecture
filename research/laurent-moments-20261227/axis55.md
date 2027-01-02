# 两根中的一个单根

## G2782a　只保留一个一次参数

在 G2757 取
$$
              p=1,\quad R(z)=z^l(z-1),\quad l\ge1,\ q\ge2,
                            \quad a\ge1 .
$$
先看 $\alpha=0$。置
$$
          D=(q-1)(l+1),\qquad
             I_j(x)=\int_1^x (1-u^q)^j u^{-2}\,du .
$$
由 (2781)，除去非零因子后方程为 $\lambda I_{l+1}(x)-I_l(x)=0$。预期的普通 $t$ 标号数为 $q(l+1)-(l+1)=D$。以下证明它们在轴像正规化上恰构成一条不可约曲线，单值群是 $S_D$。再恢复 $a$ 次开根，仍为一条不可约曲线，次数 $aD$。

## G2782b　原函数的两个恒等式

写
$$
     I_j(x)=\sum_{i=0}^j(-1)^i\binom ji
                     \frac{x^{qi-1}-1}{qi-1},\qquad
     C_j=\sum_{i=0}^j\frac{(-1)^i}{qi-1}\binom ji .
$$
将 $(1-x^q)^{j+1}/x$ 求导并在 $x=1$ 处取值，得
$$
 \begin{aligned}
  (q(j+1)-1)I_{j+1}&=q(j+1) I_j+(1-x^q)^{j+1}/x,\\
  (q(j+1)-1)C_{j+1}&=q(j+1) C_j .
 \end{aligned}                                                 \tag{2782}
$$
后一式取前式常数项即可。$C_0=-1$，故全部 $C_j$ 非零。
