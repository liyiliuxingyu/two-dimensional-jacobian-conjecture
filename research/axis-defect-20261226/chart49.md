# 远支的共同局部坐标

## G2056a　按首根分组

仍取 G317 的 $p,q$ 两个权和首式 $A(k),B(k)$。在 $T=0,\ x=1/Z=0$ 附近，改用
$$
          s=1/w,\qquad k=L/w^r,\qquad
          T=s^r/k,\quad x=\frac{sT^m}{1+s\Phi(T)} .           \tag{2056}
$$
这里最后两式定义以 $(s,k)$ 为坐标的一张局部图，$k$ 在非零首根 $\kappa$ 附近。$s,k$ 是在原图上取的有理函数，不主张在原点双正则。G325 的远支标号恰为
$$
      A(\kappa)^q B(0)^p=B(\kappa)^p A(0)^q,\qquad \kappa\ne0 .
$$
每个这样的标号分别给 $\mathcal B,\mathcal E$ 各一条远支，可能分给各自不同的全局分量。因为 $p,q$ 互素，$u=w/W$ 的首系数由 $\kappa$ 唯一确定。

## G2056b　远图到目标的局部可逆性

写 $X=s^{-p}\widehat A(s,k),\ Y=s^{-q}\widehat B(s,k)$。权界使两新函数正则，模 $s$ 等于首式。置
$$
              a=X^{-1/p}=s\,\widehat A^{-1/p},
                     \qquad b=Y a^q=\widehat B\,\widehat A^{-q/p}.
$$
在各 $\kappa$ 选非零常数项的根，使 $b(0,\kappa)$ 等于同一个数 $b_*$，这个数由 $k=0$ 的一个选根固定。可行性来自上式的 $p$ 次幂相等及 $(p,q)=1$，且每处选择唯一。对 $k$ 求 $b(0,k)$ 的导数，由 G317 的
$q A'B-pAB'=\epsilon k^{Nn}$ 得非零。又 $a_s(0,\kappa)\ne0,\ a_k(0,\kappa)=0$，故 $(a,b-b_*)$ 是这张远图的正则局部参数。下文先在这张图上算接触，再换回 $(T,x)$。
