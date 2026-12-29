# 传递核的半数支撑定理

## G2429a　陈述及归纳对象

设 $H\le S_X$，有满射 $\pi:H\to P$，其中 $A_n\le P\le S_n,\ n\ge5$。若 $N=\ker\pi$ 在 $X$ 上传递，则
$$
        \pi(a)\ne1\quad\Longrightarrow\quad
                  |\operatorname{supp}(a)|\ge |X|/2 .         \tag{2429}
$$
按 $|X|$ 归纳。单点上不可能有这种满射。若存在非平凡 $R\lhd H$，$R\subseteq N$，在 $X$ 上不传递，取其轨道作为块。所有块等大，大小严格介于一与 $|X|$ 之间。令 $D$ 为逐块保持的群，即块作用核。

若 $D\subseteq N$，则块作用群满射到 $P$ 且核传递。由归纳至少一半块被移动，其中全部点也被移动。

## G2429b　若块作用不能承担商

若 $D\not\subseteq N$，则 $\pi(D)\supseteq A_n$。对一块 $B$，设 $H_B$ 是保集子群，$K_B$ 是逐点稳定子。$H_B$ 满射到 $P$，因 $N$ 在块上传递。若有一个 $K_B$ 的像非平凡，则每块都如此。每个 $\pi(K_B)$ 正规于 $P$，故都包含 $A_n$。于是
$$
              \pi(D\cap K_B)\supseteq
                         [\pi(D),\pi(K_B)]\supseteq A_n ,
$$
因为 $D,K_B$ 都正规于 $H_B$。但 $D\cap K_B$ 是 $D$ 在各块上的作用核，交平凡，违反 G2308。故所有 $K_B\subseteq N$。

这样每个块稳定子的块内作用都满射到 $P$ 且核传递。对 $a$ 保持的块用归纳，对其移动的块直接计入全部点，即得 (2429)。
