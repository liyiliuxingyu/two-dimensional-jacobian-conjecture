# 独立复查临界投影和外侧传递

## G590a　用 Euler 导子取代开根

重新证明 G588。取任意特征三的域，无须代数闭。记
$$
             \theta=z\,d/dz,\qquad \Pi=1-\theta^2 .
$$
对 $z^k$，$\Pi$ 乘 $1-k^2$，故恰好投影到指数被三整除的项。由于 $2zPP'=\theta(P^2)$，$\Pi(zPP')=0$。$A^3$ 的导数为零，故 $\Pi(A^4)=A^3\Pi A$。于是 (587c) 给
$$
                 A^3\Pi A+\Pi(\alpha zP+\lambda z^2 A-\mu z^3)=0 .
                                                               \tag{590}
$$
若 $\deg P\equiv2\bmod3$，仍如 G588a 先排除 $A=0$，再有 $n=2d,\ d\equiv1\bmod3,\ d\ge4$。因 $3d>n+1$，有 $\Pi A=0$。比较 (590) 的 $n+1$ 与 $d+2$ 次项，两者都为三的倍数，且 $n+1>d+2>3$。依次得 $\alpha=0$、$\lambda=0$，矛盾。这个证明连同前面的次数比较在 [Lean 文件](Reconstruction.lean) 中由 critical_scale 检验。

## G590b　外侧的纯多项式证明

在 (589) 中 $P\ne0$。写 $A^2/P=x/y$ 为互素分式，则
$$
                 y^2\theta P+x^2 P=0 .                       \tag{590a}
$$
互素性给 $y^2\mid P$。写 $P=y^2 V$，则 $y\mid\theta P$，除以 $y^2$ 的等式表明 $y\mid V$。故 $P=y^3 W$。特征三中 $\theta P=y^3\theta W$，于是 $W$ 也满足 (590a)。迭代下去，若 $y$ 非常数，非零多项式的次数会无限下降。因此 $y$ 是常数。

若 $x$ 非零，由 $\deg\theta P\le\deg P$，$x$ 也必为常数。故 $\theta P$ 是 $P$ 的常数倍。逐项比较得所有非零下标在剩余域中相等。Lean 的 all_exponents 对任意两个下标形式化了这一证明，包括互素分式的取得。两种复核都没有把三进赋值延拓、所有尺度的选取或上卷几何输入视作已机器验证。
