# 检查整除步骤的边界

## G3743a　两份整数形式化

[SupportStep](SupportStep.lean) 对非负费用的三片差、约去 $\lambda$ 以后的混合分裂不等式、单后继分类和两种比值变化分别给出整数证明。特殊步把 $j(m/\lambda)=5$ 保留下来，因此没有误允 $m/\lambda=2$。[LastMixed](LastMixed.lean) 检验平衡、三的正因子和及零方向在场或不在场时的约束。各条定理的依赖见[第一份输出](supportlean.log)和[第二份输出](lastmixedlean.log)。

## G3743b　无穷族与算例

[families64.py](families64.py) 用符号恒等式核对无界 $f$ 的两类结果。G3742 的有限部分以一或二的因子分拆直接生成，另验 $\gcd(j,f)$、$W=jM-fJ$ 和 $J/\Phi\le3$，见[实际输出](families.log)。

已有的检查不包括 G3728 的仿射直线纤维化、G3734 的首面注入或 G3736 的一致隐函数论证。必须另查实际负方向对应哪些有限曲线，不能由整数行涉及的 $J_i$ 就断定有真分歧。
