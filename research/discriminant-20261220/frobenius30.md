# 这一层约化有无限多个真实解

## G622a　从九次幂到偶数次 Frobenius

不能把 G621 的单位理想外推。对任意 $j\ge1$ 取
$$
       M=3^{2j},\quad l=(M-1)/2,\quad
         \epsilon^2=-1,\qquad H=\epsilon z(\epsilon z-1) .
$$
回到换号前的 (620)，直接置
$$
    t=H^{(M-1)/4},\quad v=-\epsilon t,\quad
               q=(\epsilon z-1)^M,\qquad p=-\epsilon q .
$$
这些多项式已定义在九元域中。$q+1=(\epsilon z)^M$，故 $q(q+1)=H^M$。另一方面 $(-\epsilon)^3=\epsilon$，$z(\epsilon+z)=-H$，所以 $t(zv^3+z^2t^3)=-H^M$。$pt=qv$ 及所有次数、原点条件也成立。还可回到 G591 的原微分式。
$$
 A_{\rm crit}=zv^3+z^2t^3=-Ht^3,\qquad
       P_{\rm crit}=p^3+zq^3=(\epsilon+z)q^3 .
$$
于是 $P_{\rm crit}'=q^3$，直接有
$$
       zP_{\rm crit}(P_{\rm crit}'+1)=-H^{3M+1}=-A_{\rm crit}^4 .
$$
特别 $\deg A_{\rm crit}=(3M+1)/2$。程序在 $\mathbb F_3[\epsilon,z]/(\epsilon^2+1)$ 中另核对 $M=9,81$ 的全部等式。

## G622b　这种解遗漏哪些约束

首个例子为 $l=4$，正接在 G621 之后。但 $P_{\rm crit}(0)=-\epsilon\ne0$。所以它不能用于 G591 中 $P_{\rm crit}(0)=0$ 的子情形，尤其不能用于奇重型。对于一般混合型，它只满足这一层剩余域方程。是否存在满足前一卷全部尺度约束的提升，必须另证。这里没有得到特征零 (578a) 的解，更没有给出二维雅可比猜想反例。
