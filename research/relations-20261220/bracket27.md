# 二次扩张中的雅可比因子

## G532a　只在两组常数纤维上取阶

继续取情形 I。对 (531a) 的 $Z$，定义
$$
                     J_U=\{U,H\},\qquad T_0=J_U/Z .
$$
本章 $T_0$ 是源上的有理函数。因 $U,H$ 代数无关，$J_U\ne0$。有
$$
 \begin{aligned}
         L(H)T_0&=2\{Z,H\},\\
         T_0^{-1}&= Z\,\partial_H V
                       \in\mathbb C[U,H,Z,1/B(H)] .
 \end{aligned}                                                  \tag{532}
$$
第一式对 $Z^2=D$ 取与 $H$ 的括号。第二式在 $F$ 内固定 $U$ 求导。$\partial_H$ 是 $\mathbb C(U,H)$ 上导子的唯一延拓，$\{U,-\}=J_U\,\partial_H$，且 $\{U,V\}=1$。由
$$
                V=\frac{E Z-A}{2B},\qquad
                Z\,\partial_H Z=\tfrac12\partial_H D
$$
得到环包含。故 $T_0$ 的极因子只可能在 $L(H)=0$，零因子只可能在 $B(H)=0$。

在 $H=\beta$ 的一个不可约分量 $C$ 上记 $k=\operatorname{ord}_C(H-\beta)$。有
$$
           \operatorname{ord}_C J_U=
           \begin{cases}
                k-1,& U|_C\text{ 非常值},\\
                k,& U|_C\text{ 为常数}.
           \end{cases}                                         \tag{532a}
$$
第一行在曲线一般点写 $H-\beta$ 为局部方程的 $k$ 次幂乘单位，$U$ 的切向微分非零。第二行正是 G518b 复查的 G514a。若 $j=\operatorname{ord}_C Z>0$，同样的局部求导给
$$
                    \operatorname{ord}_C\{Z,H\}\ge j+k-1 .
                                                               \tag{532b}
$$
这个下界保留了两个微分的首个法向项相消。

## G532b　极组给出严格正的零阶

记 $d_Z=(q+\ell)/2$。在任一极组以超越 $z$ 取阶，有
$$
            \operatorname{ord}_t Z=-d_Z\lambda,\qquad
            \operatorname{ord}_t T_0=(p-1+d_Z)\lambda>0 .
                                                               \tag{532c}
$$
确实 (529) 代入终式给 $\kappa W^\ell(\Phi-X_c W^q)$，非零。换坐标 $x=X(t)+t^e z,\ y=t^{-1}$ 计算 $J_U$，两项的首行列式是非零常数乘
$$
              t^{1-e-(q+1)\lambda}
                         (q\Phi W'-\Phi' W) .
$$
$1-e=S\lambda$，括号非零因 $\Phi/W^q$ 非常值。所有求导均在同一开根后的 Laurent 展开中进行。特别 $T_0$ 不可能是非零常数或 $H$ 的非零多项式，因为 $H$ 在这张图上有极点。
