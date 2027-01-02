# 临界层的算子恰好是导数

## G7799a　禁止继续除以 L

当 $i=S$，$L=0$。[G7713](../six-layers-20270102/auxseries113.md) 给
$$
                  \mathcal L_S(U,V)=(uAV-vDU)' .
$$
因为 $3S\equiv2\bmod n$，允许的横次同余于负一。$n\ge4$，所以没有零次。记 $T=p^n$，
$$
  A=p\phi(T),\quad D=p\psi(T),\quad
      U=p^{n-1}U_*(T),\quad V=p^{n-1}V_*(T).
$$
$U_*,V_*$ 的次数分别至多 $m-1,b-1$。辅助多项式为 $p^n(u\phi V_*-v\psi U_*)$。

## G7799b　首式互素消去核

由 [G7728](inputsplit114.md) 的首式微分关系，$\phi,\psi$ 常数项均非零，且它们没有公共根。故二者互素。若 $u\phi V_*=v\psi U_*$，则 $\phi$ 整除 $U_*$，由次数界 $U_*=0$，继而 $V_*=0$。定义域维数 $m+b=N$，值 $u\phi V_*-v\psi U_*$ 在至多 $N-1$ 次的空间内，故此映射为同构。

最后对 $p^{nj}$ 求导，$1\le j\le N$，所得 $nj p^{nj-1}$ 构成目标空间的基。因此临界层可对任意允许右端唯一求解。
