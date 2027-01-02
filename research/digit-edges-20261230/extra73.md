# 升高整除的幂同时消掉一种指数

## G4469a　保留共同因子的次数

给任意整数 $m$ 及正整数 $h$，记
$$
            D=\theta-m,\qquad
        W_4=F(\theta-2m+h)W-3W D F .
$$
由 G4468 写 $W=B^3 w$。代入 $F=Bf$，含 $\theta B$ 的两项完全相消，得
$$
       W_4=B^4\big(f(\theta-2m+h)w-3w(\theta-m)f\big).
$$
所以 $B^4\mid W_4$。以后选择 $m,h$ 使 $W$ 中某些需要消去的低权项的次数都同余于 $2m-h$。

## G4469b　与下边的结合

设 $\sigma$ 是 $B$ 的一条下边对应的权，即 G4464 的 $\widehat B$ 次数正。于是 $\sigma$ 也是 $F,G$ 的下边权。若能证明
$$
                I(W)=c T^a I(F)I(G),\qquad c\ne0 ,
$$
则由乘法性，$\widehat B^3$ 整除 $\widehat F\widehat G$。但 $\widehat B$ 的任一不可约因子，在右边由 G4465 至多出现两次，矛盾。

同理若 $I(W_4)=c T^a I(F)^2 I(G)$，则出现四次与至多三次的矛盾。这些表示都要求右端非零。若预计的首项消失，就需要更高权的检查。
