# 两个相邻的有限和

## G4437a　取掉阶乘的素数幂

若 $m=\sum_i m_i\pi^i$，记 $\operatorname{ac}(x)=x\pi^{-\nu(x)}\bmod\pi$ 对非零有理数取值。则
$$
              \operatorname{ac}(m!)=(-1)^{\nu(m!)}\prod_i m_i! .
$$
确实每整块 $\pi$ 个数中不被 $\pi$ 整除的项乘积约化为 $-1$，由逆元配对即得。被整除的项抽去一个 $\pi$ 后递归。置
$$
     E_j(Z)=\sum_{l=0}^{\lfloor j/2\rfloor}
                       \frac{j!}{(j-2l)!\,l!}Z^l,\qquad
     z=\frac{(-1)^D Y}{4u},\qquad H_u(Y)=E_{2c}(z),\quad K_u(Y)=E_{2c-1}(z).
$$
这些多项式先在 $\mathbb Z_{(\pi)}$ 上写出，再按需要模 $\pi$ 化简。$H_u$ 与初始 $H_M$ 记号不同。

## G4437b　整块项与非整块项

取 $Y=\pi^D T^P$。由 G4434 的阶乘式与上式，$r_{lP}(u)/\pi^{lD}$ 模 $\pi$ 恰是 $H_u$ 的 $Y^l$ 系数。这里用 $4^P\equiv4,\ u^P\equiv u$。

若 $0<t<P,\ J(t)=0$，则 $0\le P-2t+\epsilon<P$，有
$$
  n-2(lP+t)=(2c-2l-1)P+(P-2t+\epsilon).
$$
故 $r_{lP+t}(u)/(\pi^{lD}r_t(u))$ 的约化恰是 $K_u$ 的 $Y^l$ 系数。低 $b$ 位在比值中消去，高位留下 $(2c-1)!/((2c-2l-1)!\,l!)$，取阶之差为 $lD$，这给出所用符号。
