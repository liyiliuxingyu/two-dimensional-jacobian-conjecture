# 与等比权不相容的极限

## G4854a　一个与高次递推分离的引理

固定 $0<\tau<1$。假设一列 $A_{q,k}$ 在 $(0,\tau)$ 每个紧子区间的网格上，充分大时具有形式 $C'_q\gamma_q^k w_k$，等比因子与 $k$ 无关。假定存在整函数 $\Psi$，且对所有支撑保持在 $(0,\tau)$ 的固定紧子区间内、满足 G4853 的各阶差分收敛的测试值，有
$$
          \sum_k A_{q,k}\psi_{q,k}\longrightarrow
                              \int_0^\tau\Psi(t)\psi(t)\,dt .
$$
这里允许任意光滑紧支撑极限 $\psi$。断言 $\Psi$ 必恒为零。下文称这样的收敛为对网格测试的收敛。

## G4854b　移位法

令 $Y_{q,k}=A_{q,k}/w_k$。由 G4853，极限函数换为 $U=\Psi/W$。对固定光滑紧支撑函数 $\phi$，
$$
 q(\gamma_q-1)\sum_k Y_{q,k}\phi(k/q)
     =\sum_k Y_{q,k}q\big(\phi((k-1)/q)-\phi(k/q)\big).
$$
只在支撑附近求和。若 $\Psi$ 非零，则存在 $\phi$ 使左边的和趋于非零。故 $q(\gamma_q-1)$ 趋于有限复数 $\lambda$。再对全部 $\phi$ 取极限，得 $U'=\lambda U$。因此 $U=A e^{\lambda t}$，$A\ne0$。

于是 $(1-t/2)^3\Psi(t)^2=A^2 e^{2\lambda t}$ 在一个开区间成立。两端都是整函数，取 $t=2$ 矛盾。
