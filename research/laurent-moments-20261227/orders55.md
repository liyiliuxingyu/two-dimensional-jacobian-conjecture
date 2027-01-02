# 一个根处的消失阶迫使尾项为零

## G2742a　在一个剩余类中递推

由 G2738 可只保留 $n=d+iA$ 的项，置
$$
             C_i=V_{d+iA},\qquad W_i=B F^i C_i\in\mathbb C(z).
$$
其中 $i$ 取全体整数，充分小时为零。将 $n=d+iA$ 代入 (2737)，乘 $B F^{i-1}/A$，得到
$$
          W_i'=-(\tau+i-1)H'W_{i-1}
                         -(\gamma/A)B\,{\bf1}_{i=1}.           \tag{2742}
$$
因此 $W_i$ 其实都是多项式。由最低处向上归纳，右侧为多项式时左侧的有理原函数无有限极点。

## G2742b　比较两个增长率

固定一个 $b$ 重根 $\alpha$，$b\ge2$。对 $i\ge0$，必有
$$
                      \operatorname{ord}_\alpha W_i\ge b(\tau+i).
$$
若 $W_1\ne0$，则对每个 $i\ge2$，(2742) 说明 $W_i$ 也非零。因 $H'(\alpha)\ne0$ 且 $W_i(\alpha)=0$，其阶恰比前一阶大一。于是
$$
       b(\tau+i)\le\operatorname{ord}_\alpha W_1+i-1
                            \qquad(i\ge1),
$$
与 $b\ge2$ 矛盾。所以 $W_1=0$，由递推及根处零值，全部 $i\ge1$ 的 $W_i$ 都为零。此论证没有要求 $H$ 的次数小于 $F$ 的次数。
