# 化为两组多项式方程的相交问题

## G1143a　不指定分歧曲线的版本

按 G1142，二维雅可比猜想等价于对每个 G1135 中 $h\ge3$ 的数据成立以下蕴含
$$
   \boxed{\quad
   \begin{aligned}
      &Z\text{ 为 }\mathcal W\text{ 的连通分量},\
                Z\cap\{\tau=0\}\ne\varnothing\\
      &\hspace{12mm}\Longrightarrow\
                         Z\cap\{\sigma\mathcal D=0\}\ne\varnothing .
   \end{aligned}\quad}                                        \tag{1143}
$$
连通性取代数集的 Zariski 拓扑。必要方向来自 G1142b 的逆否命题，充分方向来自 G1142a。若对这些数据都能证明 $\mathcal W$ 连通，G1141 会给出 (1143)，但 (1143) 没有要求整体连通。

## G1143b　固定数据时的证据

在约化坐标环 $\mathcal A=\mathbb C[\mathcal W]$ 中，该蕴含失败等价于存在 $p,q\in\mathcal A$ 满足
$$
         p^2=p,\qquad p=q\sigma\mathcal D,\qquad
                  \{p=1,\ \tau=0\}\ne\varnothing .
$$
若有坏分量，取它的示性幂等元。$\sigma\mathcal D$ 在该分量上为单位，逆元延到其余分量上取零。反过来 $\{p=1\}$ 开且闭，从中选取经过指定零点的连通分量即可。

因此可以先研究固定次数和系数下的理想分解与可逆元。这里没有给出排除所有这类幂等元的论证。有限个次数的连通性计算不能替代普遍的 (1143)。
