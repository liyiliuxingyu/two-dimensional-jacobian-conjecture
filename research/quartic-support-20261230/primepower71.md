# 当下标的一半取整为素数幂

## G4362a　两端的精确赋值

仍取 G4359 的 $\pi\mid q$，这次不要求它整除 $p-i$。设 $M=\pi^b,\ b\ge1$。将 $G$ 中 $Z^{M-k}$ 的系数记为 $a_k$。按公式有
$$
  \operatorname{ord}_\pi a_k=
      \operatorname{ord}_\pi\binom Mk+
                \operatorname{ord}_\pi(C+M-k)_k .
$$
特别 $a_0$ 为单位。$2C,2(C+1),\ldots,2(C+M-1)$ 为 $M$ 个连续奇数。每个 $\pi^i,\ 1\le i\le b$ 恰整除其中 $M/\pi^i$ 个，且最大数 $2M+1<\pi^{b+1}$。所以
$$
          \operatorname{ord}_\pi a_M=(M-1)/(\pi-1)=D,\qquad
                         \gcd(D,M)=1 .
$$

## G4362b　二项系数中的全部付出

若 $0<k<M$，则 $\operatorname{ord}_\pi\binom Mk=b-\operatorname{ord}_\pi k$。确实 $\binom Mk=(M/k)\binom{M-1}{k-1}$，后一二项系数是单位，因为模 $\pi$ 有
$$
      (1+T)^{M-1}\equiv(1+T^M)/(1+T)
                        =\sum_{j=0}^{M-1}(-T)^j .
$$
此外，任意 $k$ 个相邻的步长二奇数里，$\pi^i$ 至少整除 $\lfloor k/\pi^i\rfloor$ 个。故 $\operatorname{ord}_\pi(C+M-k)_k\ge\operatorname{ord}_\pi k!$。
