# 两个首一多项式的反演

## G1154a　消去原来的高次坐标

固定 $s\ne0$。记 $\eta=(f^A g^B)^{1/(RD)}$，首项为 $v$。由 (1146)，$\eta=v+O(v^{-1})$。因 $P_{n-1}=0$，有 $Z=\eta(1+O(v^{-2D}))$。故按次序指定 $2D$ 个自由的 $\Gamma$，等价于先指定 $\sigma_D$ 再指定
$$
     C(\eta)=\frac{f(v(\eta))g(v(\eta))}{\eta^{2D}}
          =1+\sum_{i=1}^{2D-1}\gamma_i\eta^{-i}+O(\eta^{-2D}) .
$$
确实由 (1145)，$H_*(Z^D)-V=\sigma_D Z^{-N}fg+O(v^{-N})$，且把 $Z$ 换为 $\eta$ 的相对误差不会进入这 $2D$ 项。具体有 $\Gamma_{N-2D-1+i}=\sigma_D\gamma_i$，取 $\gamma_0=1$。

## G1154b　再换一次根

由 $f^A g^B=\eta^{RD}$ 得
$$
        f=\eta^D C^{-B/\delta},\qquad
        g=\eta^D C^{A/\delta} .
$$
记 $w=f^{1/D}$，则 $w=\eta C^{-B/(D\delta)}$，$g/w^D=C^{R/\delta}$。所以指定 $\gamma_1,\ldots,\gamma_{2D-1}$ 等价于指定
$$
               g-f=\sum_{i=1}^{2D-1} e_i w^{D-i}
                                      +O(w^{-D}).              \tag{1154}
$$
变换逐项三角，$e_i$ 等于 $(R/\delta)\gamma_i$ 加上更早各项的多项式。因为在 $C^{R/\delta}-1$ 中没有常数项，反解 $\eta(w)$ 时当前次的修正不会提前进入。
