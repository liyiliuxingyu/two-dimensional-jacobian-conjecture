# 两列等差数的高次因子

## G1999a　分母的两因子须一起比较

用 G1998b 的选法。取 $i=0,\ldots,d-1$，置
$$
    v_i=a+t i,\quad u_i=dt-v_i,\quad
           J_i=(n+P v_i)/t,\qquad P u_i+tJ_i=n+Pdt .
$$
恰有一个下标 $b$ 使 $d\mid u_b$，以下所有乘积及最小公倍数都去掉它。要研究的分母为 $t u_iJ_i$，可去掉公共因子 $t$。反设没有所求的严格最大阶。

对任一素数 $T$，若 $J_i$ 的最大 $T$ 阶 $A$ 严格大于所有 $u_i$ 的阶，则 $J_i$ 的这个最大阶至少出现两次。事实上 $T\ne P$ 因 $n<P$。若 $T=t$，所有 $u_i$ 都是单位，结论直接成立。否则假定只在 $i$ 出现，记 $c=\operatorname{ord}_T u_i<A$，则常数 $n+Pdt$ 的阶为 $c$。在任何其他位置，若 $J$ 的阶大于 $c$，相应 $u$ 的阶恰为 $c$，乘积的阶小于 $A+c$。若 $J$ 的阶至多为 $c$，仍因 $u$ 的阶小于 $A$ 而得同样结论。矛盾。

所以在最大阶超过 $u$ 列时，必有 $T^A\le d-1$，因为 $J_i$ 的公差为 $P$，且有两个达到最大阶的下标。这里没有把一个因子的最大阶直接当成乘积的最大阶。

## G1999b　删掉一个下标的损失

记 $\Lambda(s)=\operatorname{lcm}(1,\ldots,s)$，并令
$$
  x=\max(b,d-1-b),\quad B=\Lambda(d-1)/\Lambda(x),\qquad
    C=\begin{cases}1,&t>d,\\ d-1,&t<d.\end{cases}
$$
$u_i$ 列中保留了长度 $x$ 的连续下标。因此对 $T\ne t$，每个 $T^a\le x$ 都在某个 $u_i$ 上整除。结合 G1999a 得
$$
             \operatorname{lcm}_i J_i
                    \le B C\operatorname{lcm}_i u_i .         \tag{1999}
$$
确实除 $t$ 外，各素数的超额指数分别被 $B$ 的相应指数控制。公差素数 $t$ 若有超额，整次幂至多 $d-1$，单独用 $C$ 控制。这里写的是数值不等式。
