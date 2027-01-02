# 每个底式的解析代表

## G4889a　先在多项式中取逆

若 $\nu\in\Lambda,\ n=n_\nu\le4$，取
$$
     c_\nu=\frac{4!}{(4-n)!\prod_i\nu_i!},\qquad
     Q_{q,\nu}=(L_\nu^0)^{-1}
               \left(c_\nu H^{4-n}\prod_i(\mu H_i)^{\nu_i}\right).
$$
输入多项式次数 $o(q)$，而 $m_\nu/q\to R-\delta_\nu>0$，故可不用截断取逆，逐项除以 $1-(d_\nu+k)/L$ 即可。$n>4$ 则置 $Q_{q,\nu}=0$。

因此 $S(W^4)$ 各列都可取解析代表
$$
                  V_{q,\nu}=\frac{Q_{q,\nu}}{H^4 D_*^{A n_\nu}} .
$$
第零列有 $\sup |V_{q,0}-1|\le1/64$。为取各列的解析平方根，还需对其他列说明全圆盘上的界，不能只用商范数。

## G4889b　局部频率的极限

由 G4858 的伴随矩阵证明，对固定 $\nu$ 有
$$
           Q_{q,\nu}(e^{-u/q})/\mu^4\to R_\nu(u)
$$
在紧集一致。$n\le4$ 时，极限由下式唯一确定，
$$
        R_\nu'+(4-\delta_\nu) R_\nu
                =4c_\nu P_*^{4-n}\prod_i P_i^{\nu_i}.
$$
因为输入的频率仍为有界项数个趋零的数，求逆矩阵的对角极限是 $1-\delta_\nu/4\ge1/2$。$n>4$ 时 $R_\nu=0$。特别 $R_0=\mathcal R(P_*)$。
