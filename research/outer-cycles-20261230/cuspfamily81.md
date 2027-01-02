# 商群特征标可以不同的一族尖点

## G5100a　按二项式截断

为检验 G5097，取整数 $p\ge2,\ s\ge1,\ n=2p-1$，仍令 $p=jk$，假定 $(s,j)=1$。定义
$$
    X=v^{2p}+v z^s,\qquad
    Y=\sum_{i=0}^p\binom{n/2}i v^{(p-i)n}z^{si}.
$$
此处 $m=2,\ e=(p+1)s$。取权 $(1,-e)$ 的 $j$ 阶作用，每个单项式不变，$(e,j)=1$。轴像为 $(t^2,t^n)$，$\delta_A=p-1$。$p=2$ 时是 [G5041](../ramification-traces-20261230/quotientcusp80.md) 的例子。该族只用于局部问题。

## G5100b　直接计算行列式

置 $u=z^s/v^n,\ H(u)=\sum_{i=0}^p\binom{n/2}i u^i$，则 $X=v^{2p}(1+u),\ Y=v^{np}H(u)$。在 $(u,v)$ 中求行列式，出现 $p(nH-2(1+u)H')$。低于 $p$ 的项因二项递推消去，最高项为 $-p\binom{n/2}p u^p$。故
$$
       \operatorname{Jac}_{z,v}(X,Y)
              =-ps\binom{n/2}p z^{(p+1)s-1}.
$$
若零纤维含曲线，则其光滑一般点必在轴上，但沿轴 $X=v^{2p}$，矛盾。因此得到有限映射芽。
