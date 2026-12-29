# 固定同一类的其他块

## G2637a　精确到原来的一块

在 G2636 中设 $t_i>1$，且类 $i$ 内至少两块。省略类下标，指定其中块 $j$，记
$$
       D=\operatorname{lcm}_{k\ne j,\ k\text{ 同类}}\delta_k,\qquad
       h_*=\operatorname{lcm}(D,h_i,1+\mathbf1_{2\mid E}).
$$
则 $D\mid L,\ h_*\mid b_i$。要求在所选全部块中只动 $j$。充要条件为在该类的 $C_L^n\rtimes P$ 中取
$$
   \sigma=1,\qquad v_r\equiv0\pmod D\ \ (\text{每个 }r),\qquad
   \sum_r v_r=t^{-1}k\bmod L,\quad h_*\mid k,\quad k\bmod b_i .
                                                               \tag{2637}
$$
第 $j$ 块上使用 $v_r\bmod\delta_j$。确实同类其他块不动强制自然置换平凡及各位移被 $D$ 整除。于是 $D\mid k$。若 $E$ 偶，符号平凡还要求 $k$ 偶。类外限制由 G2636 给出，反向由 G2631。

## G2637b　完整阶数

因此只动第 $j$ 块的群在该块上的阶为
$$
                       (L/D)^{n-1}\,b_i/h_* .
$$
对每个允许的 $k$，可任意选前 $n-1$ 个坐标，末坐标由总和确定。不同 $k$ 不给相同结果，因为总和和符号一起确定 $k$。又整个表示忠实，其他块已固定。此式包含 G2591 的反向平移阶，并同时给出总和可能不为零时的贡献。若全类只一块，用 (2636)。
