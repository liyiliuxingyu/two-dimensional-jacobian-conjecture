# 五进提升与一个精确赋值

## G1782a　半径再次线性增长

令 $F=f_r(zw^5)$。对每个 $a\ge1$，
$$
       F\equiv F_0+\sum_{j=1}^{a-1}5^j P_j(w)\pmod{5^a},
                   \qquad \operatorname{rad}P_j\le150j-72 .
$$
用 G1780–1781 的逆 $L^{-1}$ 取 $P_j$ 为 $-R(B)/5^j$ 的逆像的逐系数代表，$B$ 是到前一层的和。按 G1774b，归一化、$A_0$ 与求导的额外开销至多 $7+6+7$，逆算子给三十三。$F_0$ 半径至多二。若正下标因子数为 $d$，下标和为 $I$，几何和总步数为 $l$，则
$$
        \operatorname{rad}P_j\le 69-74d+l+150 I\le150j-72 .
$$
最后一步用 $I+l\le j$，并在 $d=0,1$ 时分别用 $I=0,\ I\le j-1$。这证明了归纳断言。对 $k\ge1$，$F W$ 模 $5^{k+1}$ 因而能取半径至多 $150k$ 的代表。

## G1782b　移动系数

设 $q=2/r,\ 5\nmid m,\ e-u\ge2,\ u\ge1$，置
$$
 \begin{gathered}
       J_r=\nu_5\binom{6qm-1}{qm-1},\qquad k=e-u+J_r ,\\
              D=5^u\ge200k,\qquad n=qm5^e-D+1 .
 \end{gathered}
$$
则
$$
                       \nu_5([s^n] f_r)=k .                   \tag{1782}
$$
此处的 $J_r$ 调整了上标中的倍数，不能沿用三进时的数字。
