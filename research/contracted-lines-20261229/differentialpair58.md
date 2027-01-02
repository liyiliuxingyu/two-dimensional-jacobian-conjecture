# 两个次数界和一个外微分恒等式

## G3299a　先扣除分母

沿用 $i>j$ 及 (3297)，记 $p=\deg P,\ q=\deg Q,\ s=\deg J$。由 G3298，每个 $P$ 分量贡献至多 $u-1$ 阶，每个 $Q$ 分量贡献至多 $v-1$ 阶。故
$$
      s\le\deg S\le N r-p-q,\qquad s\le (N-2)r .             \tag{3299}
$$
核对第二界。有限根处的贡献至多
$$
       \frac{j-1}{j}\alpha+\frac{i-1}{i}\beta=(N-2)r .
$$
无穷根来自 $a=0$，贡献为 $(i-j-1)\deg V$，换到 $J$ 要减去 $(i-2)\deg V$，净贡献非正。$a=\lambda b$ 时仍须减去非负的 $(i-2)\deg V$。

## G3299b　两根的判别式

写 $L=X+c(w),\ M=Y+b(w)$，置 $T=c'(w)M-b'(w)L$。下式右边的一元函数均在 $w$ 取值。
$$
 \begin{aligned}
    J[J,w]&=T[X,Y],\\
    T^2&=J^2+2H'J+\mathcal E,\qquad
                 \mathcal E=H'^2-4b'c'H .                   \tag{3299a}
 \end{aligned}
$$
确实，$J\,dw=-M\,dX-L\,dY$，故 $J[X,w]=-L[X,Y]$，$J[Y,w]=M[X,Y]$。再用 $LM=H$ 和 $b'L+c'M=J+H'$。特别地，$J$ 不可能代数于 $\mathbb C(w)$，否则 $b'L,c'M$ 的和与积都代数，进而 $X,Y$ 都代数于该域，矛盾。相同理由得 $T\ne0$，因为两项相等且乘积已知也会给出矛盾。这些消元恒等式和超越性只用 $b,c$ 非常值及 $H\ne0$，也适用于 $i=j$。

以 $h=\deg T$ 记有理函数次数差。由 $[P,Q]$ 是非零常数，以及每次求偏导至少降一次，
$$
   2s+r-2\ge h+N r-p-q,\qquad s\ge h-r+2 .                  \tag{3299b}
$$
第二式使用了第一节的第一界。
