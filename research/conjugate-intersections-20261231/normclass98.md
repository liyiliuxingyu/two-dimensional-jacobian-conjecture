# 有限态射上真正的纵次数等号

## G6489a　求和的是所有换片后的截面

仍在 G6488 的情形。由 G6475 的证明，$F/I$ 为循环扩张，群记为 $C_n$。$T_F$ 是 $T_I$ 在 $F$ 中的有限正规化，故换片作用延至 $T_F$。设 $\phi:T_F\to T_I$。有
$$
                    \phi^*\mathscr A_I
                         \simeq\bigotimes_{\gamma\in C_n}
                                            \gamma^*\mathscr A_F .
$$
确实 $x$ 在 $I$ 上的齐次最小多项式一般点是对 $F$ 的各共轭齐次式之积。各因子处处有非零系数向量，乘积也处处非零，因此所得射影态射无公共基点，并与下层态射拉回在稠密开集一致。拉回 $\mathcal O(1)$ 即得该式。

## G6489b　何时取等

由 [G6410](../companion-contacts-20261231/degreeinequality97.md) 的数值等号，$r_I=nr_F$ 当且仅当 $\phi^*\mathscr A_I\equiv n\mathscr A_F$。若这一等式成立，左端在群下不变，故每个 $\gamma$ 都保持 $\mathscr A_F$ 的数值类。反向由上式。

这给出两步判据。先用 $\sigma_I=n\sigma_F$ 核实有限性，再查换片是否固定极化的数值类。不能仅因换片保持边界就直接推断它保持所有截面。
