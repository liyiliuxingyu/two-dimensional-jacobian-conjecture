# 更高阶部分分式的统一估计

## G7445a　换用任意正的极阶

在 [G7441](centerresidue110.md) 中取 $q\ge1$，令 $L_i\ge n_i+q$，此时求 $(y-b_i)^{-q}$ 的系数需要
$$
                       \sum_{p\ne i}s_p=L_i-n_i-q .
$$
重复 [G7442](residueineq110.md) 的消去，恢复首因子与各 $A_{p,L_p}$ 后，该系数的最高指数至多
$$
             q\rho_i-\sum_{p\ne i}
                   \big(L_p(d_{ip}-\rho_p)+s_p(d_{ip}-\rho_i)\big)
                    \ \le\ q\rho_i .
$$
这对每个固定的有理项成立，无需先截到只求一次极的情形。

## G7445b　再回到无穷纵坐标

若求 $[y^{-r}]\Phi$，$r\ge1$，只取 $\sum L_i\le lk+r$。一项 $(y-b_i)^{-q}$ 要贡献，须有 $q\le r$，并乘以常数和 $b_i^{r-q}$。非原线中心 $\nu(b_i)\le d_a$ 且 $\rho_i<\nu(b_i)$，故该贡献最高指数小于或等于 $r d_a$。原线只在 $r=q$ 时可能贡献，其指数至多零。

所以 $[y^{-r}]\Phi$ 在 $a$ 的极阶不超过 $\lfloor r d_a\rfloor\le r-1$。对 $r=1$ 就是 [G7443](exactatlow110.md) 的正则性。有限部分分式把此前随 $lk+r$ 增长的估计改为只依赖 $r$ 的上界。
