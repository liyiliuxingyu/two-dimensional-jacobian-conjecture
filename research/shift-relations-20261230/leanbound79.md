# 两条形式核验与证明边界

## G4968a　商环可以有重根

[CriticalDegree.lean](CriticalDegree.lean) 的 degreeBound 在任意域上取非零 $P,M$。若 $b\in K[w]/(P)$ 满足 $M(b)=0$，且某多项式 $R$ 满足 $R(b)=w$，则由 $K[x]/(M)$ 到该商的代入映射满射，比较向量空间维数即得 $\deg P\le\deg M$。证明直接用 AdjoinRoot 的幂基，不要求 $P$ 不可约。

criticalBound 使用 $D=AB,\ k+2rB+3hB^2=0,\ \mathcal J(w,B)=0$ 等商环等式，从 $c\ne0$ 构造 $B$ 的逆元，再用给定的限制式得到次数比较。见[六条输出](criticaldegreelean.log)。在 G4960 中取 $P=N,\ M=M^\circ$。有理量能否进商环仍需事先查分母。

## G4968b　形式化的次数运算

[QuadraticCut.lean](QuadraticCut.lean) 检查中心导数等式、局部乘法矩阵的行列式、四项首式非零、例外分支冲突及最终的整数界，共[十条命题](quadraticcutlean.log)。Laurent 主项比较和 G4961 的局部长度分解仍是手写证明。G4964 的排除可只用 G4960，不依赖更强的长度等式。

本组不处理 $A$ 为一次的情形，也没有把任意潜在反例化成这样的二次坐标。[G4799](../adjacent-coefficients-20261230/quadraticbound77.md) 的结论在此被收紧，[G4775](../adjacent-coefficients-20261230/leancriterion77.md) 的条件反例定理仍须一组实际输入。
