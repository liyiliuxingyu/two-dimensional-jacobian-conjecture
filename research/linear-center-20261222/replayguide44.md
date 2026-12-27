# 复算入口

## G1680a　十六项

在仓库根执行本目录 [replay44.py](replay44.py)，它调用 [verify.py](verify.py) 及 Lean 并逐字比较[程序输出摘要](verify.log)及[形式化输出](lean.log)。命令见卷末。与第四十三卷相同的版本和断言设置见仓库验证记录。

- [operators](operators44.py)、[symbols](symbols44.py) 计算 G1607–1610 的算子、最高次和分母。[shared](shared44.py) 复核 G1633。[quartic](quartic44.py) 核对 G1636–1638。
- [nonzero](nonzero44.py)、[second](second44.py) 分别计算 G1614 的齐次证书和重建递推。[seventh](seventh44.py)、[sides](sides44.py) 验证 G1652–1658 中的六个因子与三次代入。
- [extend](extend44.py)、[rows](rows44.py)、[branch](branch44.py)、[close](close44.py) 生成和核对两种候选及内部分裂。表到一百零四，逐行排除只到九十九。
- [faces](faces44.py)、[twelve](twelve44.py)、[jets](jets44.py)、[exact](exact44.py) 分别处理首面理想、八层变形以及两次五层求解。

## G1680b　形式化边界

[LinearCenter.lean](LinearCenter.lean) 逐条打印四十五项辅助声明的公理依赖。包括三层微分的消元、乘数符号、若干有理数界、四次模型的消元与 Bézout 恒等式、插值不等式及最后几个系数冲突。所用基础原理只涉及命题外延、经典选择和商类型。没有把表的完备性、代数曲线几何或整体定理当成已形式化。

前卷的常规重放单独运行并比较。[前卷摘要](previous.log) 另含前卷已保存的历史输入摘要。未将可选长算例计为本次运行。[正文生成](make_chapters.py)只读取本目录的章节原文。
