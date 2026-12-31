# 纵次数等号本身迫使循环性

## G6475a　用较低层的另一种开集

若 $I\subsetneq F\subseteq L$ 满足 $r_F>0$ 和 $\rho_I=\rho_F$，则由 [G6410](../companion-contacts-20261231/degreeinequality97.md)、[G6411](../companion-contacts-20261231/equalitymap97.md)，
$$
                    T_F^o\longrightarrow T_I^o
$$
为连通的有限无分歧覆盖，次数 $n=[F:I]$。G6471 给底基本群循环，所有子群正规。覆盖因此正则，换片群是阶 $n$ 的循环群。

为核实函数域结论，纤维积在解析意义下按换片分解成 $n$ 个连通分量。光滑复代数簇的代数与解析连通分量相同，每个分量到第一因子有限一次，正规性给同构。第二投影就给相应代数换片。故 $F/I$ 为循环 Galois 扩张。这里用的是 $T_I^o$ 的基本群，事前不能直接用较大开集的基本群。

## G6475b　回到原平面可见的覆盖

现在可应用 G6473，得 $F\subseteq J_I$。于是
$$
                [F:I]\mid b_I,\qquad [F:I]\mid d_F .
$$
第二式来自 G6456。由 [G6412](../companion-contacts-20261231/cyclicboundary97.md)，$T_I$ 还必须有两处奇点，且次数整除其单条例外块的权数。只要 $F/I$ 不正规，便有 $r_I\ge n r_F+2$。

若 $r_F=0$，此证明没有有限曲面覆盖这一步。不能以 G6454 的数值等号直接推出一元层之间都正规。
