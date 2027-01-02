# 局部幂零性的一条必要等式

## G3900a　在首式上再取一点的阶

若输入首式为 $A^\rho F(z)$，则 $D_t$ 的预期首式为
$$
 A^{\rho-H}\frac{-hTF'-\rho T'F}{J_0},
            \qquad H=h+1+(N+1)r .
$$
这里 $dA\wedge dY=A^r dA\wedge dz$。在某有限 $z_0$，令
$$
   u=\operatorname{ord}T,\qquad v=\operatorname{ord}J_0,\qquad
                                  i=\operatorname{ord}F .
$$
即使点本身在首式分母上，也只在 $\mathbb C(z)$ 中求阶。若 $\rho u+h i\ne0$，分子最小阶项不消，得到新的阶 $i+u-1-v$。因此连续成功 $s$ 次之后，下一次试验的乘子为
$$
     \rho u+h i-
         s\big((1+(N+1)r)u+h(1+v)\big).                     \tag{3900}
$$
式中 $\rho,i$ 仍是初始值。

## G3900b　必要而非充分

若初始输入在 $\mathcal O(X)$，必存在某个非负整数 $s$ 使 (3900) 为零。否则对每个 $s$ 归纳，得到任意次导数都有指定非零首项，与 $D_t$ 局部幂零矛盾。

乘子消失只说明在 $z_0$ 的预期最低项抵消，并不能保证此时整个导数为零。因此后文只用存在某个整数，绝不指定它为输入的实际纤维次数。不同的点可以给出不同的整数。
