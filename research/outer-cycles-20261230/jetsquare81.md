# 轴块判别式的整数修正

## G5096a　逐阶解出群作用

保持 $X=t^m$，对每个首根 $v_0^p=t$ 解 $v$。展开同 G5093，可作等变的参数替换 $z_1=z(1+O(z))$，使
$$
                z_1^e=\varepsilon v_0^{pm-1}Q(u),
                   \qquad Q\in\mathbb C[[u]]^\times .
$$
因 $Y-y(t)$ 及 $z^e v_0^{1-pm}$ 都不变，比值除去轴上的常数项后有唯一常数一的 $e$ 次根。若改用 $Z=z_1v_0^a$，必须有 $ea\equiv1\bmod j$，从而 $Z^e=\varepsilon u^{(pm-1+ea)/j}Q$，与 [G5032](../ramification-traces-20261230/cyclicnormal80.md) 一致。下文直接用 $z_1$，从而保留每层整基的指数。模 $\varepsilon$ 后参数替换在 $z$ 次数上是幺三角的，行列式为一。

## G5096b　按互补的幂计算

用 G5094 的 $\ell=0$ 基，把 $z$ 改为 $z_1$。零次层的迹配对贡献 $k-1$。其余层只有 $i$ 与 $e-i$ 配对非零，每一块的 $\varepsilon$ 一次系数矩阵行列式有 $t$ 阶
$$
           k-1+\frac{pm-1+b_i+b_{e-i}}{j}.
$$
确实可先作 $z_1^e$ 方程的迹，再对 $u^k=t$ 取迹。上方与下方的迹只差因子 $j$，因为一般纤维上群自由。这样总共提取 $\varepsilon^{k(e-1)}$。[G5040](../ramification-traces-20261230/towerdisc80.md) 用 $Z$ 的幂基时，各层 $v_0$ 指数可以相差 $j$ 的倍数。
