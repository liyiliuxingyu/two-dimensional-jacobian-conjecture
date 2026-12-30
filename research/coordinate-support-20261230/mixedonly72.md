# 三次首一性只允许一个混合项

## G4416a　最高次数为何不会相消

把 $f=a^2+Xa+c$ 代回。每项 $a^i f^j$ 关于 $a$ 的次数为 $i+2j$，首系数为一。若两项的这个次数相同，$j$ 的非零差记为 $l$，则 $iA+jB$ 的差为
$$
                            l(B-2A).
$$
因 $A\le-1,\ B\ge1$，绝对值至少三，违反 G4414。所以全部项的最高次数两两不同。由 $g$ 对 $a$ 首一三次及 G4415，唯一可能为
$$
                         g=af+c_0,\qquad c_0\ne0 .
$$
这是从完整 Laurent 方程的置换推得的，没有先设 $G$ 对 $f$ 一次。

## G4416b　把三个单位换为一个可变底

设 $v=af$，则 $g=v+c_0$。公共开集的环为
$$
               \mathbb C[v^{\pm1},(v+c_0)^{-1}, f^{\pm1}] .
$$
由 $v'$ 和 $v'+c_0$ 两个单位的差，对合必在 $v$ 上给一次分式 $\phi$，并有 $f'=A_0(v) f^\epsilon,\ \epsilon=\pm1$。$A_0$ 是穿孔底上的单位。由 $\eta\sim d\log a\wedge df=d\log v\wedge df$ 得
$$
          \mathcal J=\epsilon A_0(v)\frac{v\phi'(v)}{\phi(v)}
                      f^{\epsilon-1}
                  =C v^{e_a}(v+c_0)^{e_g} f^{e_f-e_a}.
$$
下文 $A_0$ 只表示这里的系数。
