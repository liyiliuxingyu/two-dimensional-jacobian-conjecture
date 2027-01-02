# 复算入口和覆盖范围

## G1603a　程序记录

在仓库根用保留断言的 Python 运行 [replay43.py](replay43.py)。按顺序重跑 [verify.py](verify.py) 及 Lean，逐字比较输出。版本与前卷相同。九项程序分别为

- [compat](compat43.py) 核对五次式与二次域约束，含约化次数。
- [frontier](frontier43.py)、[partial](partial43.py)、[higher](higher43.py) 分别比较八十三、偏次数十六十七、八十九的两套候选。保留筛选条件和截断前的断言。
- [double](double43.py) 从对数导数重新取 G1568 的两个系数。
- [octave](octave43.py) 与 [direct](direct43.py) 从两种表示核对 G1573 的线性方程。后者只复核指定素位上的末支。
- [ratios](ratios43.py) 验证 G1579、G1584、G1586 的代数式。[recursions](recursions43.py) 验证三层比较中的乘数和消去。

[摘要](replay.log) 和 [分项记录](verify.log) 只覆盖上述内容。可选参数见脚本。前卷常规命令已实跑，历史串联所需的 [previous.log](previous.log) 由前卷保存的输入摘要和本次复跑结果组成。没有将历史可选长计算列为本卷重跑。

## G1603b　形式化范围

[RootBounds.lean](RootBounds.lean) 末尾逐条输出四十九项声明的公理依赖，见 [lean.log](lean.log)。包括双三重组的终式矛盾、局部代数恒等式、整数界、递推的标量消元和用根数排除次数至多六的非零多项式。所用基础依赖只出现命题外延、经典选择和商类型的标准原理。

根组收敛、代数曲线与分歧的几何论证、整数递推的完备性和全部跨卷组合仍要审查手证。没有把程序输出作为 Lean 的已证定理。中文正文由本目录的 Markdown 经 [转换程序](make_chapters.py) 生成。
