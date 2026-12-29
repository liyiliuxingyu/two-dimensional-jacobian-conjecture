# 第一个负次系数在轴上非零

## G3141a　沿第一目标反解

在 $\rho=0$ 处取 $a(\rho)=\mathcal N(\rho)^{-1/W}$ 的常数项一的分支。引入大参数 $z$，唯一反解
$$
       F(H,\rho)=c_U z^{Wp},\qquad H=a z+b+O(z^{-1}) .
$$
除去最高幂后首根单纯，因此各系数在 $\rho=0$ 处正则。换元 $y=a z$ 后方程右边是 $c_U\mathcal N^p y^{Wp}$，首项为 $H=y+\cdots$，故逐次反解时关于 $y$ 的系数全在 $\mathbb C(\rho)$ 中。于是 $G$ 代入后每个 $z^j$ 的系数都在 $a^j\mathbb C(\rho)$ 中。

固定 $z$ 对 $\rho$ 求导，利用 (3140a) 得
$$
  \left.\partial_\rho G\right|_z
       =\frac{K}{Wp c_U}\rho^{e-1} z^{1-Wp} H H_z .          \tag{3141}
$$
高于 $z^{2-Wp}$ 的系数均为常数。若这种常数非零，则 $a^j$ 为有理函数，由 $\mathcal N$ 在每个未分歧根处重数为 $L$，必有 $3\mid j$。若另有横截四次标记，则 $6\mid j$。

## G3141b　系数不能在零处消失

置 $c=K/(Wp c_U)$。把 $z^{2-Wp}$ 的系数写成 $a^2 Y$，其中 $Y$ 有理，得
$$
              Y'-\frac2W\frac{\mathcal N'}{\mathcal N}Y
                               =c\rho^{e-1}.                 \tag{3141a}
$$
$Y$ 在普通有限点没有极点。在 $\mathcal N$ 的任一根，若 $Y$ 有极点，导数与对数导数项的最低项系数之和含因子 $-\nu-2\lambda_i/W\ne0$，其中 $\nu>0$ 为极阶，矛盾。故 $Y$ 是多项式，且必须在这些根处消失。

若 $Y(0)=0$，由微分方程它在那里恰有 $e$ 阶零。而
$$
             2\deg\mathcal N/W=2R-2m/\Delta<e .
$$
所以在无穷处首项不能消失，迫使 $\deg Y=e$，从而 $Y$ 只能是单项式。这与它还有非零根矛盾。故所求系数在 $\rho=0$ 非零。
