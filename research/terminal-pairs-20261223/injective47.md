# 一个有限和在单位根上的单射性

## G1852a　实部决定余弦

在 $Z^w=1$ 下令
$$
      A_Z(t)=\sum_{j=1}^{w-1}Z^j t^{j-1}
                =\frac1t\left(\frac{1-t^w}{1-tZ}-1\right),
                    \qquad 0<t<1 .
$$
对 (1851) 的第二项换下标 $j\mapsto w-j$，得到精确积分
$$
            f(Z)=\int_0^1 (A_Z(t)+t^x\overline{A_Z(t)})\,dt .
$$
写 $v=\operatorname{Re} Z$，则
$$
    \operatorname{Re}\frac1{1-tZ}
                 =\frac{1-tv}{1-2tv+t^2},\qquad
    \frac{\partial}{\partial v}\frac{1-tv}{1-2tv+t^2}
                 =\frac{t(1-t^2)}{(1-2tv+t^2)^2}>0 .
$$
故实部严格随 $v$ 增加，比较积分只须在 $0<t<1$ 上逐点比较，没有在端点交换微分与积分。

## G1852b　虚部决定共轭方向

同时有
$$
         \operatorname{Im} f(Z)
           =\operatorname{Im} Z
             \int_0^1\frac{(1-t^x)(1-t^w)}
                                 {1-2tv+t^2}\,dt .
$$
对 $Z\ne1$，该积分严格为正，因为 $x>0$。故在非一的 $w$ 次根中 $f$ 单射，(1851) 给出 $X=Y$。这就是说 $(a/b)^g$ 的阶整除 $H$。它大于一，特别 $H>1$。还需要检验一个非零剩余类。
