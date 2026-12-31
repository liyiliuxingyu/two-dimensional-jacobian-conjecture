# 形式证明的接口和边界

## G5213a　先审查输入的数据

[PolynomialPair.lean](PolynomialPair.lean) 的 Condition 只用一元多项式和系数域元素，记号 a 对应 $C$。Rows 保存 G5206 的五行及 G5206b 的多项式分解。recover 由 Condition 构造 Rows，reverse 在另给 $c\ne0$ 时从 Rows 得回 Condition。后者用 reverseCub 和 reverseSq，前者用 cubic、square 以及一元积分 primitive。

这里 Lean 的一元环自变量对应 $w$。G5206 的横向变量 $X$ 在证明中由 $m/R$ 出现，rowsDet 直接检查清分母的等式，避免了嵌套多项式环的类型转换。因而不能单从 Rows 的定义推断对任意多项式映射已作降次。

## G5213b　最后定理与前卷的区别

在 [G4768](../adjacent-coefficients-20261230/criterion77.md) 里 $A=w$，可直接用平移后的变量。这里 clear、diff、jacProof 在原二次、三次式上计算，不需假设 $D/A$ 无极点。misses 先沿 G5212 的参数计算两个像坐标，再用一元多项式恒等式排除逆像公式。

最后的 inputImpliesCounterexample 只假设特征零无限域上的 Condition。结论包括行列式值、非零性和逐点恢复不可能性。文件的 [25 条公理依赖](polynomialpairlean.log) 只用标准基础。它没有给出 Condition 的实例，也不声称该条件刻画全部反例。
