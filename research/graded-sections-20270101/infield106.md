# 用另一条无穷赋值恢复共同底值的展开

## G7128a　把第二坐标看作自由参数

继续 G7108 至 G7127，并设至少有一条水平 $L_j$。记公共底值 $b$，正下降量 $m=D_\infty-D_b$。这里 $m$ 仅指本段的局部次数。取 $z=1/p$，$q$ 为超越常数，记
$$
       x=b+z^m\Xi(q)+O(z^{m+1}),\quad \Xi\in\mathbb C(q)^\times .
$$
由 G7114、G7126，$\Xi$ 在每个水平线值 $q=a_j$ 恰有 $n_j$ 阶零。设
$$
       C=A_*-\lambda_*=M-T\,+1 .
$$
由 G7125，$C\ge1$。G7112 给 $J^{-1}=z^{1-C}\Omega(q)+O(z^{2-C})$，$\Omega$ 是非零有理函数。

## G7128b　定住横坐标再求导

在 $\mathbb C(q)$ 的有限扩张内选 $(x-b)^{1/m}=\tau$，则 $z=\tau\Xi(q)^{-1/m}+O(\tau^2)$。定住 $\tau$，由 $dx\wedge dy=J^{-1}dp\wedge dq$ 得
$$
     \left.\partial_q y\right|_\tau=
        -\frac1m\,\tau^{-m-C}\Xi(q)^{C/m}\Omega(q)
                        +O(\tau^{1-m-C}).
$$
系数域上的导数按特征零唯一延拓，常数域仍是 $\mathbb C$。所以 $y$ 在 $\tau^{-m-C}$ 以前的有限主部 $b_*(\tau)$ 全为复常数系数，而该阶系数 $Y_*$ 非常数。以 $w=\tau^{-m}$ 表示，得到一个自由圆盘，尺度
$$
                           \rho_*=1+C/m .
$$
此处先由双有理坐标给出圆盘，不预设它是原目标的某个末组。
