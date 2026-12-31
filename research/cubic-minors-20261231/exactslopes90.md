# 六结点与八结点模型的另一检验

## G5886a　只用斜率和截距

[dualcurve90.py](dualcurve90.py) 先按 G5878 的自由基写出乘 $b$ 及乘 Hessian 行列式的矩阵，再用精确多项式算判别式和范数。对 [G5426](../extra-meridians-20261231/fourmodel85.md) 的 $F_6$ 及 [G5703](../outer-parity-20261231/eightelliptic88.md) 的 $F_8$，三种次数如下。
$$
 \begin{array}{c|ccc|c}
        &\deg D&\deg H&\deg J&\operatorname{ord}_{a=0} J\\ \hline
     F_6&38&6&20&12\\
     F_8&69&9&42&24
 \end{array}
$$
将 $J$ 按重数作无平方分解，达到 G5885 门槛的只有斜率零。零处乘 $b$ 的特征多项式依次为
$$
           (b^2-27/65536)^3,\qquad
           (b^2-1660753125/4)^4 .
$$
于是没有额外的截距。这是对两个模型一次图排除的又一复算，未用 [G5697](../outer-parity-20261231/degreeonegraphs88.md) 至 [G5698](../outer-parity-20261231/fivelow88.md) 的系数消元。

## G5886b　其他检验

另以常数、二重根、三重根及两个二重根的 $P$ 检查次数及平方商。见[输出](dualcurve.log)。这些有限模型不能代替 G5880 的奇异点论证。

[DualBudget.lean](DualBudget.lean) 分别核对两种部分分式的误差、无序对计数、分歧扣除及有理成员的整数预算，共九条局部定理。见[依赖](dualbudgetlean.log)。未把局部曲线的正规化和所有判别式运算形式化。
