# 只在一个连通部分上取系数

## G3732a　收敛提升

在 $C_N$ 避开上述穿孔的任意紧集，把 $(\xi,\eta)$ 换成
$$
                (\xi',\eta')=(h^f\xi,h^{-j}\eta) .
$$
要求实际 $\varepsilon^{pW}U=1$，取 $h$ 趋于一的解。由 G3730 的加权导数和隐函数定理，解在每个紧集上一致存在、唯一，并在邻域内全纯。不同紧集的解在共同部分以芽的意义相同。各次系数通过除以常数 $-pW$ 求得，属于 $C_N$ 的函数域。

令 $\Omega=UV$。代入提升后得有限极部的收敛 Laurent 展开，各系数为 $C_N$ 上亚纯函数，因 $U,V$ 为 $t,v$ 的有理函数且截断有限。紧集上可逐项求导。最高可能极阶为 $SW$，$V$ 在此首面各点的相应系数非零。

## G3732b　外积确定首个变系数

在 $C_N$ 上取局部参数，沿曲线的微分记为 $d_C$。因 $U=\varepsilon^{-pW}$，有
$$
 dU\wedge dV=-pW\,\frac{d\varepsilon}{\varepsilon}\wedge d_C\Omega .
$$
另一方面，从 $d\,dr/r\wedge dw$ 代入提升，$d\varepsilon/\varepsilon$ 之后最高可能极项为
$$
 d\,\varepsilon^{-j}(f\,d_C\eta+j\eta\,d_C\xi/\xi)
             =d\,\varepsilon^{-j}\eta\,d_C T/T .
$$
这里 $h=1+O(\varepsilon)$，故其修正项不影响所取系数。高于 $j$ 的各极项系数均为常数，因为 $C_N$ 连通。$\varepsilon^{-j}$ 的系数 $\Psi$ 满足
$$
                   d_C\Psi=-\frac{d}{pW}\eta\,d_C T/T .        \tag{3732}
$$
它非常值。各部分的更高常数项此时不必相同。
