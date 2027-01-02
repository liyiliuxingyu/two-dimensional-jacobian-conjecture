# 计算能否识别特征标方向

## G5317a　另外两套基

$\lambda_a$ 由 [G5102](../outer-cycles-20261230/jetweights81.md) 在厚轴上按列的极阶计数。$\Delta_a$ 使用 [G5104](../outer-cycles-20261230/ordbasis81.md) 与 [G5105](../outer-cycles-20261230/rankprofile81.md) 的普通图整基，取 $0\le i<s,\ 0\le u<p$ 中 $i-su\equiv a\bmod j$ 的项。原证明对每组分别投影，选择不同的同余类不改同组内的列阶。具体求和项为
$$
      (p-1)\left\lfloor\frac{ni+su}{ps}\right\rfloor
                 +\binom{p-1}{2}-(2u-p-1)_+ .
$$

取 $p=j=3,s=2$，按权 $0,1,2$ 排列。G5316 的 $h=0,1,2,3$ 分别提供 $0,2,5,7$ 个方向。逐个取余得到
$$
 \begin{array}{c|rrr}
           &0&1&2\\\hline
 \lambda&10&9&9\\
 \nu&5&4&5\\
 \Delta&4&2&4\\
 \nu-\Delta&1&2&1
 \end{array}
$$
此时 $c=1$，$(d-ek)\delta=-8$。权一的增量为 $-8+\lambda_0=2$。误取 $c+1$ 则得到一。

## G5317b　核对范围

[direction83.py](direction83.py) 在 $2\le p\le40,1\le s\le45$ 的 4924 组参数上共验 37205 个权。24082 次若改用加号，增量就会不同。30350 次 $\Delta_a\ne\Delta_{-a}$，见[输出](direction.log)。

[OrdinaryIndex.lean](OrdinaryIndex.lean) 验证投影核与复合测试的抽象步骤、长度消元、递推和界，共十三条，见[公理记录](ordinaryindexlean.log)。这里没有机器化幂级数环上的差商完美性、正规化或三套整基。
