# 分裂节点的缩放周期

## G6237a　将源整数写成目标分数的倍数

取 G6231 的任一节点，故 $\gamma>1/B$。沿 G6229，节点宽度 $j_0/f$ 已约分。由 [G3018](../local-fibres-20261227/nodeparameters56.md)、[G3012](../local-fibres-20261227/nodecurve56.md)，$b\mid\lambda$ 且 $\lambda\mid W_0$。由 $j_0 b/W_0=n/e$，存在正整数 $z$ 使
$$
        W_0=be z,\qquad j_0=nz,\qquad \gcd(nz,f)=1 .
$$
入段有 $J_{\rm in}=be s z$ 及 $M_{\rm in}/(be)=(1+fs)/n$。后式为整数，因取 $\theta<\gamma$ 充分接近 $\gamma$ 的 G6223 给 $be\mid M_{\rm in}$。

## G6237b　一个节点独立投满同一条轨道

用 G6228 在非零子盘边读取入段，返回为 $s z$ 轮换，盘边为其 $(1+fs)/n$ 次幂。接回下层时返回诱导 G6236 的 $J^{e-nu}$，盘边平凡。故
$$
                D\mid sz,\qquad D\mid(1+fs)/n,\qquad D\mid z .
$$
最后一步用 $\gcd(s,1+fs)=1$。每一入段的返回轨道在下层都投满同一个 $D$ 点集，因都在 G6236 的像内。

另一种核对是让 $T$ 负转 $be$ 周且非零子盘上的 $\xi/T^\gamma$ 保持不变。入段上的幂为 $1-n(1+fs)/n=-fs$，其周期是 $z$，因 $\gcd(f,z)=1$。投到下层仍为 $J^{e-nu}$，再次给出 $D\mid z$。
