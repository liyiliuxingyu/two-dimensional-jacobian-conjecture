# 直接限制整个层的次数

## G6150a　不要求所有轴浸入

由 G6149 取一层，
$$
               (F-M C_j)D_j^2\le M s T_j .
$$
因为 $(e_i-1)/e_i<1$，若记 $b=b_j$，则
$$
          T_j<\sum_{i\in j}(e_i-1)\le D_j/b,\qquad D_j\ge b .
$$
当 $F>M C_j$ 时有
$$
                b D_j< M s/(F-M C_j),\qquad
                b^2< M s/(F-M C_j).
$$
若每条轴指数二，则 $T_j\le D_j/(2b)$，可把右侧减半并允许等号。

## G6150b　正幂全为整数的层

$b_j=1$ 时记 $d_{\min}=\min_{i\in j}d_i f_i$，则 $T_j<D_j/d_{\min}$，故有
$$
                    d_{\min}D_j<M s/F,\qquad
                      d_{\min}^2<M s/F .
$$
对仅有一条真轴的该层，精确的单层式更强，直接约去 $(e-1)^2$ 得
$$
                         F e (f d)^2\le M s .
$$
这一条用 $e$ 代替 G6136 的 $B$，不需要所选行的单轴提升。若只知多轴组，则不能任意取其中一条改用单轴式。
