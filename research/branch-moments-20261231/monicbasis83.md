# 三套整基分开计算

## G5316a　固定尖点族

用 [G5100](../outer-cycles-20261230/cuspfamily81.md) 的例子。取 $p=jk\ge2,\ (j,s)=1,\ n=2p-1,\ e=(p+1)s$，轴像 $(t^2,t^n)$，$\delta=p-1$。按 [G5103](../outer-cycles-20261230/ordinaryroots81.md)，普通曲线是 $p-1$ 组
$$
             z^s=C_\alpha v^n,\qquad v^p=\alpha t,\qquad
                         C_\alpha=\alpha^{-2}-1 .
$$
$\alpha$ 互异且非零，$C_\alpha$ 也互异且非零。确实剩余根满足同一个偶多项式取值等于 $\alpha$，故不同时含 $\alpha,-\alpha$。令 $g=\gcd(s,n)$。每组 $g$ 条上方支，因 $(g,j)=1$，各支均由全群稳定。于是
$$
     b=(p-1)g,\qquad d=(p-1)ks,\qquad J_i=j,\quad q_i=n/g .
$$

## G5316b　直接取旧曲线的整基

以 $v$ 作底参数，$C$ 的基是 $z^h,\ 0\le h<s(p-1)$，因为约化方程就是上述首一因子的积。新基
$$
                      v^{-\lfloor nh/s\rfloor}z^h
$$
给出整个 $N$。写 $h=i+sL,\ 0\le i<s$，在各组上新基的像就是 $v^{-\lfloor ni/s\rfloor}z^i$ 乘 $C_\alpha^L$。因 Vandermonde 可逆，能逐组独立给值。每组内对 $z$ 乘 $s$ 次单位根投影，保持正规化，各 $i$ 单独由其阶判整。由此
$$
       \nu_a=\sum_{h=0}^{s(p-1)-1}
             \#\{1\le u\le\lfloor nh/s\rfloor:h+eu\equiv a\bmod j\}.
$$
这个式子没有用 G5306 或 G5312。
