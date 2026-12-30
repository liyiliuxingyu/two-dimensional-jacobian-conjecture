# 将四个共轭的计数扩至偶次分支

## G5118a　无穷处的四个次数

置 $\alpha=\deg A$，一次时令 $z=q$。在 $w=b^2-cb^4$ 上，
$$
             f(b)=G(w)+4C(w)(1-cb^2)-4D(w)/b,
                      \qquad C=A/w .
$$
用 [G5052](../ramification-traces-20261230/fourwronskian80.md) 的行列式 $\Omega$，四列是四个共轭对 $w$ 的一至四阶导数。对相反数先作和差，两偶列微分前可取 $G+2C$ 和 $C\sqrt{1-4cw}$。两奇列由 $D(w)/b$ 在两个不同平方值上给出。如 [G5053](../ramification-traces-20261230/wronskianend80.md)，第二项的符号不同，常系数相消后得四个次数
$$
     \alpha+2z,\quad \alpha-1/2,\quad
                 \alpha+z-1/4,\quad\alpha+z-3/4.
$$
均非零且两两相异。因此 $\Omega$ 非零，无穷次数为 $4\alpha+4z-23/2$。

## G5118b　有限点只有两个底值需要另算

对每个参数记 $E_b=(m_b-4)_+$。对 $w$ 的一般无分歧纤维，行列式的阶至少是四个 $E_b$ 之和。因为 $f-f(b)$ 的局部阶不小于 $m_b$，直到四阶导数仍有此下界。对 $w=1/(4c)$，[G5055](../ramification-traces-20261230/wronskianram80.md) 的证明只用每对合并的两列、局部二重投影和上述消失阶，故仍给 $-5+\sum E_b$。

零底点的 $f$ 可能有较高阶相消，不能直接使用一次分支的 $m_0\le2$。
