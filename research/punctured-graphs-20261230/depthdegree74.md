# 从数码截断恢复次数界

## G4601a　各位的长度恰是次数的数码

令 $\eta_j=N_j\bmod2$。对任意数码位置 $j$，由 G4588b
$$
 \left\lfloor N_j/2\right\rfloor
   = \pi\left\lfloor N_{j+1}/2\right\rfloor+c_j+\eta_{j+1}h_j .
$$
故 $M$ 第 $j$ 位数码恰为 $c_j+\eta_{j+1}h_j$。由 [G4459](../digit-edges-20261230/front73.md)、[G4462](../digit-edges-20261230/restore73.md)，与该位关联的两族边总长正是此数乘 $P_j$。不存在的边以长度零计。

若所有共同因子的边都来自 $0\le j\le D$，则
$$
              \deg B\le M\bmod\pi^{D+1}.
$$
因为每条边在 $B$ 中的长度不超过它在 $F$ 中的长度，而 $B$ 的常数项非零。

## G4601b　包括同时例外的一组界

对 [G4475](../digit-edges-20261230/allmultiples73.md) 的两个不同有理参数，若一方的最简分母含 $\pi\ge5$，交换后令 $\nu(A)\le\nu(A')$。阶不同时由 [G4434](../coordinate-support-20261230/reciprocal72.md) 得次数零，阶相同而单位同余时由 [G4453](../digit-edges-20261230/closeunits73.md) 亦然。余下若非同时例外，用 [G4479](../digit-edges-20261230/smallbound73.md) 取 $D=0$。

在同时例外时，$\pi\equiv1\bmod4$ 可取 G4599 的界为 $D$，$\pi\equiv3\bmod4$ 可取 G4600 的整部为 $D$。进一步可逐位应用 G4595 与 G4598，第一族仍可用 [G4465](../digit-edges-20261230/angular73.md) 的有限域最大公因式限制可能长度。这是原来剩余类上界的一种延伸。若全部非零位都在截断内，它本身不带来新的次数限制。
