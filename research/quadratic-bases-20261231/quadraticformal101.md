# 核对二次排除和奇偶限制

## G6726a　形式化的代数步骤

[QuadraticGap.lean](QuadraticGap.lean) 对域上的固定点微分、固定顶点的行列式和积分模型外积进行代数核对。在自然数中验证
$$
 (2n+1)d\mid 2jt\quad\Longrightarrow\quad 2n+1\mid jt,
 \qquad (2n+1)d=2t\quad\Longrightarrow\quad 2\mid d .
$$
另验 $2t=s$ 时不可能 $s=1$，以及 $a\ge3$ 后的下界和与最小短边的比较。共八条局部定理，见[记录](quadraticgaplean.log)。

## G6726b　逻辑分界

图的存在、$X_J$ 上的换片必保持内在底、零纤维上的单值轨道与分歧指数之间的关系仍是手证。特别最后两条自然数定理含有假设 $a\ge3$。G6717 提供排除二次的手证，并没有由形式化工具自动推出这一假设。
