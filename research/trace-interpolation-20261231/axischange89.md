# 固定展开参数时的一次变化

## G5751a　用两组前缀相减

取 $0<n<h-4d$。给定两个首项相同的输入 $\mathcal R$，第二个相对于第一个为 $1+\varepsilon x^n+O(x^{n+1})$，两组 $F_t,R_0$ 相同。只作 G5732 的形式递推，无须产生两个实际映射。

在两组 $C_i$ 的差中，最低可能次数为 $(i+1)d+n$。这可按 G5732 先末两行再前两行作系数归纳。右端 $C_1\mathcal R^{i+1}$ 在该阶的差只有 $c_*(i+1)\alpha^{i+1}\varepsilon$。$C_2$ 对首行和 $C_3$ 对次行的差至少晚 $2d$ 次。因此 G5750a 的四个分母中，$4d$ 换成 $4d+n$，其余乘数各减 $n$，分子另乘 $(i+1)\varepsilon$。

## G5751b　还要微分外乘的幂

在精确商中，常数及二次幂的消去对每个输入恒成立。由此在 $4d+n$ 以前 $P$ 的差为零，在该处为 $F_t^2\alpha^4\varepsilon L_n$，其中
$$
 \begin{aligned}
 L_n={}&\frac{6h}{4d+n}-\frac32
       +6h\left(\frac3{h-3d-n}+\frac1{h-3d}\right)\\
  &-9h\left(\frac2{2h-2d-n}+\frac2{2h-2d}\right)
       +6h\left(\frac1{3h-d-n}+\frac3{3h-d}\right).
 \end{aligned}
$$
上式每对括号的第二项来自外乘因子。形式地令 $n=0$ 得 $4A_*$，与首项中 $\alpha$ 的四次方相符。
