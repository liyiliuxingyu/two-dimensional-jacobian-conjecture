# 在同一张图上计算无穷轴的参数次数

## G3140a　一个固定的多项式

记每条负标记在 $g$ 的非零中心为 $\delta_i$，重数 $\lambda_i$ 在未分歧时取 $L$，在横截四次时取一。令
$$
        N(u)=\prod_i(1-\delta_i u)^{\lambda_i},\qquad
                          \deg N=B-m .
$$
这里 $N(0)=1$。将 $U,V$ 写成 $s,g$ 的多项式，$s$ 的最高次数为 $Wp,Wq$，系数分别为
$$
            c_U g^{pB}N(1/g)^p,\qquad
            c_V g^{qB}N(1/g)^q,\qquad c_U c_V\ne0 .          \tag{3140}
$$
事实上固定一般目标，所有根在 $g$ 中有界，公共首系数分别是 $c_U s^{Wp},c_V s^{Wq}$。在第一边取极限时，正中心在 $g=0$，负中心互异，按 G3050–3051 计根即得。此处 $N$ 允许重根。

## G3140b　同时保留轴和大参数

改用辅助变量 $\rho,H$，置
$$
       g=\rho^{-K},\qquad s=H\rho^R,\qquad
                \mathcal N(\rho)=N(\rho^K) .
$$
记代入后的多项式为 $F(H,\rho),G(H,\rho)$。在 G3138a 的图中可取 $\eta^R=H^K$，因为 $s^Kg^R=H^K$。于是
$$
  F(H,0)=\bar U(H^K),\quad G(H,0)=\bar V(H^K),\qquad
       (\deg\bar U,\deg\bar V)=(p\Delta,q\Delta) ,
$$
其中上横线表示 $D_\infty$ 上的限制。可直接在 $Rj=Ki$ 的各项上核对这一代入。由 (3140) 和 G3111，
$$
 \begin{gathered}
        [H^{Wp}]F=c_U\mathcal N^p,\quad
        [H^{Wq}]G=c_V\mathcal N^q,\\
        F_HG_\rho-F_\rho G_H=K H\rho^{e-1} .                 \tag{3140a}
 \end{gathered}
$$
这里 $\deg\mathcal N=K(B-m)>0$，所有根非零。下一步须证明轴参数 $T$ 没有重复，不能仅由两个次数的公因数下结论。
