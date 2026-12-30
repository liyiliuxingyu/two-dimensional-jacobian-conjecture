# 逐特征标的厚轴交长

## G5094a　反对角块的精确阶

令 $u=v_0^j$，$u^k=t$。给定 $\ell$，$0\le i<e$ 时取 $0\le b_i<j$ 使 $e b_i\equiv i-\ell\bmod j$。于是在 $L'_\ell$ 的第 $i$ 层可取
$$
               z^i v_0^{b_i}\cdot(1,u,\ldots,u^{k-1}).
$$
配对层 $e-1-i$ 的权为 $c-\ell$，其余数是 $-b_i$ 的最小非负代表。两个余数之和在 $b_i=0$ 时为零，否则为 $j$。由 G5093，该块的行列式阶为 $k-1$ 或 $k$。确实 $u^k=t$ 的判别式阶为 $k-1$，多乘一次 $u$ 使范数的阶增加一。上层域迹只再乘常数 $j$。

## G5094b　消去基变换

置 $n_\ell=\#\{0\le i<e:i\equiv\ell\bmod j\}$。各块合计为 $ek-n_\ell$。由 G5091、G5092，
$$
         \boxed{\tau_\ell=\lambda_\ell+\lambda_{c-\ell}
                                           -ek+n_\ell.}
$$
这里 $n_\ell=n_{c-\ell}$，由 $i\mapsto e-1-i$ 得到。求和给 $2\sum\lambda_\ell-e(jk-1)$，恢复 [G2036](../axis-defect-20261226/parameter49.md) 的上方总交长。下方实际交长为 $\tau_0$，通常不等于总交长除以 $j$。若两块都非空，下方像环局部，两个块不能自由指定常数，故 $\tau_0\ge1$。
