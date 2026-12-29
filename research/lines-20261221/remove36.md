# 消去所有非零有限极点

## G933a　同一个线性算子

定义
$$
  \mathcal D(J)=P J'-\left(\frac p2P'+(m+1)\frac P W\right)J,
  \qquad K=-2W^{m+1}H/\kappa,\quad K_0=-2W^{m+1}R/\kappa .
$$
由 (931a)、(932a)，$\mathcal D(K_0)=1,\ \mathcal D(K)=S$。令
$$
                     J_* = K+\frac p4\phi^2 P'/P .
$$
直接求导，
$$
 \begin{aligned}
 \mathcal D(\phi^2 P'/P)
    &=\phi^2P''+\big(2\phi\phi'-(m+1)\phi^2/W\big)P'\\
    &\hspace{7mm}-\frac{p+2}2\phi^2(P')^2/P .
 \end{aligned}                                                 \tag{933}
$$
用 (931c)，$S$ 中唯一可能有非零有限极点的项是 $p(p+2)\phi^2(P')^2/(8P)$，故 $\mathcal D(J_*)$ 在所有这些点都正则。

若 $J_*$ 在 $P$ 的非零根处有 $j>0$ 阶极点，$\mathcal D(J_*)$ 的同阶乘子为 $(-j-p/2)P'$，非零。别处也无极点；原点由 $H$ 的界和 $W\mid\phi$ 得 $J_*=O(W)$。故 $J_*$ 是 $W$ 的多项式倍数。

## G933b　次数至多三

由 (930b)、(932a)、(933)，$\deg\mathcal D(J_*)\le2m+4$。若输入次数为 $j$，输出次数为 $j+2m+1$，唯一的例外是
$$
           j=\frac p2(2m+2)+m+1=2m(m+1)=\deg K_0 .
$$
利用 $\mathcal D(K_0)=1$，在例外处减去同首项的 $K_0$ 倍数，得到
$$
               J_*=J+b K_0,\quad
                      J=j_1 W+j_2 W^2+j_3 W^3 .               \tag{933a}
$$
