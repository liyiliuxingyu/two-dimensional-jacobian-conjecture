# 整数幂差先出现时的五条支

## G5067a　记录首个差距

对每个中心 $\omega$，若 $\deg_T(\Psi(T)-\Psi(\omega T))\ge1-N$，令
$$
           \Psi(T)-\Psi(\omega T)\sim c_\omega T^{\rho-\ell_\omega},
              \qquad c_\omega\ne0 .
$$
称为第一类中心。因 $\rho+N=5z+2$，有 $1\le\ell_\omega\le5z+1$。设 $\lambda=z-\ell_\omega/5$，则 $-1/4<\lambda<z$。取 $X=T^\lambda Z$。

固定第一坐标的导数为 $H_X=\mathcal J/V_w$。在 $\mathcal W(\omega T,X)\sim\omega T$ 处，
$$
   H(\omega T,T^\lambda Z)-\Psi(\omega T)
       =T^{2-N+5\lambda}\left(
                 \frac{\omega^{2-N}}{5Na} Z^5+o(1)\right).
$$
确实分子最高项为 $\mathcal W X^4$，因为 $1+4\lambda>0,\ 1+4\lambda>2\lambda$。分母为 $Na(\omega T)^{N-1}$ 乘首项一的级数。在固定 $Z$ 的多项式系数上逐项积分，G5066 的两变量级数保证其余各项次数严格降低。

## G5067b　循环分解

$2-N+5\lambda=\rho-\ell_\omega$，故五个 $Z$ 的首根均非零而且简单。每个给一条唯一的分数幂展开。因 $T\sim-cb^4$，首根的循环步长模五为 $\pm4\ell_\omega$，所以各有
$$
                  \gcd(5,\ell_\omega)
$$
个正规化点，局部次数为 $5/\gcd(5,\ell_\omega)$。此处 $\omega=1$ 不可能属于第一类。
