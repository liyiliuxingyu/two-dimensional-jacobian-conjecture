# 指数比在每次分裂后保持

## G1726a　目标的次序不能提前

取一个未终止层。对 $\Phi$ 的任一根，重数记为 $v$。在其附近像 G1719a 那样用 $W=X-\xi(s)$ 消掉 $s^{-L} A$ 的 $W^{v-1}$ 项，且 $\xi(0)$ 为该根。由 $v\ge u\ge2$ 以及雅可比，必有次数小于 $v$ 的项。令
$$
     \delta=\min_{i<v}\frac{\operatorname{ord}_s[W^i](s^{-L}A)}{v-i}>0 .
$$
再取 $W=s^\delta w$。此时 $A$ 的阶为 $L+v\delta$，其首式次数为 $v$，有至少两个不同根。$B$ 的阶写为 $\gamma L+\nu$。因平移前 $\Psi$ 在该根的重数为 $\gamma v$，
$$
       0\le \nu\le\gamma v\delta,\qquad
        \deg\big(\text{此时 }B\text{ 的首式}\big)=k\le\nu/\delta .
$$

## G1726b　只比最高次，不先假定第二首式是非幂

以 $s,w$ 为变量再比雅可比。候选首层或为零或为常数，因右边首系数仍为常数。$v+k-1\ge1$，故最高次必须消去，
$$
               (L+v\delta)k=(\gamma L+\nu)v .
$$
若 $\nu<\gamma v\delta$，则此式使 $k>\nu/\delta$，矛盾。因此 $\nu=\gamma v\delta$，$k=\gamma v$。下一层的参数恰为
$$
                 (\sigma+\delta,\ L+v\delta,\ v),
$$
且两个目标的阶比仍为 $\gamma$。如果这一层还不终止，其首式的各个根重数仍被 $u$ 整除。特别在 G1719 的第二首式次数 $h$ 与 $\beta$ 互素时，不可能继续出现这种分裂。理由是 $u=h$ 而首式至少有两个不同根。
