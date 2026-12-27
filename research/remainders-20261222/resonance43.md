# 三个可能很高的变形项

## G1590a　先后清除

设 $s=T^{-1}$。用下列形式对匹配 $P,Q$ 的前三层
$$
   T^p A(s,w)^p D(V(s,w)),\qquad T^2 A(s,w)^2 H(V(s,w)),
   \qquad A(0,w)=1,\quad V(0,w)=w .
$$
初始令 $A=1,V=w$。若已匹配到相对第 $r-1$ 层，记第 $r$ 层差为 $\Delta P,\Delta Q$，已去掉 $T^{p-r},T^{2-r}$。可唯一写成
$$
   \Delta P=pD a+D'v,\qquad \Delta Q=2H a+H'v,\qquad
                    (p+2-r)a+v'=j .                         \tag{1590}
$$
前两式的行列式为 $\Lambda$，所以 $a,v$ 是多项式。第三式由首外积在 $T\mapsto T+T^{1-r}a,\ w\mapsto w+T^{-r}v$ 下的变化得出，$j$ 是两对在该层的行列式系数差除以 $\Lambda$。将 $a s^r,v s^r$ 分别加入 $A,V$ 就得到此层修正。

当已匹配的各层中 $A$ 的系数都是常数、$V$ 的系数关于 $w$ 至多一次时，比较对的行列式为
$$
                 \Lambda(TA)^{p+1}\,\partial_T(TA)\,V_w .
$$
故系数与 $w$ 无关，且 $\deg_w \Delta Q\le2N$。前两层的 $j$ 都是常数。第三层还允许 $j$ 至多一次，以便证明 (1589a)。

## G1590b　幂次共振

若 $j$ 为常数且 $b=\deg v\ge2$，则由 $\deg_w\Delta Q\le2N$，
$$
                   2N-2b/(p+2-r)=0 .
$$
若 $j$ 至多一次，同一结论对 $b\ge3$ 成立。恰有三个例外次数，可以依次用
$$
 \begin{array}{c|c|c}
 r&b&\text{目标变换}\\\hline
 1&(p+1)N&P\mapsto P+\theta Q^{(p-1)/2}\\
 2&pN&Q\mapsto Q+\theta\\
 3&(p-1)N&P\mapsto P+\theta Q^{(p-3)/2}
 \end{array}
$$
消除。因为 $\Lambda v=pD\Delta Q-2H\Delta P$，每次改变量都恰有表中次数，且不影响更早的层。三次操作均保留 (1589) 及原行列式，也都不改 $H,F$。消去后再用同一次数比较即可。故前三层中 $a$ 是常数、$v$ 至多一次，只有 (1589a) 的第三层允许 $a$ 至多一次、$v$ 至多二次。
