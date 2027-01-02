# 四次首系数与一次增长的中心

## G5150a　一个具体次数对的排除问题

仍取 [G4956](../shift-relations-20261230/quadraticagain79.md)。本组将排除 $j=2,z=1$。这组次数有 $s=3,\ \mu=8,\ t=2$，前面的分量结论未覆盖。由 [G4792](../adjacent-coefficients-20261230/shortrem77.md) 第一种缩放，可令 $A=wC,\ h=wH$，$C(0)=H(0)=1$。暂不规定无穷比值。写
$$
              C=1+a w+b w^2+d w^3,\qquad d\ne0 .
$$
将 $CH+3wC'H-2wCH'=1$ 从一次比较到五次，每次 $H_i$ 的系数为 $1-2i$，唯一决定 $H$。剩下的六次与七次式分别给
$$
             4abd-3b^3+24d^2=0,\qquad 12ad-5b^2=0 .
$$

## G5150b　最高两系数实际上只有一类

消去 $a$ 得 $b^3=18d^2$。令 $\lambda=d/(2b)$，则 $a=15\lambda,\ b=72\lambda^2,\ d=144\lambda^3$。在 [G4792](../adjacent-coefficients-20261230/shortrem77.md) 的第二种缩放中取 $\eta=\lambda^{-1}$，即可用 [G5076](../ramification-traces-20261230/evensample80.md) 的唯一一组
$$
   \begin{aligned}
    C&=1+15w+72w^2+144w^3,\\
    H&=1+60w+768w^2+4608w^3+13824w^4+18432w^5.
   \end{aligned}
$$
该缩放保持 $j,z$ 与 $c\ne0$，但允许改变 $c$ 的数值。这个归一化也适用于 $j=2$ 的其他 $z$。
