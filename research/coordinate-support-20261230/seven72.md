# 单支撑与多支撑合并

## G4430a　六次的最后七种组合

单条六次在 G4422 的一个匹配根不等式和正向坐标检查之后，首指数的必要组合列为
$$
  \begin{array}{c|c|c|l}
     \alpha&t&\text{匹配轨道之外的首指数}&\text{排除依据}\\ \hline
     -1/5&1&1&\mathrm{G4422}\\
     -2/5&1&2&\mathrm{G4423}\\
     1/3&2&\varnothing&\mathrm{G4424}\\
     1/2&3&\varnothing&\mathrm{G4424,G4425}\\
     -1/2&2&2,0&\mathrm{G4426}\\
     -1/2&2&3,-1&\mathrm{G4426}\\
     -1/2&2&1,1&\mathrm{G4427}\text{ 至 }\mathrm{G4429}
  \end{array}
$$
此表的第三列不含首系数旋转得到的 $ht$ 个根。[sixth72.py](sixth72.py) 从前卷程序给出的三十一组必要数据再筛得这七组，另查差商次数、配方与极阶，见[实测](sixth.log)。枚举与手写分类共享初始的接触不等式。

## G4430b　当前范围

由 [G4345](../quartic-support-20261230/boundall71.md)、G4421 与上述逐项推导，在 G4373 的全部假设下，得到
$$
 \boxed{\quad 7\le\sum_{i\in E}n_i\le N_T-r,\qquad
            7m\le G_0\le r-2,\qquad r\ge7m+2 .\quad}
$$
$n_i$ 只计不同因子关于 $u$ 的次数，不计分母重数。[SingleSix.lean](SingleSix.lean) 验证十二条局部定理，见[报告](singlesixlean.log)。该下界仍为条件性手写证明候选。
