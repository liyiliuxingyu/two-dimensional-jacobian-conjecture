# 八阶计算的来源

## G5771a　把负次幂先归一

记 $a_*=T B'/B=6-s U'/U,\ e_*=T C'=\gamma T^2(2+as)$，其中 $U'$ 对 $s$ 求导。用 G5763 计算 $M_i$ 需将
$$
 \begin{aligned}
 s^{4i}\gamma^{-2i}\sum_{n\ge0} B^{-n}\lambda\big(
  X^i W^n\big(& (1-Ks^2) J(a_*W+e_*X)^2\\
      &-2T(1-Ks^2)(a_*W+e_*X)+L\big)\big)
 \end{aligned}
$$
截断。$i=0$ 时 G5763b 给第 $n$ 项的 $s$ 阶至少 $n-1$，$i=1$ 时至少 $n$。余式部分在 $n\ge1$ 时满足同样界。故统一取 $n\le9$，并保留 $0\le j\le8$。在 $i=n=0$ 用 G5765a 的精确值。

## G5771b　直接按幂读数

把 $a_*$ 与 $e_*$ 暂时抽出。若 $\lambda$ 产生 $C^kT^l$，另有 $e_*^p$，线性项外乘 $T$ 时记 $\epsilon=1$，其余记零。则忽略单位后 $s,v$ 指数为
$$
      6n+4i-2(k+p)-l-\epsilon,\qquad
                       3n+2i-k-p .
$$
在实际所需范围直接检查均非负。乘回 $(1+as+bs^2)^k(2+as)^p$，再乘 $a_*$ 对应次幂、$\beta^{-n}U^{-n}$ 及相应的 $1-Ks^2$。这是 [exceptional89.py](exceptional89.py) 的乘法次序。
