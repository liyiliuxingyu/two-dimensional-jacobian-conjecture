# 从原线等式读出一个底值的实际贡献

## G7232a　有限底值的自然组合

仍记 $\alpha=A_c/g_0$，$H'_c$ 为 G7174 的局部和。定义
$$
           L_c=\alpha+H'_c .
$$
由 G7228 的原线等式及 G7169，把非原线组按轨道求和即有
$$
      L_c=\sum_{O\ne0}
             \big(r N(d_O-\theta_O)+rN-N/l\big).
$$
每条轨道的 $d_O$ 为其中心的最高指数。原线自身贡献零。严格分离给 $d_O>\theta_O$，且 $rN\ge N/l$。每个括号为正整数，因为 $rd_O$ 是整数且 $l\mid N$。当 $c$ 不是根时和为空。

## G7232b　一整个首项类的下界

沿 G7228 的 $i,I,M,b,d$，在新尺度记对角距离为 $\theta_i$。把新高度零等式与原线相减，得到
$$
       \sum_{j\in I}N_j(d-d'_{ij})
           =bd+\sum_{\substack{j\ne0\\j\notin I}}N_j(d-d_j)_+
           \ge bd .
$$
对 $j\ne i$ 有 $d'_{ij}>\theta_j$，而 $d'_{ii}=\theta_i$。故
$$
                    L_c\ge\sum_{j\in I}N_j(d-\theta_j)\ge bd .
$$
若 $I$ 内有另一个中心，后一不等式严格。即使 $I$ 没有包含其首项的全部共轭，也能取上述部分和，因为其余质量差及轨道修正均非负。
