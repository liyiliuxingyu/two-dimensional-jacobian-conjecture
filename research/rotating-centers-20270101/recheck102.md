# 复核直接证明中三个容易混淆的环

## G6768a　首一式在哪个环内成立

固定 $z,v\in\mathbb C[T,w]$，$dv\wedge dz=dw\wedge dT$。复查 [G6743](../quadratic-bases-20261231/coefficientroute101.md) 至 [G6745](../quadratic-bases-20261231/integralshortcut101.md)。原式 $z=A+C(w-\beta)^a$ 的系数最初在 $\mathbb C(T)$，其中 $C$ 已是多项式。递推是在平移后的 $\mathbb C(T)[w-\beta]$ 内比较。$A'v_1=1$ 保证余一类非空，最高指标 $q\equiv1\bmod a$ 给 $f^a=c C^q$，所以 $\lambda^a=-C$ 在 $\mathbb C(T)$ 内有根。$r=\lambda(w-\beta)$ 此时只在原分式域内。

在积分核分解中，先固定 $z$ 而将 $r$ 作为多项式变量。最高次为 $q$，首系数为非零复数。减去 $u$ 后可首一化，得到 $\mathbb C[z,u]$ 上的整方程。这不需要先证明 $\mathbb C[z,u]$ 与原多项式环相等。

## G6768b　为何能返回原平面

在原域 $\mathbb C(T,w)$ 内满足该方程的 $r$ 也对 $\mathbb C[T,w]$ 整，由唯一分解整环的整闭性得 $r$ 正则。此后才用 $A=z+r^a$ 和多项式乘积为一。对一般 $T$ 的一次可逆并不自动推出全平面可逆，真正补齐特殊纤维的是上述整性和 $\lambda$ 为常数。

以下保留 $z$ 对某个非平凡旋转不变，但允许导数有多个不同根。此时 $z$ 一般不再是 $r$ 的纯幂加底函数，不能预设同一个首一方程。
