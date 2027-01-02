# 留下少于三个不动标号时的界

## G3476a　不动标号足够多时

以下把 $R_0$ 一般纤维的元素称作标号。与 [G3438](../axis-20261229/exterior60.md) 一样，由 [Jones 推论 1.3](https://arxiv.org/pdf/1209.5169#page=2)，若 $f\ge3$ 则 $R_0$ 的单值群包含 $A_n$。这里使用了 G3475 的本原性和单个 $u$ 轮换，未假设 $u$ 为素数。后面采用的充分条件为
$$
                        n\ge7,\qquad f\ge3.                 \tag{3476}
$$
把 $n=7$ 纳入需要另外核对对角作用的提取。为了覆盖上一卷所用的 $n\ge8$ 界，先列出 $n<8$ 或 $f<3$ 的全部整数可能。

## G3476b　没有搜索截断假设

有 $n\ge qm$。若 $h\mid q$，则 $n\ge pm$。若 $h\mid p$，还有 $h\mid qm-1$，故 $n>p$。因此 $n<8$ 时 $p\le7,\ m\le3$。

若 $f\le2$，则
$$
       ((q-2)p+p-q)m+1=\nu\le2h\le2p,\qquad
                 h\le\max(q,qm-1).
$$
所以 $(q-2)m<2$。当 $q=3$ 时 $m=1$，$2p-2\le6$ 给 $p\le4$。当 $q=2$ 时 $(p-2)m+1\le2p$ 给 $m\le5$。此时若 $m=1$，则 $p-1\le4$，否则 $(p-2)m+1\le4m-2$。两者均给 $p\le5$。以上只用必要条件，未把终式数据当成全局 Keller 对。内层剩余分歧的整数核算、长轮换和本节范围见 [TerminalRange.lean](TerminalRange.lean) 的五条引理与 [rangelean.log](rangelean.log)。
