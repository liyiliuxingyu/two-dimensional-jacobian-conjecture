# 选择部分循环的标号

## G5131a　先允许按较少的组来写

令 $\zeta$ 为本原 $t$ 次单位根。依 [G5065](../ramification-traces-20261230/outerscale80.md)，外侧首项为 $w\sim W_*\zeta^i T^{N/t}$，其中 $W_*^t=-3a/F_t$。绕 $b=\infty$ 一圈，标号按步长 $4N$ 旋转，故一个不可约分量取到的标号在模 $h_\infty$ 下是若干完整余类。

设选择可写成模 $h$ 的余类之并，$h\mid h_\infty$。取能如此表示的最小 $h$，记
$$
        l=t/h,\qquad \epsilon=\zeta^l,\qquad
        I\subset\mathbb Z/h,\qquad S_r=\sum_{i\in I}\epsilon^{ir}.
$$
整个外侧选择即每个 $i\in I$ 取 $i,i+h,\ldots,i+(l-1)h$。

## G5131b　最小性给出的不消失

只须排除 $h>1$。此时 $h=2,4,8$，有 $S_1\ne0$。确实 $\epsilon$ 的最小多项式是 $x^{h/2}+1$，可令 $x$ 平移一后用二的 Eisenstein 判别。若 $S_1=0$，把 $I$ 的指示多项式约去此式，得到每个 $i$ 和 $i+h/2$ 同取同舍，违反最小性。同理所有奇数 $r$ 都给 $S_r\ne0$。偶数 $r$ 暂时不能作此推断。

这里的 $h$ 可小于实际循环数。例如八个循环中按奇偶选择时，直接用 $h=2$。全程固定一个不可约分量或若干分量的并，不对不同的选择任意拼接。
