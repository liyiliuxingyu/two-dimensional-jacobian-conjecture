# 三形式的指数和符号

## G4487a　独立推导适用于一般 r 的式子

在平面上 $\eta$ 差常数等于 $da\wedge dw=a^{-r}da\wedge df$。在环境环面令
$$
         \xi=a^{1-r}f\,d\log a\wedge d\log f,\qquad
                          w_0=(1-r,1,1)^{\mathsf T}.
$$
有 $\xi\wedge dR=X^{w_0}d\log a\wedge d\log f\wedge d\log g$，因 $dG$ 的贡献为零。沿 $R=0$，$dR$ 变为 $C_0 X^u dR$。$\xi'$ 与 $\mathcal J\xi$ 的差含一个 $dR$ 因子，因为两者限制到切平面相同。因此在环境余切空间中，
$$
                 \mathcal J C_0 X^{u+w_0}=(\det N)X^{Nw_0}.
$$
从而 $e=Nw_0-w_0-u$。这是 [G4414](../coordinate-support-20261230/residue72.md) 在 $r=1$ 时的式子。指数等式用到的是乘法独立，不需要把 $g$ 当作独立超越元。

## G4487b　直接的符号检查

在 $a,f$ 的二元函数域中，$d\log g=(aG_a/g)d\log a+(fG_f/g)d\log f$。把这个式子代入前两个变换后的对数微分，得到以向量 $( -aG_a,-fG_f,g)$ 对应的二阶子式展开。其第三项为正号，与 $\xi\wedge dg$ 的顺序一致。对合换一次方向时 $\det N$ 可以为负一，常数中必须保留该符号。

下面把这个体积计算与 $Ne=-e$ 和固定曲线的等式合用。对负的 Laurent 指数，不能只用其中一条。
