# 要比较哪些列

## G4882a　序列中固定的有限指标集

对 $\nu\in\mathbb Z_{\ge0}^s$，置
$$
 n_\nu=|\nu|,\quad d_\nu=\sum_i \nu_i d_i,\quad
       \delta_\nu=\sum_i\nu_i\delta_i,\qquad
       \Lambda=\{\nu:\delta_\nu\le2\}.
$$
多重指标下标与原组的单下标分开。$\delta_1>0$，故 $\Lambda$ 有限，且超过二的 $\delta_\nu$ 有最小值 $\delta^+$。取
$$
           2<R<\min(9/4,\,2+\delta_1,\,\delta^+),\qquad
           M=\lfloor Rq\rfloor,\qquad m_\nu=M-d_\nu .
$$
充分大时恰好 $\nu\in\Lambda$ 才有 $m_\nu\ge0$。因为 $d_1/q$ 有正下界，需核对的总次数有统一界。同时 $M-N<d_1,\ M<2N-1$。

## G4882b　多项式列的截断

把 G4850a 形式延长到 $x^{M+1}=0$，
$$
       (1-\theta/L)\mathcal F^2=(1-2\beta)\mathcal H^4+
                                     2\beta \mathcal H^2\mathcal F ,
          \qquad [x^0]\mathcal F=1 .
$$
因 $M/L\to R/4<1$，乘子 $2(1-k/L-\beta)$ 充分大时都非零。逐级比较 $x$ 的幂，得唯一
$$
             \mathcal F=\sum_{\nu\in\Lambda} z^\nu x^{d_\nu} F_\nu(x),
                           \qquad \deg F_\nu\le m_\nu .
$$
每个 $z_i$ 至少伴随 $x^{d_i}$。不同列在同一个 $x$ 次数相遇时继续保留各列。
