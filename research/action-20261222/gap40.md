# 最高两列给出不可能的整数差

## G1281a　不需要素数假设

在 G1270 的径向假设下，暂设没有逃逸射线。取 G1273 的一个 $A$ 极点，记
$$
              \alpha=r/d,\qquad \Delta=i_*-h .
$$
由 (1273)、(1274)，
$$
                         0<\alpha<\Delta<j=e-h .             \tag{1281}
$$
取 (1275) 的 $P_*=P$。令 $p_0=eb-ha$。由于 $[X^a]P=Y^b$，第一行按 $T$ 展开得到
$$
 \begin{aligned}
     [T^a]&=u^{p_0},\\
     [T^{a-1}]&=a u^{p_0+h}\phi(u)
                      +u^{-h(a-1)}([X^{a-1}]P)(u^e) .
 \end{aligned}                                                \tag{1281a}
$$
因此 $\deg f_{p_0}=a$，$\deg f_{p_0-\Delta}=a-1$。第二个次数必须精确核查。在该列首项，$\phi$ 的最高极项给系数 $a a_{i_*}\ne0$。另一加数要达到同一次数就要 $e$ 的倍数等于 $eb-i_*$，这由 $0<i_*<e$ 不可能。$T^a$ 在此下标也没有贡献。

## G1281b　使用同一个点两次

(1275a) 在同一个 $B_*$ 上分别给出
$$
 \begin{aligned}
 p_0&=\alpha a+(j-\alpha)\operatorname{ord}_{B_*}g_{p_0},\\
 p_0-\Delta&=\alpha(a-1)
                      +(j-\alpha)\operatorname{ord}_{B_*}g_{p_0-\Delta}.
 \end{aligned}
$$
两个 $g$ 都非零，因为两个 $f$ 非零。两零阶的差等于 $(\Delta-\alpha)/(j-\alpha)$，由 (1281) 严格介于零和一之间，矛盾。故
$$
         \boxed{\qquad\text{G1270 的径向假设}\quad
                        \Longrightarrow\quad E_Z\ne\varnothing .\qquad}
                                                               \tag{1281b}
$$
本节没有使用 G1278 的最小性。
