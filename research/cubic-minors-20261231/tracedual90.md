# 用两个迹对偶格复核重根问题

## G5808a　一般设置

令 $T=T(u),x=x(u)$ 为复多项式，$\deg T=m\ge2$，$\mathbb C(T,x)=\mathbb C(u)=K$。记
$$
  A=\mathbb C[T],\quad R=A[x]\subset B=\mathbb C[u],
          \quad \Phi(X,T)=\min_{\mathbb C(T)}x .
$$
$x$ 整，故首一方程 $\Phi$ 的系数在 $A$，且次数为 $m$。$R$ 和 $B$ 各自有从零次到 $m-1$ 次的幂基。对任一满格 $L$ 置
$$
 L^\vee=\{v\in K:\operatorname{Tr}_{K/\mathbb C(T)}(vL)\subset A\}.
$$
迹配对非退化，因 $v\ne0$ 可取 $v^{-1}$ 配对得 $m$。故按基对偶两次得到原格。

## G5808b　只用原环的乘法表

给定一个首一最小方程 $D(Z)$ 以及根 $w$，仍设次数为 $m$。在 $A[w]$ 上令 $\lambda$ 为 $w^{m-1}$ 的系数。配对 $(b,c)\mapsto\lambda(bc)$ 的矩阵反对角为一，反对角以前全零。故行列式为单位，任一 $A$ 线性泛函唯一写成 $\lambda(b\,\cdot)$，$b\in A[w]$。

下节用乘法的矩阵迹计算对应的分母，避免在 $T'(u)=0$ 处取商值。目标是从导子的等号检查 [G5758](../trace-interpolation-20261231/polarlagrange89.md) 的包含关系。
