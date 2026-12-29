# 只用边上整数计算最大幂

## G2961a　幂根仍有循环特征

保留 $s=v$，固定正整数 $h$。若 $\gamma^h=\Psi$，则每个保持 $C_*$ 的 $z$ 旋转把 $\gamma$ 变成它乘以常数。因为相除再取 $h$ 次幂为常数。故 $\gamma=z^k g(t)$，其中 $k$ 为整数，$g$ 有理。的确，旋转群为 $\mu_N$，除以相应单项式后不动域是 $\mathbb C(t)$。于是存在整数 $b$，使
$$
  j-hk=bN,\qquad g(t)^h=f_*(t)\left(Ct^{-C_0'}
                                  \prod_i(t-\alpha_i)^{-M_i}\right)^b .
$$
反向这两个方程足够。由 G2960b，右端在球面上有有理 $h$ 次根当且仅当所有有限位置的阶都被 $h$ 整除，无穷处自动满足。因此恰须有
$$
             bN\equiv j,\qquad bM_i\equiv1,\qquad
                   b C_0'\equiv b'\pmod h .                  \tag{2961}
$$

## G2961b　消去同余中的未知数

(2961) 等价于
$$
       N\equiv j M_1,\qquad M_i\equiv M_1,\qquad
                  C_0'\equiv b'M_1\pmod h .
$$
正向乘 $M_1$ 即得。反向若 $M_1$ 与 $h$ 有共同素因子，则该素因子整除 $N,C_0'$ 及所有 $M_i$，与 G2921 的公共指标矛盾。故 $M_1$ 模 $h$ 可逆。$h=1$ 时直接成立。
