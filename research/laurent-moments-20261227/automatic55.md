# 消失的留数与自动相容

## G2839a　一个不预设方程的恒等式

令 $\operatorname{res}$ 表示 $w^{-1}$ 的系数，统一按 $w=\infty$ 展开，不另添负号。先对 $t$ 逐次展开，$F^\alpha=H^\alpha(F/H)^\alpha$。在 $N\alpha\in\mathbb Z$ 时每层是 Laurent 级数。对任意 $F,G$，有
$$
 \boxed{\quad
  \operatorname{res}(\mathcal J F^\alpha)
    =-(E+P\alpha+\Theta)\operatorname{res}(G F^\alpha F_w).
       \quad}                                                  \tag{2839}
$$
确实 $PF^{1+\alpha}G_w$ 的留数为 $-P(1+\alpha)\operatorname{res}(GF^\alpha F_w)$。再用
$$
       \Theta(F^\alpha F_w)=\partial_w(F^\alpha\Theta F)
$$
分部积分，得到含 $\Theta$ 的部分。这里只用了全导数的 $w^{-1}$ 系数为零。

## G2839b　余核的检验必通过

取 G2838 的 $r$ 及 $\alpha=-r/N$。此时 $E+P\alpha=j$，故 (2839) 在 $t^j$ 的右侧为零。在已给的截断中设
$$
               \mathcal J=\chi+t^j L(w)+O(t^{j+1}).
$$
$[t^j]F^{-r/N}$ 在无穷的次数至多 $-r+c_j<-1$，因 $F_i/H$ 次数至多 $c_i$ 且取乘积保持界。由此
$$
                  \operatorname{res}(L H^{-r/N})=0 .           \tag{2839a}
$$
该泛函在目标上非零，因为 $w^{r-1}$ 给一。对任意第 $j$ 层变更，(2839a) 仍成立，故它消去 $\mathcal L_j$ 的像。按一维余核，这就是像的精确方程。在第 $j$ 层初置为零时的误差必在像中，可取原像的负数补上该层。结合满射情形，证明 (2836)。
