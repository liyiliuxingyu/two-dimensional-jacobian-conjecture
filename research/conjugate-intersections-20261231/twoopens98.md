# 降到较低层时开集的映射方向

## G6484a　任何点都能投影

以下设 $K\subseteq I\subseteq F\subseteq L$，$n=[F:I]$，$r_F>0$。由 G6454 有 $r_I>0$。有限态射 $W_F\to W_I$ 把 $T_F^o$ 送入 $T_I^o$。先看任意在 $T_F^o$ 中有一般点的素曲线。由 [G6383](../companion-contacts-20261231/openinclusion97.md) 它有非竖直仿射提升，故像曲线也有这样的提升，其一般点在 $T_I^o$。

若某点落到 $W_I\setminus T_I^o$，由 [G6391](../companion-contacts-20261231/affineopen97.md)，该像点在补集的一条曲线上。其逆像有一条通过该上层点的曲线。可用正规底上整扩张的下降定理，把该点的素理想向下缩至像曲线的一般点。与前段的曲线判据矛盾。

## G6484b　哪一边可能漏曲线

得到局部同构的态射 $T_F^o\to T_I^o$，但未必有限。确有
$$
        T_F^o\subseteq W_F\times_{W_I}T_I^o .
$$
右侧是 $T_I^o$ 在 $F$ 中的有限正规化。其上没有非竖直提升的素曲线可能在左侧被删去。下章在射影曲面的共同解消上保留这个差异。
