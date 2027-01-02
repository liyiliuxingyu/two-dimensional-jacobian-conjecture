# 用形式对数算奇点处的损失

## G3384a　压去一个权方向

在 G3383 的 Laurent 级数域中，把 $P,Q,w$ 各自除以幂次和非零首系数，所得主单位取形式对数，依次记为 $x_1,x_2,x_3$。置 $c=\deg w$，并令
$$
                 X=x_1-(p/q)x_2,\qquad
                 Y=x_3-(c/q)x_2 .
$$
此后 $G$ 及各导数均在上述形式序列取值。把 $F$ 乘 $\tau^M\exp(-M x_2/q)$，得到 $G+N=0$，其中 $N$ 是第五项经同样归一化后的值。记
$$
          D=M-\deg Z_*>0,\qquad
          \operatorname{ord}N=D,\qquad \deg R_*=L-D\ge0 .
$$
$A,J,J_2$ 作同样归一化后分别为
$$
     G_X+a_*N,\qquad G_Y+k_*N,\qquad G_{YY}+k_*^2 N .
$$
这是逐项代入的等式。并未将最高次数的选取与微分次序互换。

## G3384b　一阶和二阶分开估计

令 $r=\min(\operatorname{ord}X,\operatorname{ord}Y)$。二者不能同时为零级数，否则 $G=0$，与 $N\ne0$ 矛盾。故 $r$ 是正整数。由于常数项与一次项全零，$D\ge2r$。归一化的 $J$ 阶为 $L\ge D$，所以 $G_Y$ 阶至少 $D$。Hessian 可逆给出
$$
          \min(\operatorname{ord}G_X,\operatorname{ord}G_Y)=r .
$$
确实，取 $X,Y$ 在 $r$ 阶的非零向量，梯度在这一阶的向量就是 Hessian 作用的结果。于是 $G_X$ 阶恰为 $r$，$\deg(A/J)=L-r$。
