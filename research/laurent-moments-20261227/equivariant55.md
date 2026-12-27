# 旋转同余也可以同时施加

## G2847a　循环群作用

取 $d\ge1$ 和整数 $\ell$，令 $\zeta^d=1$ 同时作用为 $s\mapsto\zeta s,\ w\mapsto\zeta^\ell w$。要求 $U,V$ 不变。假定首式满足这一条件，即
$$
       \zeta^P H(\zeta^\ell w)=H(w),\qquad
       \zeta^Q K(\zeta^\ell w)=K(w).
$$
由首项与 (2835a)，有 $P+\ell N\equiv Q+\ell M\equiv E+\ell\equiv0\bmod d$。各层的单项式 $t^j w^i$ 在 $F,G$ 中分别要求
$$
                  P-j+\ell i\equiv0,\qquad Q-j+\ell i\equiv0 .
$$
对 $F$ 的分数幂按首一项展开，$[t^h]F^{-r/N}$ 的每一项 $w^i$ 满足 $\ell(i+r)\equiv h$。因此 (2842) 只有在
$$
              j\equiv\ell(r_j-1)\pmod d                         \tag{2847}
$$
时能非零。边上 $\phi_k$ 也只有 $(a-\ell b)k\equiv0\bmod d$ 时可非零。这里 $a,b$ 沿用 G2844 的斜率记号。

## G2847b　没有隐藏的同余条件

只要这些限制满足，G2846b 中每次已完成一层后，可对该层在循环群上取平均。较低层已不变，所求方程在当层为仿射线性。横截留数不变，指定的边系数和 $I_j$ 或按上述同余不变，或应为零。故平均不损失已指定的条件，得全体相容的旋转解。

若两解均满足旋转条件且有相同的不变量，则 G2843 的唯一变换与每个旋转交换。因为用旋转共轭后仍保持二形式、正合性和次数界，并在同样的两解间作用。
