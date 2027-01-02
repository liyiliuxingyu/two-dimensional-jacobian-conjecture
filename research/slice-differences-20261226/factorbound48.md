# 乘积比较排除全部大素数

## G2000a　一个阶乘和两种重复因子

对 $T\ne P$ 的每个素数幂 $T^k$，被整除的 $J_i$ 个数至多 $\lfloor(d-1)/T^k\rfloor+1$。$P$ 不整除任何 $J_i$。所以 $\prod_i J_i\le(d-1)!\operatorname{lcm}_i J_i$。另一方面 $u_i$ 中至少有 $\lfloor d/2\rfloor-1$ 个偶数、$\lfloor d/3\rfloor-1$ 个三的倍数，因为公差 $t>3$。每种素数在取最小公倍数时至多保留其中一个数的阶。故令
$$
                    W(d)=2^{\lfloor d/2\rfloor-2}
                             3^{\lfloor d/3\rfloor-2},
$$
则 $\prod_i u_i\ge W(d)\operatorname{lcm}_i u_i$。再由 $P>dt$ 和 G1999，
$$
 d^{d-1}\prod_{i\ne b}\frac{i+\delta}{d-i-\delta}
          <\prod_{i\ne b}\frac{J_i}{u_i}
           \le\frac{(d-1)!\,B C}{W(d)}.                       \tag{2000}
$$

## G2000b　所有 $d\ge19$ 均矛盾

左边的积去掉最大下标才最小，其余从零到 $d-2$ 的各项用 $i+\delta\ge i$ 和 $d-i-\delta<d-i$，在零处保留 $\delta$，得积大于 $\delta/(d(d-1))>1/(2d^3)$。另一方面
$$
               B\mid\binom{d-1}{(d-1)/2},\qquad B\le2^{d-1}.
$$
因为给 $B$ 贡献的每个素数幂都严格大于 $(d-1)/2$ 且至多 $d-1$，对中心二项式系数的阶各贡献一，其他幂贡献非负。

定义 $R(d)=d^{d-1}W(d)/(2^d d^4(d-1)!)$。直接代入 $R(19)>2$。此后即使遍取整数，
$$
           \frac{R(d+1)}{R(d)}
             \ge\frac12(1+1/d)^{d-4}>1 .
$$
最后用前三项，$(d-4)(d-5)>8d$ 在 $d\ge19$ 成立。因此左端已大于 (2000) 的右端上界，得证。
