# 保留每个标号的两种系数

## G5628a　整数格上的指数

取常系数首一多项式 $P$，次数为 $k=mv$。由 [G5132](../outer-cycles-20261230/independentp81.md)、[G5133](../outer-cycles-20261230/phaseprojection81.md)，外侧迹在独立参数下写成
$$
      \sum_{n\le m} T^{nE/4} C_n(p),\qquad
             C_n=A_n(p)\sigma_n+B_n(p)\sigma_{n+4g} .
$$
这里 $N/t=E/(4v)$，两种标号均需是 $v$ 的倍数。$C_m=W(p)^k\sigma_m$。当 $4\nmid n$ 时，
$$
                   \gcd(n,8g)=\gcd(n+4g,8g).
$$
确实这时 $n$ 只有零或一个二因子，奇素数部分不因加 $4g$ 而改变。因此 $C_n\ne0$ 必有 $\sigma_n\ne0$。逆推只在最高项作出。

## G5628b　让低于首项的奇标号在一处消失

若 $m$ 为偶数，依次从最高的正奇数 $n<m$ 降到一。当 $C_n(1)\ne0$ 时，减去 $w^{nv}$ 的一个常数倍。该行的最高项在一处为 $W(1)^{nv}\sigma_n\ne0$，故可使新的 $C_n(1)=0$，且不改动已处理项。最后仍为首一多项式，因此迹仍为多项式。

这里只消去常数值。若新的 $C_n$ 非零，记 $i_n$ 为它在一处的零点阶数。代回 $p_0(T_0)$ 后，该项首次数是 $nE-i_n M$，因为 [G5073](../ramification-traces-20261230/leadingpsi80.md) 给首个修正系数非零。
