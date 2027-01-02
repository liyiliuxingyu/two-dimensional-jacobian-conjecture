# 重新核对两个临界商的分母

## G6102a　只需一个方向的整除

回到 [G5978](../critical-products-20261231/finitetraces92.md) 与 [G6015](../critical-products-20261231/alldouble92.md)。设 $t=t(u)$，$z=z(u)$，且本原关系由 $\Psi(t,z)=0$ 给出，关于 $z$ 首一且可分，$\Psi$ 的 $z$ 次数等于 $\deg t$。对 $h$ 在曲线坐标环中的像，若 $t'\mid h$，则导子 [G5810](../cubic-minors-20261231/conductor90.md) 给
$$
                 h\Psi_t^2\in(\Psi,\Psi_z).
$$
等价的直接核查是 $\Psi_t t'=-\Psi_z z'$，故 $h\Psi_t^2/\Psi_z$ 在环上等于导子生成元 $\Psi_z/t'$ 乘多项式 $h(z')^2/t'$。这一步中 $h(z')^2$ 指 $h$ 与导数平方的乘积。

## G6102b　分别消去哪个变量

前一临界商中 $\Psi=K(R(t),z)-S(t)$，故 $\Psi_t=-(R'U+S')$。在 [G5976](../critical-products-20261231/criticalfraction92.md) 的自由代数中再对 $R-x$ 取商正好得到 $\Psi,\Psi_z$ 的商。因此导子检验使 $h\Phi$ 无极点。后一临界商中 $\Psi=K(t^2,z)-t$，$\Psi_t=-(2tU+1)$，再商 $s^2-y$ 同理。两个代数的分母在有理函数域上可逆均由最小方程可分得到。

由此只得到泛函可经导数商分解。[G5977](../critical-products-20261231/criticalpairing92.md) 的指定行还须非退化，才可确认每个实际一次极点贡献非零泛函。该行的乘法配对用特殊纤维中最高权项的补幂即可证明，不要求特殊纤维约化。
