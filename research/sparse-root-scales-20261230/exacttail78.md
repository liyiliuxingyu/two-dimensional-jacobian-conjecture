# 低次序列的精确主项

## G4851a　单调数列

为免与项数混淆，本卷用 $\sigma$ 记 [G4830](../adjacent-coefficients-20261230/radius77.md) 的收敛半径。用 $b_n=(2n+1)a_{n+1}$，$d_n=\sigma^n b_n,\ e_n=\sigma^n a_n$。沿用 [G4831](../adjacent-coefficients-20261230/regularbound77.md) 的结论，$d_n$ 递减，且对任意 $c_0>0$，
$$
            n^{-1/2}\sum_{k\ge0}d_k e^{-c_0 k/n}
                      \longrightarrow(\sigma c_0)^{-1/2}.
$$
这里单调性只需前卷低次序列的对数凸性。下面给出从该式到逐项渐近的推导。

## G4851b　把测试区间移到紧集

在 $[0,1]$ 上取正测度
$$
            \nu_n=n^{-1/2}\sum_{k\ge0}d_k e^{-k/n}\delta_{\exp(-k/n)} .
$$
对所有非负整数 $j$，第 $j$ 阶矩趋于 $1/\sqrt{\sigma(j+1)}$。这也是把
$$
                    \frac{e^{-t}}{\sqrt{\pi\sigma t}}\,dt,\qquad t>0
$$
经 $t\mapsto e^{-t}$ 推到单位区间得到的测度的矩。计算用 $t=u^2/(j+1)$ 和高斯积分。由于总质量一致有界，多项式一致逼近给出对所有连续函数的弱收敛。

特别在极限测度不给质量的任意有限组分点上，允许测试函数有跳跃。可在分点附近以连续函数上下夹逼，其积分差随邻域变小而趋于零。
