# 任意长度的公共截断与第一个频率

## G1903a　回到一元方程

以下只用 [G1808](../critical-axis-20261223/parameter46.md) 的归一化方程
$$
      FG'-\theta F'G=(m\theta-l)t^{D-1},\qquad D=m+l,
      \qquad F(0)=G(0)=1,\quad [t^D]FG=-1 ,
$$
其中次数分别为正整数 $m,l$。固定 $1\le s<D$。考虑允许两组解满足 $F_+\ne F_-$ 且 $F_+\equiv F_-\pmod {t^{s+1}}$ 的参数。不要求 $m\le 2s$，也不限制某个素数大于 $\sqrt D$。

假定这样的参数有无限多个。由 G1809、G1810 及 [G1813](../critical-axis-20261223/firstorder46.md) 得到 $\theta=-1$ 上两个不同的子集 $E_\pm\subset\mu_D$，大小均为 $m$，在 $1\le n\le s$ 处有相同的幂和及其一阶变化。选定本原根 $\xi$，记
$$
   S_j=\sum_{\xi^i\in E_+}\xi^{ij},\qquad
   d_i=\mathbf1_{E_+}(\xi^i)-\mathbf1_{E_-}(\xi^i),\qquad
   \Delta_j=\sum_{i\bmod D}d_i\xi^{ij}.
$$
由分圆自同构，$\Delta_j=0$ 若 $\gcd(j,D)\le s$，且 $\Delta_0=0$。$S_j$ 的非零性也只看 $\gcd(j,D)$。

## G1903b　两个最小值

记 $g$ 为 $\Delta_j$ 首次不为零的正下标，$\nu$ 为 $S_j$ 首次不为零的正下标。二者都是真因子，因为各自的指标函数都非常数，且 $g>s$。若 $D$ 是素数幂，则所有非零频率分别为 $g,\nu$ 的倍数。这是由于此时各因子按整除全序排列。
