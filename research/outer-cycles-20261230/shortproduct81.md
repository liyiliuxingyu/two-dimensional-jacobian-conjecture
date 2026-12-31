# 互补因子同时满足的空缺

## G5157a　倒序后额外一项的位置

把 [G5063](../ramification-traces-20261230/primitiveeven80.md) 的 $W^\mu(P(W)-P(1))$ 首一化后倒序，得
$$
          D(x)=1+\sum_{i=1}^4 c_i x^{is}+p x^n,\qquad
                   n=4s-\mu=4z+2-j .
$$
本组 $D,p$ 为局部记号。由 [G5064](../ramification-traces-20261230/centercount80.md) 得 $p\prod c_i\ne0$。$n$ 与 $s$ 互素，且 $n-L=z+1-j\ge0$。若 G5156 的选择既非空也非全部，则有两个正次数因子 $M,H$，常数项都为一。因 $2s>L$，由相除得到
$$
      D=MH,\qquad M=1+a_1x^s+O(x^L),\qquad
                    H=1+b_1x^s+O(x^L),\quad a_1+b_1=c_1 .
$$

## G5157b　用旋转去掉过短的因子

次数低于 $L$ 的正次数因子若有这种空缺，就只含 $x^s$ 的幂。其一个根连同全部 $s$ 次单位根倍数都是 $D$ 的根。可是在 $x\ne0$ 处以本原 $s$ 次单位根 $\zeta$ 旋转，有
$$
                  D(\zeta x)-D(x)=p(\zeta^n-1)x^n\ne0.
$$
所以交换名字后有
$$
           L\le m:=\deg M\le 2s\le\deg H=4s-m\le4s-L .
$$
下文写 $M_i,H_i$ 表示系数，超出次数时定义为零。
