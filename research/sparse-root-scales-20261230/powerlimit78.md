# 从区间和到逐项渐近

## G4852a　在一点两侧夹住

若 $0<a<b'<\infty$，在 G4851 的单位区间上用 $1/x$ 乘相应区间的指示函数得到
$$
          \frac1{\sqrt n}\sum_{a n\le k<b'n}d_k
               \longrightarrow\int_a^{b'}\frac{dt}{\sqrt{\pi\sigma t}} .
$$
取 $a=1,\ b'=1+\eta$ 与 $a=1-\eta,\ b'=1$ 两组，$0<\eta<1$。因 $d_k$ 递减，前一组平均值不超过 $d_n$，后一组不小于 $d_n$。两组项数除以 $n$ 都趋于 $\eta$，令 $\eta\downarrow0$ 得
$$
     d_n\sim\frac1{\sqrt{\pi\sigma n}},\qquad
     e_n=\frac{\sigma d_{n-1}}{2n-1}\sim
                    \frac{\sqrt{\sigma}}{2\sqrt\pi}\, n^{-3/2} .
$$

## G4852b　重叠区间的权

沿序列置 $w_k=e_{N-k}/e_N$，则对 $0\le k/q\le1$ 有
$$
             w_k-W(k/q)\longrightarrow0\quad\text{一致},\qquad
             W(t)=(1-t/2)^{-3/2}.
$$
因为 $N-k\ge q+1$，上面的渐近对这批下标同时适用。由 G4850，所需高次系数在重叠区间写为
$$
              [F]_k=C_q\gamma_q^k w_k,\qquad
                    \gamma_q=-\alpha\sigma/(3c)
$$
且 $C_q\ne0$。不假设等比因子为正或为实数。
