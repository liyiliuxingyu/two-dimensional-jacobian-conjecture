# 两个矩阵恰好互逆

## G634a　把复制线合并回去

沿用 G632，记属于 $C_i$ 的图的集合为 $\mathcal I_i$，大小 $h_i$。用 (606a) 的有符号极幂 $p_{\alpha\beta}$，特别 $p_{\alpha\alpha}=-1/h_i$。令
$$
 T_{ij}=\sum_{\alpha\in\mathcal I_i,\ \beta\in\mathcal I_j}
                p_{\alpha\beta},\qquad
             A_{ij}=d h_i h_j-T_{ij}.
$$
则
$$
                  \boxed{\quad A G=I .\quad}                  \tag{634}
$$
事实上在一张属于 $C_j$ 的有限图 $\alpha$ 内取一般纵参数，计算 $A_i$ 的 $x$ 阶。由 (633) 是 $m\mathbf1_{i=j}/h_j$。另一方面按 (633a) 及 G633c，用每张图的根差计算，除以 $m$ 后有
$$
   \frac{\mathbf1_{i=j}}{h_j}
       =d Q(V_i,V)-\sum_k\sum_{\beta\in\mathcal I_k}
                             p_{\alpha\beta} G_{ki}.
$$
同一图内根的差阶恰为 $1/h_j$，因为测试参数一般。用 (632a)，再对 $\alpha\in\mathcal I_j$ 求和，即得 (634)。特别 $G$ 是正定矩阵。此处大写 $A$ 是矩阵，带单个下标的 $A_i$ 是 (633) 的有理函数。

令 $\mathbf h=(h_i)$、$\boldsymbol\Delta=(\Delta_i)$ 为列向量。由 (632c)，
$$
      G\mathbf h=\frac{h}{ms}\boldsymbol\Delta,\quad
      A\boldsymbol\Delta=\frac{ms}h\mathbf h,\qquad
         T\boldsymbol\Delta=H\mathbf h,\quad H=d\Delta-ms/h .
                                                               \tag{634a}
$$
最后一式从不同方向恢复 (607b) 按分量求和的版本。

## G634b　若每条分量重一，就只有一条

假设每个 $h_i=1$。若至少有两条分量，取图间最小极幂 $p=p_{ij}$。由 (606a)，$p$ 是正整数。对其余任一图 $k$，有 $p_{ik}=p_{jk}$。否则三者中最大的极幂只出现一次，违反 Laurent 式作差的三角不等式。令 $v=e_i-e_j$，此处 $e_i$ 是矩阵指标的单位向量。于是
$$
                  A v=(1+p)v,\qquad Gv=v/(1+p).
$$
由 (634a) 得 $\Delta_i=\Delta_j$。由 $aK_i-m N_i=\Delta_i$ 及 $\gcd(a,m)=1$，有 $m\mid K_i-K_j$。但
$$
    G_{ii}-G_{ij}
       =Q(n_i,n_i-n_j)+a K_i(K_i-K_j)/m
$$
是整数。第一项在混合型显然为整数，在奇重型 $n_{ik}/k_k$ 均为整数，且每个 $k_k$ 除了星号均为偶数。用 (602) 的分子模二，只有星号的乘积与总数的乘积，二者相消。这与 $G_{ii}-G_{ij}=1/(1+p)$ 矛盾。故此时 $x=0$ 恰有一条重一分量。

若各 $h_i$ 不全为一，$p_{\alpha\beta}$ 可以有分母，同一分量各复制图间也有相互贡献。不能直接对 $A$ 使用以上特征向量。
