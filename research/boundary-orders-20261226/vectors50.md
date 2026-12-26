# 用多项式范数给出线性等式

## G2148a　首项只在本轨道多一个因子

设 $P$ 属于轴 $i$，选任一 $r\in O_i$。在 $P$ 处 $H_O$ 的阶为
$$
                h_{Oi}=a_i\sum_{\ell\in O}K_{\ell r}.
$$
旋转同时置换各轨道，此值与 $r$ 无关。局部首系数的模与 $|S|^{\mathbf1_{O=O_i}/D_i}$ 同阶。确实所有异截断因子都由非零常数首项决定，而本截断因子以 $v_P$ 为首系数。若相遇的截断要先在 $\rho$ 上再开根，逐个因子的阶暂为有理数，乘积的阶仍为所给的整数。

与 G2146 相同，$\operatorname{Norm}(H_O)$ 在边界的首项是 $(-(pL_0/\gamma)W)^{|O|n_c}$。全部零点只来自轴。除去因子后的单位在整盘内模有一致的正上下界。取 $W=W_*$ 并扣除同高轴，得
$$
 \sum_{Q\in\mathcal R_*} b(H_O(Q))=
        \sum_{P\not\sim *} h_{O,i(P)} b(W_*-W_P)
        -\sum_{P\sim *}\frac{h_{O,i(P)}-e_P\mathbf1_{O=O_{i(P)}}}{D_P}.
                                                               \tag{2148}
$$

## G2148b　保留每一个叶的位置

令 $n_i$ 为本块该轴的同高点数，定义在每个轨道上常值的向量
$$
 \begin{aligned}
     z_r&=j_i n_i/D_i,\qquad
     b'_r=j_i\sum_{P\not\sim *,\ i(P)=i} b(W_*-W_P),\\
     \Omega_r&=\frac1{t_i}\sum_{Q\in\mathcal R_*} b(H_{O_i}(Q)),
                         \qquad r\in O_i .
 \end{aligned}
$$
用 $D_K$ 记对角元 $K_{rr}$ 构成的对角矩阵。则
$$
                      \boxed{\quad \Omega=K(b'-z)+D_K z .\quad} \tag{2148a}
$$
确实将右边按 $r\in O$ 求和，$K$ 项每个来源轨道的系数是 $t_i j_i\sum_{\ell\in O} K_{\ell r}=h_{Oi}$。对角修正的和为 $e_i n_i/D_i$。各向量在轨道上不变，故求和等式也给出逐行等式。
