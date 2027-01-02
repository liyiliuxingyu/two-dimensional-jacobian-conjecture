# 两个有理参数的分离结论

## G4445a　可按分母交换次序

由 G4433 至 G4444 得到以下手写证明。设 $\pi\ge5$ 为素数，
$$
        M=c\pi^b,\quad b\ge1,\quad 1\le c\le(\pi-1)/2,\quad
        C\in\{1/2,3/2\}.
$$
若 $A,A'$ 为不同的有理数，且至少一个在最简分数的分母中含 $\pi$，则
$$
          \gcd_{\mathbb Q[X]}(H_M(A,C;X),H_M(A',C;X))=1 .
$$
确实交换两数可使 $\nu(A)\le\nu(A')$。G4434 先处理严格不等。等号下，G4442 处理归一化单位有相同余数，G4444 处理余数不同。结论等价于在复数域无共同根。不要求参数为正、根为实数或每个多项式都不可约。

## G4445b　一次判别式的后段层

在 [G4351](../quartic-support-20261230/shiftsetup71.md) 的非整数指数情形，若 $\pi\mid q$，则 $qA=q(M+\epsilon)-p$ 与 $q$ 互素。满足上述下标条件即能排除该层的共同根。[G4270](../axis-contact-20261230/latesystem70.md) 的两列可逆。

以 $q=\pi=5$ 为例。取 $b$ 为任意正偶数，
$$
   n=4\cdot5^b,\quad M=2\cdot5^b,\quad a=1,\qquad
   h=(n-1)/3,\quad p=7h,\quad \ell=(n+2)/3 .
$$
此时 $n\equiv1\bmod3$，$h,\ell$ 为正整数。$p\equiv1\bmod5$，唯一的 $i=4$ 有 $\alpha'$ 非整数。并且 $k=3\ell-2=n>1$，$n/k=1\equiv a\bmod3$，满足 [G3912](../volume-form-20261230/critical66.md) 所列整除关系。此例给出一族超出纯素数幂的整数数据，未断言相应曲面存在。
