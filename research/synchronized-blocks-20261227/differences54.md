# 先确定纯平移的坐标差

## G2574a　两个交换群

将 $G$ 中置换统一记为 $(v,\sigma)$，即从 $i$ 出发用 $v_i$ 移动。记
$$
          K=\ker(G\to P)\subseteq D^n,\qquad
          T=\langle k_i-k_j:k\in K,\ i,j\in I\rangle\le D .
$$
$K$ 是纯平移群，在 $P$ 置换坐标下不变。因纯平移不受各组换原点影响，G2573 给 $T\le W$。记 $\mathbf e_i(u)$ 为第 $i$ 坐标等于 $u$、其余为零的向量。

## G2574b　从一对坐标取差

对 $k\in K$ 及 $i\ne j$，取一个把 $j$ 送到 $i$ 的三轮换 $\rho$。向量 $k-\rho k$ 支撑至多三个坐标，且在 $i$ 上取值 $k_i-k_j$。这里 $\rho k$ 指共轭平移得到的新向量。另取两个在该三元集以外的坐标 $p,q$，再以 $(i\,p\,q)$ 作差，得到
$$
                 \mathbf e_i(k_i-k_j)-\mathbf e_p(k_i-k_j)\in K .
$$
由二传递性以及加法，
$$
         \mathcal A(T):=\{u\in T^n:\ \sum_i u_i=0\}\subseteq K .
$$
另外 $\tau_s^E$ 在支撑内各坐标同为 $a_s$，支撑外为零，故 $a_s\in T$。接下来的关键是证明全部额外闭路位移也在 $T$ 内。
