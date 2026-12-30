# 改写成同一序列的两项

## G4121a　有限二项和

设 $z=1/(4b)$，并记 $(u)_i=u(u+1)\cdots(u+i-1)$，$(u)_0=1$。定义
$$
            P_j(z)=\sum_{i=0}^j
                  \frac{(-j)_i(d)_i}{(C)_i i!}z^i .
$$
对 $\theta=j+\epsilon-d$，直接取二次式的系数得
$$
 [t^{2j+\epsilon}]F^\theta=
       \binom{\theta}{j+\epsilon}\binom{j+\epsilon}{j} b^j P_j(z).
$$
确实取 $j-i$ 个 $bt^2$ 和 $2i+\epsilon$ 个 $t$，除以 $i=0$ 的项，分母用 $(2i+\epsilon)!=4^i i!(C)_i$，即得。因 $\theta$ 非整数，前因子非零。于是
$$
                 P_M(z)=P_{M-r}(z)=0,\qquad z\ne0,1 .
$$

## G4121b　导出递推

在形式变量 $v$ 中，交换每个系数内的有限求和可得
$$
     \Phi(v)=\sum_{j\ge0}\frac{(C)_j}{j!} P_j(z)v^j
                 =(1-v)^{d-C}(1-(1-z)v)^{-d}.
$$
具体地，先固定 $i$，令 $j=i+k$，对 $k$ 求和给 $(1-v)^{-C-i}$，再对 $i$ 用二项式级数。对 $\Phi$ 求导，乘去两个一次分母并比较 $v^j$，得到
$$
 (j+C)P_{j+1}=\big(2j+C-(j+d)z\big)P_j-j(1-z)P_{j-1}.
$$
$j=0$ 时末项按零处理，$P_0=1$。相邻两项不可能同时为零。
