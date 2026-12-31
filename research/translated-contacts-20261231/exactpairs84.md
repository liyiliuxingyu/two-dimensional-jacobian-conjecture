# 任意多个结点都能达到等号

## G5347a　两个不可约水平集

令 $C_0=2,\ C_1=x,\ C_{i+1}=xC_i-C_{i-1}$。取 $m\ge1,\ n=2m+1$，考虑
$$
      F=C_n(x)-y^2,\qquad
      Q_\epsilon=\frac{C_{m+1}-\epsilon C_m}{x-2\epsilon},
                           \qquad \epsilon=\pm1 .
$$
由 $C_i(u+u^{-1})=u^i+u^{-i}$ 得 $Q_\epsilon$ 为首一 $m$ 次多项式，且
$$
           C_n-2\epsilon=(x-2\epsilon)Q_\epsilon^2 .
$$
$Q_\epsilon$ 的根由 $u^n=\epsilon,\ u\ne\epsilon$ 按 $u,u^{-1}$ 配对给出，恰有 $m$ 个不同根，不含 $2\epsilon$。两个根集不交。由求导与首项还得 $C_n'=n Q_+Q_-$。

## G5347b　本原参数与全部临界点

$F=2\epsilon$ 的本原参数是
$$
          x=v^2+2\epsilon,\qquad y=vQ_\epsilon(v^2+2\epsilon).
$$
在一般点由 $v=y/Q_\epsilon(x)$ 恢复，因式中 $x-2\epsilon$ 不是平方，曲线不可约。每个 $Q_\epsilon$ 的根处 $y=0$ 给两个不同切向的光滑支，恰为普通结点。其他点由梯度检验光滑。两条曲线不交，各有 $m$ 个结点，所有 $2m$ 个临界点都在这两个水平集上。

这个族说明 G5345 在一般平面曲线中不能加强为不交时无奇点。给出的 $F$ 是曲线族的定义函数，临界点明确存在，不能把它当作常雅可比多项式对的一个坐标。
