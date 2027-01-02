# 首项相等时的全部轴

## G2662a　行和恢复末宽度

若 $m=m_s$，(2661) 中各项为正，故全部原始轴都在 $I_0$，总截断数恰为 $t$。于是 $D=g_s\mathbf1$ 且 $y=(E/n)\mathbf1$，结合两个矩阵方程得到
$$
          \boxed{\qquad
                \frac{e_i}{a_i}=\frac En\,\frac{pL_0}{g_s}
                               =\frac{E r l}{Jt}
                       \quad(\text{每条轴}).\qquad}             \tag{2662}
$$
因此各轴末宽度完全相同。所有分歧点都在自然分歧点上方。除去指定的 $t$ 个高度，这一候选块没有任何其他非平凡经线。

## G2662b　逐个高度轨道计算

由 $E\mid e_i$ 及 $a_i=j_i t_i$，
$$
                 \frac{e_i}{E}=\frac{r l t_i}{f_i t}
                               \in\mathbb Z_{>0}.
$$
代入 (2654)，得每个 $I_j$ 的截断数之和为 $t/c$，其中 $c=\gcd(t,r)$。此外所有轴像都相同，故 G2293 给出
$$
      \min_i t_i=\gcd_i t_i=
                 \frac{k}{\gcd(k,L_0)}
                    =\frac{t}{\gcd(t,r l)} .
$$
末式用 $L_0=nh r l$ 及 $\gcd(n,t)=1$。特别若 $\gcd(t,r l)=1$，只有一条原始轴。一般情形单靠行和还不能断定只有一条。
