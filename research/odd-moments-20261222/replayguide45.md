# 复算与形式化范围

## G1753a　逐项重放

在仓库根执行本目录的 [replay45.py](replay45.py)，它调用 [verify.py](verify.py) 及 Lean。程序核对各输出全文和[摘要](verify.log)，再核对[形式化记录](lean.log)。前卷按同一方式运行，另存[摘要](previous.log)。

- [cert](cert45.py) 核对两个有限 Laurent 恒等式。[independent](independent45.py) 直接用组合式核对低阶矩。[compare](compare45.py) 用有理数比较两种递推。[digits](digits45.py) 验证若干有限整除与三进制数字选择。
- [local](local45.py)、[lengths](lengths45.py) 核对局部模型、临界长度和相关恒等式。[squares](squares45.py)、[inner](inner45.py) 计算 G1738 的两张有限表。有限表的上界不用于证明 G1736。
- [germ](germ45.py) 检验九个例子的局部截断。[units](units45.py) 逐单项式检查约化，并另取 $\phi=y^d(1+2y)$，检验单位递推。截断以外的收敛性由正文论证。

## G1753b　形式化覆盖面

[OddMoments.lean](OddMoments.lean) 打印四十七条辅助声明的公理依赖，涉及系数恒等式、次数界、长度不等式、分裂树的数值估计、同余以及单项式约化。输出中用到的基础原理限于命题外延、经典选择及商类型。未在 Lean 内构造全部形式级数、证明收敛、形式化几何归约或证明一般猜想。

[正文生成](make_chapters.py) 只读本卷各节原文。排版后的阅读本与计算日志分开保存。
