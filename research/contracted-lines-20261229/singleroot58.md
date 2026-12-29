# 小次数余因子迫使导数只有零点零

## G3198a　对两个消元式同时取余

沿用 G3197。由 $D S_0=T^{n-1}$，任意非零数 $\mu$ 都使 $S_0,D$ 在模 $T-\mu$ 的环中为单位。用
$$
 \begin{aligned}
       S_0 C_0(T)&=T^{n-1}(n C_0(T)-T C_0'(T))+X' W(T),\\
       S_0 B_0(T)&=T^{n-1}(n B_0(T)-T B_0'(T))-Y' W(T)
 \end{aligned}
$$
可知，若 $W(\mu)=0$，则对 $F=B_0,C_0$ 同时有
$$
             F(\mu)\equiv D(nF(\mu)-\mu F'(\mu))
                                               \pmod{T-\mu} .
$$
因 $B_0,C_0$ 互素，至少一式左边非零。于是 $D$ 模 $T-\mu$ 同余于一个常数。由 $0<\deg D<d$ 矛盾。这里对整个主理想取余，未假定 $T-\mu$ 无重因子。

## G3198b　唯一可能的两个系数

故 $W$ 是次数 $b+c-1$ 的单项式。$B_0/C_0$ 给出次数 $b$ 的射影直线映射，在任一点的局部次数至多为 $b$。其在零处的分歧量为 $\operatorname{ord}_0 W$，分母为零时改用倒数。因此 $b+c-1\le b-1$，即 $c=0$。再由 $W$ 的形式知 $B_0$ 是 $T^b$ 的非零常数倍加一个常数。

原方程因此可写成
$$
          T^n+Z T^b+H=0,\qquad
              \binom{Z}{H}=
              \begin{pmatrix}\beta_1&\beta_2\\
                              \gamma_1&\gamma_2\end{pmatrix}
              \binom X Y .                                   \tag{3198}
$$
常数矩阵可逆，$\deg Z=i d,\ \deg H=n d,\ i=n-b>0$。取导并消元得
$$
       Z=\frac{T^i(1-nD)}{bD},\qquad
                   H=\frac{T^n(iD-1)}{bD} .                  \tag{3198a}
$$
若 $b=1$，斜率 $(\beta_1 T+\gamma_1)/(\beta_2 T+\gamma_2)$ 为分式线性变量。令此变量为 $w_*$，则 $T^n/(\beta_2 T+\gamma_2)$ 是 $w_*$ 的非仿射有理函数，因为三式线性无关。移项后由 [G3172](../projection-gap-20261228/twoexceptional57.md) 已排除，非零符号可吸收。下文取 $b\ge2$。
