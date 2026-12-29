# 把远图上的交数送回完备面

## G2058a　交于不同首根或同一首根

在 $(T,x)=(T,1/Z)$ 图中，(2056) 成为
$$
                T=y^r,\qquad x=y^h\,\frac{k^{1/r}}
                          {1+y k^{1/r}\Phi(y^r)} .
$$
分式在零处非零，对 $k$ 的导数也非零。在 $\sigma$ 型的远支上，$T$ 的阶为 $\sigma r$，$x$ 的阶为 $\sigma h$，且 $x^r/T^h$ 极限为 $\kappa$。

取两条不同的远支，类型参数为 $\sigma,\sigma'$。若 $\kappa$ 不同，固定第一条的 $T$，另一条的 $\sigma' r$ 个共轭解各有不同于第一条的 $x$ 首项，故交数为 $\sigma\sigma' rh$。这里把两条支的展开都放在第一条的参数及其分数次幂中比较，再将各差阶相加。

若 $\kappa$ 相同，只可能分别来自 $\mathcal B$ 和 $\mathcal E$。沿 $\mathcal B$ 计算，$\mathcal E$ 的 $r$ 个共轭解中恰一个 $y$ 与本支相同。其他解首项不同，因为 $(h,r)=1$。同一 $y$ 的差阶从 $Nh$ 增到 $Nh+\beta$，由 G2057b 和上式对 $k$ 的单位导数可知。故交数为
$$
                         N r h+\beta .                         \tag{2058}
$$

## G2058b　同一条远支的正规化余长

对 $\sigma$ 型一条远支，在固定 $T$ 的 $\sigma r-1$ 个非同一共轭中，恰 $\sigma-1$ 个保持 $y$ 相同。这些解的 $x$ 差阶均为 $\sigma h+\beta$，其余解为 $\sigma h$。在 $\sigma=1$ 时第一组为空。故 G2033a 的极曲线公式给
$$
            2\delta_{\rm one}=(\sigma r-1)(\sigma h-1)
                                      +(\sigma-1)\beta .
$$
若 $C$ 有 $v_C$ 条远支，它们的标号各异。加上近支并对所有支对计算一次，得
$$
 \begin{aligned}
        2\delta_\infty(C)={}&N u_C(u_C-1)+\sigma^2 rh\,v_C^2\\
           &+\big[1-\sigma(r+h)+(\sigma-1)\beta\big]v_C .
 \end{aligned}                                                 \tag{2058a}
$$
这里的无穷余长只计算 $\overline{\mathcal S}$ 内的曲线闭包。
