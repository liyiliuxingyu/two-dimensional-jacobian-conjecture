# 树叶读出原来的局部贡献

## G7290a　末段的两个整数

对一个叶子 $O$，用该中心的最小分母 $r$、新尺度 $\theta$ 和质量 $N$，由零高度可在末端计算
$$
                J_O=rN(\theta-1),\qquad
                \Gamma_O=\gcd(N,J_O)=N/l .
$$
这里 $l$ 是 $r\theta$ 的既约分母，整除 $N$。由 [G7169](../balanced-disks-20270101/shrinkperiod107.md)，正组上 $\Gamma_O=\gcd(N,Z)$，原零组上 $\Gamma_O=N/s$。在正组还可直接把 $\theta=\rho-Z/(rsN)$ 代入，得到 G7258 的正整数。原线的 $J$ 为 $-b$，公因数为 $b$。

由 [G7232](../balanced-disks-20270101/costidentity107.md) 的定义，有限底值的局部贡献因此为
$$
           L_c/b_c=\alpha-\sum_{O\text{ 叶}}(J_O+\Gamma_O).
$$
所有项按单个轨道计一次，分母 $r$ 已包含在 $J_O$ 里。

## G7290b　把一处的差列出

首分裂的 $J=\alpha-n$、$\Gamma=\gamma$。在任一真分裂处，G7289 直接给
$$
 \begin{aligned}
        J-J_0-\sum_{i=1}^t J_i &= tH,\\
        J+\Gamma-\sum_{j=0}^t(J_j+\Gamma_j)
                 &=tH+\Gamma-\sum_{j=0}^t\Gamma_j .
 \end{aligned}
$$
当没有零根时也可这样写，因为虚设的零项在第二式左端恰好消失。只把第一次分裂的 $tH$ 依次累加而删掉所有虚设的 $\Gamma_0$ 会多算，尤其在一次旋转就已占用全部子根的盘中。
