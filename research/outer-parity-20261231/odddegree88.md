# 不靠最小偶标号先约束 $D$

## G5671a　倒数对称仍给第一条反解

取 $v\ge2$，仍令 $D=oE,\ Y=y^E,\ Z=T_0^{E/4}W(1+P)^v$。记 $U_d=dE/v$，则
$$
    U_d\le s/2,\quad U_d<M/2,\quad M<2s,\quad B>3s.
$$
[G5641](../split-centers-20261231/symmetricbase87.md)、[G5642](../split-centers-20261231/invertgrid87.md) 对第 $\ell$ 行的误差估计只用 $D\le s$ 和 $4\ell=D-o$。较小的正偶标号若有，独立参数次数按 [G5608](../split-centers-20261231/testpoly87.md) 至多 $4\ell$，不影响比较。故仍有
$$
 Z=\Theta(Y,P)(1+O(y^{-B-o})),\qquad
 \Theta(Y,P)=\lambda Y(1+O(Y^{-2o})) .
$$

## G5671b　若 $D>M$

此时 $d<\ell$，先看 $P_{\ell+d}$，在 $Z^o$ 处减去第 $\ell$ 行常数倍消去零处的系数。按 G5649，留下参数的一阶变化，次数 $D-M>0$ 且系数非零。因 $U_d<D$，若本行另有更高奇标号，则只能是最高项。由 G5671a，减去对应的倒数对称两项后，其余次数至多 $U_d-D<M-D$。

其余负奇标号次数至多 $-D$，实际误差至多 $D+U_d-B<-D$。故 $D-M$ 及直到 $M-D$ 的所有可能项只来自 $Z^o$ 乘参数级数，与 $D$ 模四同余。缺少相反次数，矛盾。$D$ 奇、$M$ 偶，因此总有 $D<M$。
