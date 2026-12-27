# 对原边界的逐像限制

## G2124a　高重根与低重根的区别

对有限底值 $b$ 及一条给定的 $\Gamma$，令
$$
       E_b(\Gamma)=\sum_{i\in J_b,\ \Gamma_i=\Gamma}e_i f_i
                          +\mathbf1_{\pi(\{x=b\})=\Gamma}.
$$
这里最后一项指原仿射直线的像。该直线到其像正规化的次数为一，因为限制为浸入，次数大于一的参数多项式将有临界点。故 $E_b$ 正好计全体在该 $x$ 常值上的分量次数。

若 $A_b>B$，由 [G365a](../orbits-20261220/separate21.md)，该处每个边界像和原直线像都满足 $d<pB/h=N/h$。对这样的 $\Gamma$，$T_\Gamma$ 为空。于是对每一高重根 $b'$，
$$
 \boxed{\quad
 E_{b'}(\Gamma)+
  \sum_{\substack{Q\text{ 普通},\,t(Q)=\infty\\
                   x(Q)=b',\ x|_{C_Q}\text{ 非常数}}}m_Q
                  =M_{b'} .\quad}                              \tag{2124}
$$
求和中 $C_Q$ 表示点所在的分量。无其他 $x$ 极限。尤其高重根的像不会与低重根上的任一像相同。

若 $0<A_b<B$，该处任一像必须有 $T_\Gamma\ne\varnothing$ 且 $a_j=0$，否则 G2123 给此处重数零。因此 $N/h\mid d$，且
$$
                     E_b(\Gamma)\le h-\alpha_b .              \tag{2124a}
$$
对同像的各轴是先计入 $e_i f_i$ 再相加。若把来自不同 $\Gamma$ 的这些数也相加，所用的底参数曲线已经改变，不能再用同一个上界。

## G2124b　同时利用横向与切向的次数

以 $B_b$ 记原线的 $\deg U/p$，令 $w_i=f_i d_i h/N$，$w_0=h B_b/B$。低重根时它们均为正整数。由 G248d，
$$
       h=w_0+\sum_{i\in J_b}r_i w_i,\qquad
       \alpha_b=\sum_{i\in J_b}s_i w_i,\qquad r_i>s_i .
$$
而 $J_b$ 非空，$e_i\ge2$。故 $\alpha_b\ge1$ 且 $\alpha_b\le h-2$，得 $h\ge3$。若 $h=3$，必有 $w_0=1,\ |J_b|=1,\ r_i=2,\ s_i=w_i=1$。由 (2124a) 得 $e_i=2,\ f_i=1$，两像不同。
