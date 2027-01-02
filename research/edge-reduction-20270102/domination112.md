# 极大局部子环的赋值性质

## G7573a　先让一个逆元成为整元

沿 [G7572](localring112.md)。若 $x\in\mathbb C^\times$ 不在 $V$ 中，则 $\mathfrak m V[x]=V[x]$。否则取包含这个真理想的极大理想 $\mathfrak q$，局部化 $V[x]_{\mathfrak q}$ 仍嵌于 $\mathbb C$，$\mathfrak q\cap V=\mathfrak m$。所得局部环含有 $x$，严格支配 $V$，矛盾。

于是有 $1=a_0+a_1x+\cdots+a_dx^d$，其中 $a_i\in\mathfrak m$，$d\ge1$。因 $1-a_0$ 可逆，乘以 $x^{-d}$ 后再除以 $1-a_0$，得到 $x^{-1}$ 在 $V$ 上的首一整方程。

## G7573b　有限生成时极大理想不能生成一

若 $y\in\mathbb C$ 在 $V$ 上整，$V[y]$ 由有限多个元素 $v_1=1,\ldots,v_s$ 作为 $V$ 模生成。若 $\mathfrak m V[y]=V[y]$，则有矩阵 $M$ 的元素都在 $\mathfrak m$ 中且 $v=Mv$。左乘 $I-M$ 的伴随矩阵得 $\det(I-M)v=0$。但该行列式模 $\mathfrak m$ 为一，是单位，与 $v_1=1$ 矛盾。

故 $\mathfrak m V[y]$ 为真理想。依上节的局部化论证，极大性迫使 $y\in V$。取 $y=x^{-1}$ 即得赋值性质。这个证明也给出了 $V$ 在 $\mathbb C$ 中整闭。
