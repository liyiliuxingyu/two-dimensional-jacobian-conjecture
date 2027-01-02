# 八次式的平方与五次式的立方

## G7491a　由八次式的平方开出固定分支

由 [G7489](orderform111.md) 和 [G7490](integralshift111.md)，取 $r=2,s=3,m=12$，得
$$
                         f^2\equiv g^3\pmod {t^{13}} .
$$
在 $\mathbb C[[t]]$ 中取 $H=g^{3/2}$ 且 $H(0)=1$。因 $f+H$ 的常数项为二，是单位，故 $f\equiv H\bmod t^{13}$。反向也有 $g\equiv f^{2/3}$，同样须固定常数项一。下面只用从五次式计算八次式的方向。

## G7491b　只用多项式也可判定

令 $H_*$ 为 $H$ 截至十二次的多项式。此时 $H_*^2\equiv g^3\bmod t^{13}$。用 $t$ 与 $f+H_*$ 互素，直接在多项式环可得
$$
            t^{13}\mid f-H_*,\qquad
            [t^i]H_*=0\quad(9\le i\le12) .
$$
[形式文件](ContactGap.lean) 的 $\mathrm{orderThirteen}$、$\mathrm{sameSquare}$ 和 $\mathrm{fourGaps}$ 对应这些步骤。其前提含截断平方同余，实际截断的系数由下一章的有理递推与二项式两种方法重算。
