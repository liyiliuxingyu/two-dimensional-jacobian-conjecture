# 限定区间内的平移极限

## G4894a　同一类 Laurent 展开

记 $\mathcal J=\Lambda\cup\{\diamond\}$。对 $j\in\mathcal J$ 置 $\delta_\diamond=2,\ d_\diamond=N$，并令
$$
     A_j(u)=P_j^\circ(u)+\sum_{l\ge1}a_{jl}u^{-l},\qquad
                    \Psi_j(t)=\sum_{l\ge1}a_{jl}\frac{t^{l-1}}{(l-1)!}.
$$
$P_j^\circ$ 是多项式部分。只要 $K$ 取得比所有 $R_0$ 根模的两倍还大，G4893 的各 Laurent 展开在 $|u|\ge K$ 一致收敛，$\Psi_j$ 都是指数型整函数。各列有限，增长阶和各常数可取共同上界。

## G4894b　各个标记落在同一个区间

令 $V_\nu=F_\nu/\mu^2$ 对 $\nu\in\Lambda$，$V_\diamond=U$。对支撑在 $(2,R)$ 内的任意光滑紧支撑函数 $\psi$，
$$
         \lim_q \sum_k [x^{k-d_j}]V_j\,\psi(k/q)
                        =\int_2^R\Psi_j(t-\delta_j)\psi(t)\,dt .
$$
确实可将 G4863 的测试值换成 $\psi((l+d_j)/q)$。它在 $0<l\le M-d_j$ 内有支撑，且一致避开两个缩放端点，因为 $\delta_j\le2$、$d_j/q\to\delta_j$。以 G4891 或 G4893 的增长界代替 G4862，选足够高阶的分部求和，再按 G4864 逐项积分即得。

即使 $\delta_j=2$，多项式部分也只对应测试区间外的端点，不影响本式。
