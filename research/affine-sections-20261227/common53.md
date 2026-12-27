# 最小接触还要计入共同秩零因子

## G2511a　沿比较函数的等值线求导

沿用 G2509 的一般 $l$。在第二图上取向量场
$$
                    \partial=l_Z\partial_T-l_T\partial_Z .
$$
它在 $P$ 非零，且 $\partial l=0$。在 $\mathcal D$ 上
$$
                 (\partial X,\partial Y)=h J_l(a_1,a_2) .
$$
因而每个属于 $A[l]$ 的函数沿 $\partial$ 求导再限制到临界线，都被 $h J_l$ 整除。

由 G2501 对 $l$ 的版本，$G_{l,2}$ 及它乘任意全局正则函数 $b$ 都在 $A[l]$。把 $\partial(b G_{l,2})-b\partial G_{l,2}$ 限制到轴上，就得 $h J_l\mid G_{l,2}\partial b$。选择一个使 $\partial b(P)\ne0$ 的仿射嵌入坐标即可得
$$
            \operatorname{ord}_{t_0}G_{l,2}(T,0)
                              \ge\operatorname{ord}_{t_0}h .
$$

## G2511b　两组因子一起保留

结合 G2510，令 $D_f=\deg f,\ R_*=\deg h$，则
$$
    b_P\ge n\operatorname{ord}_{t_0} f_0+\operatorname{ord}_{t_0}h,
    \qquad
    \boxed{\quad h f_0^n\mid\Psi_w .\quad}                   \tag{2511}
$$
从而 $G_{w,2}(T,0)$ 也被 $h J_w^n$ 整除，即使 $J_w$ 与 $f_0$ 有公共根。对全轴加和给 $\deg\Psi_w\ge nD_f-(n-1)R_*$，这里 $\Psi_w\ne0$ 由 G2207。
