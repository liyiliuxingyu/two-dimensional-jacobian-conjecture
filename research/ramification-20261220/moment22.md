# 同一条轴的两种重叠交数

## G384a　首项可逐个参数求出

固定 G383 的 $C$，略去 $D_{C,S}$ 的第一个下标。对一条有限像支 $\alpha$，记 $D_S^\alpha$ 为该支方程拉回中带标记 $S$ 的局部部分，保留全部重数。对 $S\ne T$，定义 $J^\alpha_{ST}$ 为 $D_S^\alpha,D_T^\alpha$ 的局部交数在该点上方求和后除以 $g$，系数非负。记
$$
        a_{ST}=|S\cap T|,\qquad
        \Delta_\alpha=e\sum_{P\mapsto\alpha}(k_P-1/j_P).
$$
则有精确式
$$
 \boxed{\quad
   \sum_{S\ne T}(s-a_{ST})J^\alpha_{ST}
                         =2s\delta_\alpha-\Delta_\alpha .
       \quad}                                                  \tag{384}
$$

在局部令 $P_\alpha=\pi^*B_\alpha$，$A_a^\alpha=\sum_{S\ni a}D_S^\alpha$。对给定的 $a$，$A_a^\alpha$ 在每个局部部分中是相应的 $e C$ 的拉回，或为零。原因是 $p_a$ 的像点若在 $C$ 上且属于参数 $\alpha$，则通过该点、支配 $\alpha$ 的分量中恰取 $C$，系数为 $e$，否则不取任何一条。这些除子都有局部 Cartier 倍数。于是将
$$
                 \frac1g\sum_{a=1}^M
                  A_a^\alpha\cdot(P_\alpha-A_a^\alpha)
$$
按标记展开，$(S,T)$ 的系数为 $|S\setminus T|=s-a_{ST}$。按 $p_a$ 投影，每个 $a$ 对 $W$ 的次数为 $g/M$。局部投影公式求和，正得到 G381a 的 $e(C\cdot T_\alpha)$ 在该参数上方的和。这证明 (384)。此处局部投影公式只用于没有公共分量的有理 Cartier 除子，可先乘倍数并在第二条曲线的正规化上逐点取阶。每点上方各分支的次数之和给有限映射次数，含余维一的分歧重数。

## G384b　全局式和一个未知量

记 $J_{ST}=D_S\cdot D_T/g$，包括 $S=T$ 的自交。由 G383，有
$$
    \sum_{S,T}J_{ST}=b_B,\qquad
    \sum_{S,T} a_{ST}J_{ST}= e^2\bar C^2=-s h_B+\Delta_C .
                                                               \tag{384a}
$$
后一式也可按 $a$ 汇总 (383) 的平方。相减得到 $\sum(s-a_{ST})J_{ST}=2s\delta_B-\Delta_C$，比 (384) 对各支之和恰多 $2s\delta_0$，因为不同支之间标记不交。

令
$$
 \begin{aligned}
       \Omega_C&=\sum_{S,T} a_{ST}(s-a_{ST})J_{ST},\\
       0&\le\Omega_C\le(s-1)(2s\delta_{\rm br}-\Delta_C).
 \end{aligned}                                                \tag{384b}
$$
自交项和不同支之间的项都为零，其他项由 (384) 及 $a_{ST}\le s-1$ 得上界。若存在更强的逐支重叠上界，就可把因子 $s-1$ 分支替换。特别 $e=2$ 时 $s=2$，G374–375 中一个指定的轴给
$$
                      \Omega_C=4\sum_\alpha(r_\alpha-1),
                                                               \tag{384c}
$$
因为每个不同根对在这一条轴上给一条边，共端点时 $a_{ST}=1$。若同像还有高阶轴，仍然只须对此二重轴使用 G374b 的局部有序根图，再从它的有限覆盖按次数拉回。其余部分的单值无需与本轴独立。

当一条轴的像支均光滑时 $\Delta_C=\Omega_C=0$。一般奇性时，仅有 (384) 还不能唯一确定 (384b)，需要保留或估计这个重叠量。
