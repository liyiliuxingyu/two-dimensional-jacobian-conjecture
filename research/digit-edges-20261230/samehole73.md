# 同名相交只留下一个整数比例

## G4522a　两端系数的简化

现在 $C_g$ 遇 $B_g$，不遇 $B_f$。由对合，$C_f$ 也不遇 $B_g$。全部有限缺点都在 $B_f$，由 G4520 至少有一个在 $A$ 的零端，故全部在此端。于是
$$
               P=k,\qquad s=0,\qquad d=k+Q,\qquad
                        S_f=\operatorname{ord}_{B_f}A>0 .
$$
对每个 $C_f$ 有限缺点，$g$ 的局部除子为 $bB_f$，所以 $A^b/g^{S_f}$ 的局部除子为零，限制后
$$
              b\operatorname{ord}_o A=S_f\operatorname{ord}_o g .
$$
这里 $o$ 暂指该曲线的任意有限缺点。

## G4522b　由根乘积取整

所有根 $A_i$ 在函数 $z$ 上的乘积为
$$
        \prod_{i=1}^d A_i=(-1)^d\frac{\beta}{\alpha}(1+z)^Q z^t .
$$
在零端取阶，左侧为各缺点处 $A$ 的零阶之和。确实 $z=\tau^j$ 的 $j$ 个共轭展开每个贡献该阶的 $1/j$。结合 G4522a 得
$$
                       b t=d S_f,\qquad d\mid b t .
$$
在无穷端记 $\ell=Q+t$。全部根来自唯一星点，故 $A$ 在该点的极阶为 $\ell$，相对于 $z$ 各根的极阶均为 $\ell/d$。允许 $\ell$ 大于或等于 $d$。
