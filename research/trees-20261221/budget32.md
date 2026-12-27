# 亏格缺额的整除性与下界

## G730a　两个投影的共同因数

将 (729) 用到 G717 的任意树。在非高重底值处结合 (726)、(727)，写
$$
        H_b=B_t/d_b,\qquad r_b=d_b/h_b,\qquad g_b=H_b r_b .
$$
有
$$
           \delta_b=q H_b,\qquad
              \boxed{\quad Z_b=H_b(r_b-1+c_b),
                        \qquad c_b\in\mathbb Z_{\ge0}.\quad}  \tag{730}
$$
这里 $c_b=(2\delta_b-qg_b-T_b)/(2\delta_b)$，交换 $U,V$ 也得到同一整数，因为 (723) 及 G725 给出同一张图。$r_b$ 等于开根后零截面的分支数。特别
$$
       B_t/h_\chi\mid Z_b,\qquad
               Z_b>0\ \Longrightarrow\ Z_b\ge B_t/h_\chi .
$$
在高重底值处，新增直线次数一迫使 $\delta_b=1$，(729) 退回 (721)。因此没有把非高重处的分母限制误用于这些点。

## G730b　链与分歧阶

若 $g_U<qB_t/h_\chi$ 或 $g_V<pB_t/h_\chi$，由 (722a)、(723) 可知所有非高重底值都满足 $r_b=1,c_b=0$。于是 $d_b=h_b$，且由 G719 是从端点开始的链。其行列式为 $h_b$。此外，令
$$
                L=\{b\notin\Gamma: h_bD_b=1,\ S_b>0\}.
$$
由 G728，$L$ 内每个底值都有 $r_b\ge2$。因此
$$
 \begin{aligned}
    g_U&\ge (M-1)(qG_0-1)+qG_0
       \left(g_\lambda+\sum_{b\in\Gamma}(g_b/G_0-1)\right)
                             +q\sum_{b\in L}\lceil g_b/2\rceil .
 \end{aligned}                                                \tag{730a}
$$
因为 $H_b(r_b-1)=g_b-H_b\ge g_b/2$。用 $p,g_V$ 也有同样的界。若 $h_\chi=h_b$，则该点不可能属于 $L$，无须低亏格假设。这些结论都允许高重根有多个。
