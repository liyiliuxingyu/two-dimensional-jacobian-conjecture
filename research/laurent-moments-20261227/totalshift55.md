# 总位移的精确子群

## G2829a　生成元

设 $D>2$，也允许 $h=1$。记 $\varepsilon$ 为奇偶位，置
$$
 u=(q-1)l,\quad g=\gcd(k,u),\quad C_0=((q-1)pl-1)(ql-1).
$$
则 $H$ 正好由 $(v,\sigma)\in M_a^D\rtimes P$ 中满足下式者给出，
$$
       (\sum v_i,\varepsilon(\sigma))\in
        \langle (g,pg\bmod2),(C_0,0)\rangle
                          \ \subseteq\ M_a\times\mathbb Z/2 . \tag{2829}
$$
由 G2805，相遇经线给 $(k,pk\bmod2)$，自交经线给 $(u,pu\bmod2)$，零值给 $(C_0,0)$。相遇经线必存在，因为 $\nu=0$ 只在 $D=2$ 发生。前两向量在降模前按 Bézout 恒等式合为一项。

## G2829b　没有漏掉置换条件

核含所有和零向量，$h=1$ 时用 G2789。取和以后，所得子群在 $M_a\times P$ 中仍满投到 $P$。交换子生成的子群即含 $\{0\}\times[P,P]$。这里 $[P,P]$ 为 $P$ 中全部偶置换。确实对称群时直接成立，交错群情形由 (2827) 至少五片，有完美性。由此得到 (2829) 的充分性。二片情形须单列 G2790，不能套用这个公式。
