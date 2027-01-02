# 对角系数只在一处消失

## G7740a　从 t 等于零开始递推

按 [G7739](splitinput114.md)，写 $E_u(t)=0$，分出 $j=0$ 时含 $Z_t$ 的一项，得到
$$
 \begin{aligned}
  nu(t-q)Z_t={}&-uY_t\\
      &-\sum_{j=1}^{\min(t,m)}f_j
         \Big(n(u(t-j-q)-Lj) Z_{t-j}+uY_{t-j}\Big).
 \end{aligned}
$$
这里 $f_0=1$。$0\le t<N$ 且 $t\ne q$ 时，$nu(t-q)$ 是域中的单位，因 $|t-q|<N$ 和 [G7728](inputsplit114.md) 的素数条件。

## G7740b　取特解时的约定

在 $t=q$ 处，右边只用严格早于 $q$ 的位置和给定右端。若为零，则 $Z_q$ 任意。先取 $Z_q=0$，继续递推到 $N-1$。若 $d=0$，另取 $Z_N=0$。

$Z_q$ 对应的 $p$ 次正好是 $3L$。从这个位置改动一单位并保持 $Z_N$ 为零，差即为 [G7717](../six-layers-20270102/triangularbasis113.md) 的 $Q_*$。若另有 $Z_N$，则其变化给 [G7718](../six-layers-20270102/powertwo113.md) 的二次向量。
