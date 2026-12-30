# 纤维变换没有自由参数时的外积

## G4298a　系数不能依赖不同的超越元

以 $b,f$ 为有理坐标，有
$$
            db\wedge dw=\frac{db\wedge df}{H(b)} .
$$
若 G4297b 的三个缺点条件成立，则
$$
            C f^e=-\frac{D}{f^2}
                          \frac{H(b)\phi'(b)}{H(\phi(b))} .
$$
左边乘 $f^2$ 后属于 $\mathbb C(f)$，右边乘 $f^2$ 后属于 $\mathbb C(b)$。二者交为常数域，违反 $e+2>0$。这就证明了 G4297 的断言。

同样地，若换成 $\sigma^* f=\psi(f)$，$\psi$ 为任意一次分式，只要行列式是 $f$ 的函数，它就必须是 $\psi'(f)$ 的非零常数倍。

## G4298b　在单支撑分支中应用

在 G4288 中，若 $E$ 仅有一项，就有 $f^\iota=D/f$，$\mathcal J=Cf^e$。更换平面坐标的 Jacobian 为非零常数，故可用 G4297。

若 $H$ 没有根，$f$ 是坐标，由 [G4028](../conjugate-axis-20261230/parallelend67.md) 排除。若只有一个不同根，平移 $b$、缩放 $w$，得 $f=b^k w+g(b)$，且 $g(0)\ne0$，否则 $f$ 可约。$k=1$ 用 [G4030](../conjugate-axis-20261230/cylinder67.md)，$k\ge2$ 用 [G4096](../punctured-chart-20261230/summary68.md)。故在这些前提下已排除任意坐标中对一个变量为一次的单支撑。此处三个缺点的判据仅承担原来尚未处理的多根情形。
