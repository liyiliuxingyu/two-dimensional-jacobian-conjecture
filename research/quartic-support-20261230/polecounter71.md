# 省略一阶条件后的两个反例

## G4350a　仍有一阶但其系数在无穷为零

取 $\beta=0,\ f=WQ^2,\ D(f)=f-1,\ V=WQ,\ U=Q$。有 $S=(f-1)Q$，于是
$$
       V=f(f-1)/S,\qquad
         D(f)\operatorname{Jac}_{W,Q}(V,U)=(f-1)Q=S .
$$
外积条件成立。$U$ 在 $f=1$ 上却有极，不属于 [G4265](../axis-contact-20261230/membership70.md) 的子环。这里 $A=1/S,\ k=1,\ v=S$，正好使 $A^k v=1$。可见一阶系数不恒为零并不足够。

## G4350b　只从更高阶开始也不够

取 $\beta=0,\ D(f)=f,\ V=f^2,\ U=Q$。$V$ 关于 $f$ 在零点二阶，且
$$
         D(f)\operatorname{Jac}_{W,Q}(V,U)=2 f^2 Q^2=2S^2 .
$$
仍然有 $U=S/f$ 具极。两个例子中 $V$ 都属于指定子环。

这些都是对擅自放宽 [G4266](../axis-contact-20261230/regularity70.md) 的反例，在原来的 $V=f-C(W)$ 下，G4349 已核实其一阶系数满足要求。它们也没有给出 Keller 映射的反例。
