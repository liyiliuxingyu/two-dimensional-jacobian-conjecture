# 同下标的两个系数只改变一个参数

## G4351a　从层指标改为参数差

使用 [G4267](../axis-contact-20261230/odddegree70.md) 至 [G4271](../axis-contact-20261230/separation70.md) 的一次判别式模型，$q=2d+1\ge5,\ p=qah+dh,\ \gcd(p,q)=1$。记
$$
 \begin{gathered}
 n=(2a+1)h+1=2M+\epsilon,\quad \epsilon\in\{0,1\},\quad C=\epsilon+\tfrac12,\\
 F=1+t+bt^2,\quad x=1-1/(4b),\quad b(4b-1)\ne0 .
 \end{gathered}
$$
取 $d+2\le i<q$，令 $\alpha=p/q,\ \delta=(q-i)/q,\ \alpha'=\alpha+\delta$。于是 $0<\delta<1/2$。若 $\alpha'$ 为整数，[G4270](../axis-contact-20261230/latesystem70.md) 的一列本来就为零，须另验相容性。以下均设 $\alpha'$ 非整数。

## G4351b　重算两个参数

由 [G4121](../punctured-chart-20261230/finitehyper68.md)，两个系数 $[t^n]F^\alpha,[t^n]F^{\alpha'}$ 同时消失等价于
$$
    H_M(A,C;x-1)=H_M(A',C;x-1)=0,\quad
         A=\frac{1+\epsilon}{2}+\frac h{2q},\qquad A'=A-\delta>0 .
$$
直接计算
$$
          2A-C=\tfrac12+h/q,\qquad
          2A'-C=\tfrac12+(h+2i-2q)/q .
$$
所以 G4347 给 $|x|<1$，等价于 $\operatorname{Re} b>1/8$。若 $2(h+2i)<3q$，第二个根却要满足 $|x|>1$，不可能。奇数性排除了等号。这里复查了前卷的参数换算。接下来不要求最后这个严格不等式。
