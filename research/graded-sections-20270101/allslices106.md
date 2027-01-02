# 所有整数层在辅助曲线上的限制

## G7144a　同时允许没有长点

回到 G7088 的假设，允许 $D=0$。写 $W_K=\mathcal V_{K/g_0}$，$W_0=\mathbb C$，$W_1=W$。在一般 $P$ 曲线的完备模型 $C_P$ 上定义
$$
     M_K=K\sum_{\text{长点}}p_j+
                      \sum_{\text{短点}}\lfloor KR_j/s_j\rfloor p_j .
$$
G7093 给点的真实局部次数。故任意 $H\in W_K$ 在这些点上的极阶都不超过相应系数，其余点正则。

对一般 $\lambda$，若 $H|_{P=\lambda}=0$，则 $H=(P-\lambda)T$，$T$ 为多项式。每个正组 $P-\lambda$ 都达到极阶上界，每个零组的剩余非常数，故 $\nu_i(P-\lambda)=E_i/g_0$。由乘法可加性得到 $T\in W_{K-1}$。反向也成立。

## G7144b　比较相邻层

由 [G7056](../paired-branches-20270101/positivejumps105.md) 和 [G7061](../paired-branches-20270101/indexdefects105.md)，正权只能在 $K/g_0$ 处跳跃，所有许可低项及共用最高项均可实现。于是
$$
   \dim W_K-\dim W_{K-1}
             =1+\sum_{O>0}\lfloor K N_O/s_O\rfloor
             =1+\deg M_K .
$$
G7093 已复核 $C_P$ 亏格零。因此每个 $K\ge1$ 都有
$$
      W_K/(P-\lambda)W_{K-1}\simeq L(C_P,M_K).
$$
这一次没有把两个相邻整数权的差近似为导数，也无需 $K/g_0<u$。与 [G7053](../paired-branches-20270101/extension105.md) 的一般 $F$ 纤维同构不同，这里用到了分歧取等与辅助曲线有理。
