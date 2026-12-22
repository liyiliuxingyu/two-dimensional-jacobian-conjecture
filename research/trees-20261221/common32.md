# 两个投影共用一个补点

## G725a　局部同构

回到 G716 的一般假设。在 $\mathbb P^1_t\setminus\Gamma$ 上，分别以 $U$、$V$ 作第二个投影补成的正规曲面 $\mathcal W,\mathcal W'$ 典范同构。

事实上，在这部分底上两者去掉各自的截面均为同一个 $\mathcal Z$ 的限制，见 (716)。考虑恒等映射的图闭包。图的任一点如有一端在此共同开集，由开集上态射的图闭性，另一端就是对应点。故任一余点必须来自两个截面。每个底值截面上各只有一个点，两个投影也就都是固有拟有限双有理。正规性给出同构。特别同一个极小解消就能同时计算 (717) 及其交换式。

## G725b　分母与极阶

固定 $b\notin\Gamma$。在共同的树上有
$$
     -\operatorname{ord}_{E_j}U=q k_j,\qquad
     -\operatorname{ord}_{E_j}V=p k_j,\qquad
                      k_j=B_t\alpha_j\in\mathbb Z_{>0}.
$$
因为左右两个极阶整数且 $p,q$ 互素。$C_i$ 所在位置满足 $k_{a(i)}=K_i$。在补点的正规局部环，$V^q/U^p$ 为单位，值为 $g_*$。这从两个函数在截面的极阶及 (661a) 得到。取 $a q+c p=-1$，则 $U^a V^c$ 在补点处有除子 $B_t S$。以下在复解析局部环与解析芽上工作。令
$$
     d_b=\min\{d\ge1:\ d S\ \text{在 }Q_b\text{ 附近为 Cartier 除子}\},
       \qquad h_b=B_t/g_b .
$$
在局部环，Cartier 除子即主除子。将其局部方程拉到解消上交 $E_j$，得 $d_b\alpha_j$ 为整数。由 (718) 根处的分母恰为 $h_b$，因此
$$
       h_b\mid\operatorname{lcm}_j\operatorname{den}(\alpha_j)
                  \mid d_b\mid B_t,\qquad
                     B_t/d_b\mid K_i .                        \tag{725}
$$
这里 $\operatorname{den}$ 指既约正分母。没有借用从交数整性反推 Cartier 性的判据。
