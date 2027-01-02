# 形式化任意长度的乘子链

## G7601a　对每一步允许不同乘子数

[DescentChain.lean](DescentChain.lean) 在交换环中将一行记为
$$
               x^{s}T_i=\sum_{j=0}^{n-1} a_j x^{r_j}T_{f(j)} ,
$$
并要求 $f(j)<i$，$e_{f(j)}\le d+r_j$ 以及 $e_i=d+s$。每个 $j$ 对应一个非零乘子项，允许同一个先前多项式多次出现。$x$ 取 $x_8$ 时，$r_j$ 是乘子本身的第八指数，$a_j$ 吸收其余变量与常数。

$\mathrm{scaleMember}$ 与 $\mathrm{oneRow}$ 证明逐项及整行的理想包含，$\mathrm{chain}$ 用强归纳沿编号传播。$\mathrm{powerCertificate}$ 把初始编号、最终编号和幂次专门化为 [G7600](powerbound112.md) 的情形。

## G7601b　数表与定理之间的分工

同一文件另以 $\mathrm{images}$ 与 $\mathrm{noImage}$ 形式化域中强归纳和常数一的矛盾。若把理想证明和域证明分开，后者完全不需要最终指数三十三的精确值。

[形式日志](descentchainlean.log) 核对十一条声明的依赖。具体的 $184165$ 项并未在 Lean 内核逐项计算。它们由 [G7595](makew112.md) 至 [G7598](finalrow112.md) 的独立整数核乘提供。上述两种推理都共用这些输入，不能视为两份独立生成的证书。
