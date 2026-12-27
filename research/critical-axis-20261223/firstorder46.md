# 特殊参数处的一阶变化

## G1813a　从乘积直接求变分

沿用 G1808，若有无限多个参数，则可按 G1810 选取 $\theta\to-1,\ \theta\ne-1$ 的一列解。取子列使两组分别趋于不同的 $E_+,E_-$。对其中任一个极限 $E$，置
$$
         S_j(E)=\sum_{\xi\in E}\xi^j,\qquad
         H_\theta=A_\theta B_{1,\theta},\qquad \epsilon=\theta+1 .
$$
由 (1808) 精确地有
$$
    \left(\frac{H_\theta-(1-t^D)}{\epsilon}\right)'
                         =m t^{D-1}+A_\theta'B_{1,\theta} .
$$
左边括号内的次数至多 $D-1$，常数项零。故沿子列其极限为
$$
              V_E(t)=-\sum_{j=1}^{D-1} S_j(E)t^j/j .
$$
这是因为在 $t^{D-1}$ 以前，右端极限就是 $A_E'/A_E$ 的相应系数。$A_E$ 是 G1808b 的乘积。这里没有先假定整条参数曲线可以全局单值地选择。

## G1813b　单根的倒数

将 $A_\theta$ 的根按极限根标记为 $1/\xi_\theta$。由 $1-t^D$ 的单根性，每个 $1/\xi$ 恰对应一个根。把 $t=1/\xi_\theta$ 代入乘积，$1-t^D$ 的导数在 $1/\xi$ 等于 $-D\xi$，故
$$
          \lim\frac{\xi_\theta-\xi}{\epsilon\,\xi}
                         =-V_E(1/\xi)/D .
$$
因此对 $1\le n\le s$，幂和的一阶变化为
$$
       \dot S_n(E)=\frac nD\sum_{j=1}^{D-1}
                        \frac{S_j(E)S_{n-j}(E)}j .            \tag{1813}
$$
两组的原始幂和一直相等，特别 $\dot S_n(E_+)=\dot S_n(E_-)$。
