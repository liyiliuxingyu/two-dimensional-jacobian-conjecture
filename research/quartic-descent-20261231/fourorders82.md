# 按四个阶数余类分开扰动

## G5246a　比较整数幂与实际参数

取 [G4971](../shift-relations-20261230/stationary79.md) 的局部参数 $u$，使 $T=-cu^{-4}$。设
$$
          y=T^{-1},\qquad
          \eta=(U^\circ-\Psi(T))/T^\rho .
$$
则 $\operatorname{ord}_u y=4,\ \operatorname{ord}_u\eta=M=20z+5$，后一等号用 [G4971](../shift-relations-20261230/stationary79.md) 的非零首系数及 $N+\rho=5z+2$。先把 $\eta$ 换为独立变量 $v$。同尺度整簇的归一化幂和及有界支的归一化幂和之和，减去 $c_k y^k$，记为
$$
                   B(y,v)=\sum_{i\ge0} B_i(y)v^i .
$$
归一化指乘 $T^{-k}$。由 [G5125](../outer-cycles-20261230/innerreview81.md) 的形式预备，前者在 $\mathbb C[[y,v]]$。后者也是，因为有界支的目标扰动是 $y^\mu v$，按 [G5071](../ramification-traces-20261230/boundedroots80.md) 由单根反解，且归一化另带 $y^k$。

## G5246b　三次以下的各项均须单独消失到指定阶

G5245 给 $B(y(u),\eta(u))=0$。对 $0\le i\le3$，非零项 $B_i(y(u))\eta(u)^i$ 的阶模四等于 $i$。若四项中最低阶小于 $4M$，它将唯一，且所有 $i\ge4$ 的项都不能抵消它。因此
$$
     \operatorname{ord}_y B_i\ \ge\ \left\lceil(4-i)M/4\right\rceil
       =(4-i)(5z+1)+1\qquad(0\le i\le3).
$$
[FourOrders.lean](FourOrders.lean) 在一元幂级数上核对此步，包括可能的零级数，见[依赖输出](fourorderslean.log)。它从代入后的支集、阶数和恒等式出发。
