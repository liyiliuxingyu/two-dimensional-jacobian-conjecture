# 素数整除任意下标时的分离

## G4475a　先给更一般的次数限制

设 $\pi\ge5$ 为素数，$n=2M+\epsilon$，$M\ge1,\ \epsilon=0,1,\ C=1/2+\epsilon$。设两个不同的有理参数 $A,A'$ 中至少一个的最简分母含 $\pi$。若
$$
                2n+1\not\equiv0\pmod\pi ,
$$
则
$$
  \deg\gcd_{\mathbb Q[X]}(H_M(A,C;X),H_M(A',C;X))\le M\bmod\pi .
$$
交换参数后可令 $\nu(A)\le\nu(A')$。若严格小于，用 [G4434](../coordinate-support-20261230/reciprocal72.md) 的缩放第一段，其阶乘估计对任意 $M$ 成立，得到次数零。若两者阶相同，G4453 排除归一化单位同余的情形。余数不同时，由 G4472 至 G4474，最大公因式不可能含斜率分母被 $\pi$ 整除的下边。其余各边的长度至多是原边的长度，由 G4463b 与 G4464 即得。缩放不改变有理域中的次数。

## G4475b　无需乘数上界

若 $\pi\mid M$，则 $2n+1\equiv2\epsilon+1\not\equiv0\bmod\pi$，右边为零。因此在上述分母条件下
$$
         \boxed{\ \pi\mid M\quad\Longrightarrow\quad
              H_M(A,C;X),H_M(A',C;X)\ \text{无共同复根}\ } .
$$
与 [G4445](../coordinate-support-20261230/smallfactor72.md) 相比，$M/\pi$ 不需要有任何指定形状。这个手写证明依赖 G4465 的无重根性与 G4468 的三重整除，并未证明两个原多项式各自不可约。
