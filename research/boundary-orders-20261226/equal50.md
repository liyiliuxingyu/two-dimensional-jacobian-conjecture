# 逐块等式中的强制条件

## G2144a　取满时还保留首系数

若 $\sum_{P\sim *}e_P=n_c$，称该高度在这一块取满。令 $\ell_P$ 为 $W_*-W_P$ 的非零首系数，仅在 $P\not\sim *$ 时取。由 (2142a)、(2143) 得到
$$
 \begin{aligned}
     \sum_{P\sim *}a_P/D_P
        &=1/d_c+\sum_{P\not\sim *} a_P b(W_*-W_P),\\
     1&=|c|^{1/d_c}
       \left|\frac{pL_0}{\gamma}\right|^{pm/d_c}
       \prod_{P\not\sim *}|\ell_P|^{a_P}
       \prod_{P\sim *} C_{i(P)}^{a_P}.
 \end{aligned}                                                 \tag{2144}
$$
第二式来自普通原像的空积为一。即使阶数一致，首系数也要满足此式。

例如同高点只有一个，属于第 $i$ 条轴。此时 $e_i=n_c$ 且
$$
                   a_i/j_i\ge f_i d_i/d_c .
$$
若还有其他轴点则严格大于。这里 $a_i/j_i$ 正是该轴截断的不同旋转数。若它为一，整块只有这一个轴点。每条轴在每块上都有点，故整组也只有这一条轴，且 $f_i d_i=d_c$。

## G2144b　与原平面交数公式相容

在 G2133 的两类图中，取有一个固定截断的所有块。此处每个截断有 $d_c/d_0$ 块。确实 G469 的完整截断在轴点由同一共轭给出，G2124、G2125 和 G2128 保证它是 $\psi$ 的旋转，大圆在所有截断上传递。对匹配曲线取同一高度，令 $w\le h,\ z=0$。第 $i$ 轴每个相应高度有 $f_i$ 个轴点，$a_i$ 是该组 $T$ 的极阶。把 (2143a) 第二行相加再乘 $d_0w$，得
$$
       w+\sum_i a_i\left(f_i\mathcal B(\Gamma,\Gamma_i)
                              -\mathbf1_{\Gamma_i=\Gamma}/j_i\right).
$$
这就是第一行图的 $\eta_b+\mathbf1_{\Gamma_0=\Gamma}$ 或第二行图的 $\xi$。例如第一行图在 $x\to b$ 的全部计数由 G2122 给出 $\mathcal L$，而本组的 $d_c/d_0$ 块也恰有这么多次，所以没有遗漏别的趋向方式。
