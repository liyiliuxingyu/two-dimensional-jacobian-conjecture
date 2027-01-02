# 验证记录 · 2026-12-14

## 第一百一十四卷 · 2027 年 1 月 2 日

从仓库根运行 [verify.py](./resonance-20270102/verify.py) 和 [replay114.py](./resonance-20270102/replay114.py) 均退出零。Python 3.12.16、SymPy 1.14.0。[核验记录](./resonance-20270102/verify.log)按 LF 的 SHA-256 为 `d46425c8c4a4a1f0ea54c15ad8aef3d8b501f1fe4228d5d1f25093f86589404b`。[默认重放](./resonance-20270102/replay.log)按 LF 为 `46ea2e434f757341f92efa2e308df569288899ecd6c799ca28758cca61766a73`。前卷为 `six-layers-20270102`。本卷未重新运行 `--previous`，分段历史范围沿用下方记录。

| 源码 | 日志 | 核验内容 |
| --- | --- | --- |
| [EulerTrace.lean](./resonance-20270102/EulerTrace.lean) | [eulertracelean.log](./resonance-20270102/eulertracelean.log) | 11 条，欧拉散度、常数项与指数 |
| [orbit114.py](./resonance-20270102/orbit114.py) | [orbit.log](./resonance-20270102/orbit.log) | 1287 个五元子集、99 类与 30 条轨道 |
| [columns114.py](./resonance-20270102/columns114.py) | [columns.log](./resonance-20270102/columns.log) | 十一层方阵、二十四阶子式和三个纯系数，总积 6 |
| [WeightEleven.lean](./resonance-20270102/WeightEleven.lean) | [weightelevenlean.log](./resonance-20270102/weightelevenlean.log) | 12 条，目标调整、可逆矩阵与权十一单项式的推论 |
| [compress114.py](./resonance-20270102/compress114.py) | [compress.log](./resonance-20270102/compress.log) | 降幂递推和正向换元逐项比对 5280 个对象 |
| [bind114.py](./resonance-20270102/bind114.py) | [bind.log](./resonance-20270102/bind.log) | 780 个量与 670 个不同的三元组 |
| [OrbitUnits.lean](./resonance-20270102/OrbitUnits.lean) | [orbitunitslean.log](./resonance-20270102/orbitunitslean.log) | 11 条，卷积、具体证书的核内判定和域上非零 |
| [AxisJets.lean](./resonance-20270102/AxisJets.lean) | [axisjetslean.log](./resonance-20270102/axisjetslean.log) | 10 条，极部、原点行和递推范围 |

[辅助搜索](./resonance-20270102/search114.py)使用 python-flint 0.9.0，[记录](./resonance-20270102/search.log)另存。默认重放无需重复选择行。Lean 公理依赖限于标准清单。[G7777](./resonance-20270102/repetitions114.md) 说明数表到域中结论的接口，未形式化几何归约全链。

[中文 ctexbook](./resonance-20270102/book.tex) 经 XeLaTeX 编译，末次未见警告、缺字或溢出。[论文](./resonance-20270102/book.pdf)共 86 页，逐页查 160 个分节编号，抽看第 1、43、77、84 页。PDF SHA-256 为 `1425fe634d46312e781267a77cef258050ad454a40fd282e77c8aa62bbb2bf2c`。

## 第一百一十三卷 · 2027 年 1 月 2 日

从仓库根运行 [verify.py](./six-layers-20270102/verify.py) 和 [replay113.py](./six-layers-20270102/replay113.py) 均退出零。Python 3.12.16、SymPy 1.14.0。[核验记录](./six-layers-20270102/verify.log)按 LF 的 SHA-256 为 `599271cfb28d62a11767f877ffe840e8dd110304264e69507264ad6881527547`。[默认重放](./six-layers-20270102/replay.log)按 LF 为 `10a1b85383395615e5641c9d7523d96995f0c913eaf2261121e71c50196a9145`。前卷为 `edge-reduction-20270102`。未再次执行 `--previous`，历史分段范围沿用下方记录。

| 源码 | 日志 | 核验内容 |
| --- | --- | --- |
| [fiber113.py](./six-layers-20270102/fiber113.py) | [fiber.log](./six-layers-20270102/fiber.log) | 间隙的逐权矩阵、五条 Frobenius 轨道与首式微分式 |
| [layers113.py](./six-layers-20270102/layers113.py) | [layers.log](./six-layers-20270102/layers.log) | 固定层、权六矩阵、单位和代回 |
| [FiberTable.lean](./six-layers-20270102/FiberTable.lean) | [fibertablelean.log](./six-layers-20270102/fibertablelean.log) | 17 条，卷积与十个具体非零等式的内核检查 |
| [direct113.py](./six-layers-20270102/direct113.py) | [direct.log](./six-layers-20270102/direct.log) | 逆向坐标、插值及全部行列式的另一算法 |
| [interface113.py](./six-layers-20270102/interface113.py) | [interface.log](./six-layers-20270102/interface.log) | 693 个取值、修正后的 49 项及 11 个列表定义 |
| [ChartWeights.lean](./six-layers-20270102/ChartWeights.lean) | [chartweightslean.log](./six-layers-20270102/chartweightslean.log) | 17 条，移位、雅可比系数和列号支撑 |
| [LiftSystems.lean](./six-layers-20270102/LiftSystems.lean) | [liftsystemslean.log](./six-layers-20270102/liftsystemslean.log) | 12 条，局部环矩阵的提升、专门化、零核和矛盾 |
| [LayerKernel.lean](./six-layers-20270102/LayerKernel.lean) | [layerkernellean.log](./six-layers-20270102/layerkernellean.log) | 13 条，辅助多项式双向公式和整数指数 |
| [kernel113.py](./six-layers-20270102/kernel113.py) | [kernel.log](./six-layers-20270102/kernel.log) | 六层解析核、首项截断公式及余维一行关系 |

[一元证书表](./six-layers-20270102/points99.tsv)的规范换行 SHA-256 为 `524ed0e63796ecc4e5f5047f925c9e993864aebb8efc136d53a0c0d58014e000`。[生成程序](./six-layers-20270102/find99.py)用 python-flint 搜索，常规核验无需重做搜索。Lean 公理依赖限于标准清单。核内证明和 Python 核对的分工见 [G7711](./six-layers-20270102/listcheck113.md)，没有把数表的来源或整个几何论证声称为已形式化。

[中文 ctexbook](./six-layers-20270102/book.tex) 连续三次 XeLaTeX 目录摘要相同，末次未见警告、缺字或溢出。[论文](./six-layers-20270102/book.pdf)共 86 页，逐页核对 160 个分节编号，抽看第 1、51、78、85 页。PDF SHA-256 为 `389a42c6b6e9cd0322dcfb77e376438ac119ae009d3cdf5aaaabc7d6db35516c`。

## 第一百一十二卷 · 2027 年 1 月 2 日

在仓库根执行 [verify.py](./edge-reduction-20270102/verify.py) 和 [replay112.py](./edge-reduction-20270102/replay112.py) 均退出零。Python 3.12.16 与 SymPy 1.14.0。[逐文件记录](./edge-reduction-20270102/verify.log) 规范换行摘要为 `1ec659be4a7ee3a3fffe6ba23fc6416b5a01975d1f06afc7c1bf6d4c1ce634a4`。[本卷默认重放](./edge-reduction-20270102/replay.log) 再次匹配。前卷引用已核对为 `quadratic-edge-20270102`，没有使用 `--previous`。较早的实际分段范围沿用下方记录。

| 源码 | 记录 | 范围 |
| --- | --- | --- |
| [EdgeEuler.lean](./edge-reduction-20270102/EdgeEuler.lean) | [edgeeulerlean.log](./edge-reduction-20270102/edgeeulerlean.log) | 12 条，欧拉导数、无核判据和次数 |
| [reduction112.py](./edge-reduction-20270102/reduction112.py) | [reduction.log](./edge-reduction-20270102/reduction.log) | 原点共振的反例、指数与界的样本 |
| [products112.py](./edge-reduction-20270102/products112.py) | [products.log](./edge-reduction-20270102/products.log) | 八元多项式逐项核乘与两种幂次 |
| [DescentChain.lean](./edge-reduction-20270102/DescentChain.lean) | [descentchainlean.log](./edge-reduction-20270102/descentchainlean.log) | 11 条，理想归纳与域中约消 |
| [moments112.py](./edge-reduction-20270102/moments112.py) | [moments.log](./edge-reduction-20270102/moments.log) | 有理尾项、乘法迹及 40 组矩阵比较 |
| [MomentRows.lean](./edge-reduction-20270102/MomentRows.lean) | [momentrowslean.log](./edge-reduction-20270102/momentrowslean.log) | 17 条，消元、三次平移与留数 |
| [WeightedRoots.lean](./edge-reduction-20270102/WeightedRoots.lean) | [weightedrootslean.log](./edge-reduction-20270102/weightedrootslean.log) | 12 条，范德蒙德、子集和与比例条件 |
| [weights112.py](./edge-reduction-20270102/weights112.py) | [weights.log](./edge-reduction-20270102/weights.log) | 等权枚举与四元间隙的逐权精确秩 |

[表](./edge-reduction-20270102/multipliers37.tsv)含 234 个降次步骤、17553 个非零乘子和 184165 个非零单项式。单独运行 `python -B research/edge-reduction-20270102/products112.py` 只需标准库。[可选生成程序](./edge-reduction-20270102/generate37.py)采用 python-flint 0.9.0，本次实际生成并与试算核对同一张表，规范换行 SHA-256 为 `5523201bbbbcb05329734b554dd211257b2375fbda792367b53ccf1a3bf99ed9`。形式验证涵盖 52 条局部定理，依赖限于标准清单。数表的具体乘积在 Python 中验证。

[ctexbook](./edge-reduction-20270102/book.tex) 连续三次 XeLaTeX 目录摘要相同，末遍无警告、溢出或缺字。[论文](./edge-reduction-20270102/book.pdf) 共 86 页，逐页核对 160 个分节号，抽看第 1、38、67、83、85 页。PDF 的 SHA-256 为 `1ff9966e65dd1e9e5de483dfb9df19f7ea414eb3d025276f4f4839afda6a3730`。

## 第一百一十一卷 · 2027 年 1 月 2 日

Python 3.12.16、SymPy 1.14.0。在仓库根分别运行 [verify.py](./quadratic-edge-20270102/verify.py) 和 [replay111.py](./quadratic-edge-20270102/replay111.py)，均退出零。[逐文件日志](./quadratic-edge-20270102/verify.log)的规范换行 SHA-256 为 `981fcd7998f5e0d282a5192ec3289815f0934392fed24cb0174fa00b42f445ae`。[默认重放](./quadratic-edge-20270102/replay.log)与重新运行的一致。49 条 Lean 定理的依赖均在标准清单内。

| 源码 | 原始记录 | 检查范围 |
| --- | --- | --- |
| [edge111.py](./quadratic-edge-20270102/edge111.py) | [edge.log](./quadratic-edge-20270102/edge.log) | 四个缺项、537 行整数表和共轭首式 |
| [ContactGap.lean](./quadratic-edge-20270102/ContactGap.lean) | [contactgaplean.log](./quadratic-edge-20270102/contactgaplean.log) | 10 条局部命题，接触阶与非零约消 |
| [quadratic111.py](./quadratic-edge-20270102/quadratic111.py) | [quadratic.log](./quadratic-edge-20270102/quadratic.log) | 二次数域的十列、四列消元与平方关系 |
| [LayerConflict.lean](./quadratic-edge-20270102/LayerConflict.lean) | [layerconflictlean.log](./quadratic-edge-20270102/layerconflictlean.log) | 13 条局部命题，第二层冲突 |
| [minor111.py](./quadratic-edge-20270102/minor111.py) | [minor.log](./quadratic-edge-20270102/minor.log) | 独立生成第三张图的子式、整数行列式和余数 |
| [LiftedMinors.lean](./quadratic-edge-20270102/LiftedMinors.lean) | [liftedminorslean.log](./quadratic-edge-20270102/liftedminorslean.log) | 11 条局部命题，非零提升与模十九左逆 |
| [TwoCorrections.lean](./quadratic-edge-20270102/TwoCorrections.lean) | [twocorrectionslean.log](./quadratic-edge-20270102/twocorrectionslean.log) | 15 条局部命题，恢复等式与平移 |
| [jets111.py](./quadratic-edge-20270102/jets111.py) | [jets.log](./quadratic-edge-20270102/jets.log) | 六行公式与直接求导、两种确定余数 |

[整数表](./quadratic-edge-20270102/edgecert.tsv)含四组乘子及目标。[ctexbook](./quadratic-edge-20270102/book.tex) 经三次 XeLaTeX 编译，目录摘要相同，末遍无警告、缺字或溢出。[论文](./quadratic-edge-20270102/book.pdf) 共 86 页，逐页核对全部 160 个分节标号，抽看第 1、52、81、85 页。PDF 的 SHA-256 为 `84d01a529759590b8571c44b53bbb7b52f5ebe1e341a31dcfa8cc19e80b6cede`。

已修复第 109、110 卷的可选递归路径及第 111 卷最初生成的路径。`python -B research/quadratic-edge-20270102/bridge111.py` 解析 104 至 111 卷的前卷路径、卷号和调用选项，核对各自的 `previous.expected`，再逐卷运行默认重放，实际退出零，见[八卷记录](./quadratic-edge-20270102/bridge111.log)。仅查路径与摘要可用 `--check-only`。结合此前归档的 10 至 98 卷和第 104 卷保存的 99 至 103 卷分段记录。没有完成一次从第 10 至 111 卷的原生递归。

## 第一百一十卷 · 2027 年 1 月 2 日

在仓库根分别运行 [verify.py](./mixed-primitives-20270102/verify.py) 和 [replay110.py](./mixed-primitives-20270102/replay110.py)，均退出零，输出见 [逐文件摘要](./mixed-primitives-20270102/verify.log) 和 [默认重放](./mixed-primitives-20270102/replay.log)。Python 3.12.16 与 SymPy 1.14.0。重放未用 `--previous`，前卷的记录与实际分段范围保留在下方。

| 源码 | 原始输出 | 范围 |
| --- | --- | --- |
| [MixedPrimitives.lean](./mixed-primitives-20270102/MixedPrimitives.lean) | [mixedprimitiveslean.log](./mixed-primitives-20270102/mixedprimitiveslean.log) | 11 条局部定理，含多项式截面 |
| [mixed110.py](./mixed-primitives-20270102/mixed110.py) | [mixed.log](./mixed-primitives-20270102/mixed.log) | 符号导数与有限阶数样本 |
| [quartic110.py](./mixed-primitives-20270102/quartic110.py) | [quartic.log](./mixed-primitives-20270102/quartic.log) | 逐项整数证书、重建矩阵与有理 Gröbner 基 |
| [ResidueOrders.lean](./mixed-primitives-20270102/ResidueOrders.lean) | [residueorderslean.log](./mixed-primitives-20270102/residueorderslean.log) | 12 条局部定理，含任意有限指标的留数不等式 |
| [ReciprocalChart.lean](./mixed-primitives-20270102/ReciprocalChart.lean) | [reciprocalchartlean.log](./mixed-primitives-20270102/reciprocalchartlean.log) | 16 条局部定理，含反演阶与次数上界 |
| [reverse110.py](./mixed-primitives-20270102/reverse110.py) | [reverse.log](./mixed-primitives-20270102/reverse.log) | 112 组精确反演与 141708 列权上界 |
| [ThirdChart.lean](./mixed-primitives-20270102/ThirdChart.lean) | [thirdchartlean.log](./mixed-primitives-20270102/thirdchartlean.log) | 15 条局部定理，含逆式、行列式与反序公式 |
| [third110.py](./mixed-primitives-20270102/third110.py) | [third.log](./mixed-primitives-20270102/third.log) | 极部消去与 213417 列的次数复查 |

[权三十二表](./mixed-primitives-20270102/certificate32.tsv) 与 [权三十四表](./mixed-primitives-20270102/certificate34.tsv) 分别有 337、390 行非零乘子，运行 `python -B research/mixed-primitives-20270102/quartic110.py --multiply` 可直接核乘。54 条 Lean 定理的依赖均在标准清单内。[ctexbook](./mixed-primitives-20270102/book.tex) 经三遍 XeLaTeX 目录一致，最终日志无警告、缺字或溢出。[论文](./mixed-primitives-20270102/book.pdf) 共 86 页，160 个分节标号逐页匹配，抽看第 1、27、45、71、85 页。PDF 的 SHA-256 为 `67bdc64b2bb476e645a26743037eb2665d172ff47463aa684ff1b3187c53554e`。手写归约没有全部形式化。

## 第一百零九卷 · 2027 年 1 月 2 日

在仓库根运行 [verify.py](./root-jets-20270102/verify.py) 及 [replay109.py](./root-jets-20270102/replay109.py) 默认重放，均退出零。Python 3.12.16，SymPy 1.14.0，四份实际输出和四份 Lean 定理记录逐项匹配。本次未递归重放第十卷以来的全部历史。

| 源码 | 原始输出 | 核验范围 |
| --- | --- | --- |
| [RotationJets.lean](./root-jets-20270102/RotationJets.lean) | [rotationjetslean.log](./root-jets-20270102/rotationjetslean.log) | 19 条定理，旋转及整数界 |
| [rotation109.py](./root-jets-20270102/rotation109.py) | [rotation.log](./root-jets-20270102/rotation.log) | 有限阶数、二项式矩阵及根因子 |
| [CubicObstruction.lean](./root-jets-20270102/CubicObstruction.lean) | [cubicobstructionlean.log](./root-jets-20270102/cubicobstructionlean.log) | 7 条定理，含整系数恒等式与特征零不相容 |
| [cubic109.py](./root-jets-20270102/cubic109.py) | [cubic.log](./root-jets-20270102/cubic.log) | 三次商环、导数、结式和乘子重建 |
| [AdjacentSections.lean](./root-jets-20270102/AdjacentSections.lean) | [adjacentsectionslean.log](./root-jets-20270102/adjacentsectionslean.log) | 16 条定理，含插值和常数 Wronskian 矛盾 |
| [adjacent109.py](./root-jets-20270102/adjacent109.py) | [adjacent.log](./root-jets-20270102/adjacent.log) | 形式恒等式、边界样本 |
| [SexticBoundary.lean](./root-jets-20270102/SexticBoundary.lean) | [sexticboundarylean.log](./root-jets-20270102/sexticboundarylean.log) | 13 条定理，含六根的标量分支 |
| [sextic109.py](./root-jets-20270102/sextic109.py) | [sextic.log](./root-jets-20270102/sextic.log) | 权四十九的整数证书及有理基检验 |

[完整乘子表](./root-jets-20270102/certificate49.tsv) 有 662 行非零乘子。[G7393](./root-jets-20270102/testfortynine109.md) 的乘法核对了 682 个系数，再以整数消元和有理回代重建同一张表。可运行 `python -B research/root-jets-20270102/sextic109.py --multiply` 单独复算乘积与剩余小分支。[G7395](./root-jets-20270102/exactbasis109.md) 的有理基另行检查同一必要条件。

[中文论文源码](./root-jets-20270102/book.tex) 经三遍 XeLaTeX 核对目录，[PDF](./root-jets-20270102/book.pdf) 共 86 页，全部 160 个分节标号逐页检查，抽看第 1、26、40、73、86 页。SHA-256 如下。

- PDF `b2a312310b87c1d10ed9883b732063e3605c225d1b3d5449983ae2dc09b55b4c`
- [核验日志](./root-jets-20270102/verify.log) `1ef37aaad44776123ee29f00cefbf31bee96adf412daf9614ae2f8a284bafa35`
- [重放日志](./root-jets-20270102/replay.log) `71d5f829b67e3bfda59ef2f5670232271d74a8cc5a853ee49fb81486bf17cab2`
- 整数表按 LF 规范化 `5525a9490619c33947d2f5a0f83e804170f734cb1b44582e77217847ac046eff`

未对完整的末组几何、固定目标首根的原函数存在性和所有代数消元作端到端形式化。

## 第一百零八卷 · 2027 年 1 月 2 日

在本卷目录以原环境运行 [verify.py](./local-quotients-20270102/verify.py) 和 [replay108.py](./local-quotients-20270102/replay108.py) 的默认模式，退出码均为零。逐份比对实际输出，见 [核验记录](./local-quotients-20270102/verify.log)、[重放记录](./local-quotients-20270102/replay.log)。这次没有从第十卷开始递归重跑。

| 源码 | 原始输出 | 范围 |
| --- | --- | --- |
| [FirstSplits.lean](./local-quotients-20270102/FirstSplits.lean) | [firstsplitslean.log](./local-quotients-20270102/firstsplitslean.log) | 17 条局部定理 |
| [edges108.py](./local-quotients-20270102/edges108.py) | [edges.log](./local-quotients-20270102/edges.log) | 首边整除和小质量参数抽查 |
| [PoleResidues.lean](./local-quotients-20270102/PoleResidues.lean) | [poleresidueslean.log](./local-quotients-20270102/poleresidueslean.log) | 18 条局部定理 |
| [vertex108.py](./local-quotients-20270102/vertex108.py) | [vertex.log](./local-quotients-20270102/vertex.log) | 极顶点整数样本和留数恒等式 |
| [SignedSplits.lean](./local-quotients-20270102/SignedSplits.lean) | [signedsplitslean.log](./local-quotients-20270102/signedsplitslean.log) | 18 条局部定理 |
| [signed108.py](./local-quotients-20270102/signed108.py) | [signed.log](./local-quotients-20270102/signed.log) | 有符号的分裂与末段参数抽查 |
| [MomentBounds.lean](./local-quotients-20270102/MomentBounds.lean) | [momentboundslean.log](./local-quotients-20270102/momentboundslean.log) | 19 条局部定理 |
| [moments108.py](./local-quotients-20270102/moments108.py) | [moments.log](./local-quotients-20270102/moments.log) | 有理数及模 1009 的秩、四次式余式互素 |

共 72 条 Lean 局部定理。逐条列出公理依赖。[G7321](./local-quotients-20270102/gapcertificate108.md) 的满秩和 [G7323](./local-quotients-20270102/quarticdet108.md) 的互素计算用于排除特定代数方程的全体复数解，论证另需 [G7320](./local-quotients-20270102/fullrows108.md)。有限枚举不能替代其余的手写证明。

[ctexbook](./local-quotients-20270102/book.tex) 经三遍 XeLaTeX，目录一致。[PDF](./local-quotients-20270102/book.pdf) 共 86 页，160 个分节标号已核对，另抽看第 1、48、77、85 页。SHA-256 如下。

- PDF `d3da45e04a7092fe74e6c46ee42800db431195d1e622b76a84f3ffba54813183`
- 核验 `081823d2243edb76239472b55d0a62be8fd336493b626f77a8c048678e4922f9`
- 重放 `bb65c3d983d40124fe2b572f26377d9a2e4dd3f691f80389e80fb1461c001f8a`

## 第一百零七卷 · 2027 年 1 月 2 日

在 [核验程序](./balanced-disks-20270101/verify.py) 所在目录运行 `python verify.py` 与 `python replay107.py` 均以 0 退出，Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 与 Mathlib。[默认重放](./balanced-disks-20270101/replay107.py) 仅核对本卷，历史整链第 10 至 98 卷、分段第 99 至 103 卷以及第 104 至 106 卷默认重放沿用此前记录。Lean 共 66 条局部定理，允许的公理输出仅为 `propext`、`Classical.choice`、`Quot.sound`。

| 源码 | 原始记录 | 复算内容 |
| --- | --- | --- |
| [BalancedOrders.lean](./balanced-disks-20270101/BalancedOrders.lean) | [balancedorderslean.log](./balanced-disks-20270101/balancedorderslean.log) | 14 条局部定理，含整性与奇偶 |
| [balanced107.py](./balanced-disks-20270101/balanced107.py) | [balanced.log](./balanced-disks-20270101/balanced.log) | 14784 个局部配置，44352 次行列式检查，150 个有理矩阵维数 |
| [ResidualPowers.lean](./balanced-disks-20270101/ResidualPowers.lean) | [residualpowerslean.log](./balanced-disks-20270101/residualpowerslean.log) | 18 条局部定理，含系数区间和重数 |
| [residual107.py](./balanced-disks-20270101/residual107.py) | [residual.log](./balanced-disks-20270101/residual.log) | 151784 个位置，24301 个形式幂系数，9320 种重数拆分 |
| [CycleWeights.lean](./balanced-disks-20270101/CycleWeights.lean) | [cycleweightslean.log](./balanced-disks-20270101/cycleweightslean.log) | 17 条局部定理，含方向计数 |
| [cycles107.py](./balanced-disks-20270101/cycles107.py) | [cycles.log](./balanced-disks-20270101/cycles.log) | 425 棵带标记加权树，72079 个交矩阵模向量 |
| [ClusterMass.lean](./balanced-disks-20270101/ClusterMass.lean) | [clustermasslean.log](./balanced-disks-20270101/clustermasslean.log) | 17 条局部定理，含质量与末端奇因子 |
| [clusters107.py](./balanced-disks-20270101/clusters107.py) | [clusters.log](./balanced-disks-20270101/clusters.log) | 30799 个首项容量样本，9142 个形式正中心，302 种有效分拆 |

- [核验记录](./balanced-disks-20270101/verify.log) SHA-256　`e1b85492d0990e7d24999040459ff5efc05d91efeef00d3ca336865730698904`
- [重放记录](./balanced-disks-20270101/replay.log) SHA-256　`9b4b1def3eccbd7792cb7c08e58fca9fe5efcc18f437971c4131f607df65945e`
- [中文论文](./balanced-disks-20270101/book.pdf) SHA-256　`2acd268760c60de92da4f1a1bae3fbe5b2b4a530207dc3a80bd26fdcb12e1dd4`。三遍 XeLaTeX 目录一致，无缺字或越界提示。86 页及 160 个分节标题逐页核对，抽查第 1、14、32、54、72、85 页。[主文件](./balanced-disks-20270101/book.tex) 和 [分章脚本](./balanced-disks-20270101/make_chapters.py) 一起保存。

[G7197](./balanced-disks-20270101/nopure107.md) 的提升、[G7211](./balanced-disks-20270101/verticaldegree107.md) 的赋值曲线、[G7216](./balanced-disks-20270101/vertexgenus107.md) 的循环覆盖及 [G7246](./balanced-disks-20270101/gluingclass107.md) 的线丛障碍尚未整体形式化。计算样本不具备 Keller 可实现性保证。

## 第一百零六卷 · 2027 年 1 月 1 日

Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 与 Mathlib。进入 [核验脚本](./graded-sections-20270101/verify.py) 的目录运行 `python verify.py` 和 `python replay106.py`，均以 0 退出。[默认重放](./graded-sections-20270101/replay106.py) 的范围为本卷，未重新声称第 10 至 105 卷整链通过。Lean 共 61 条局部定理，公理依赖只接受 `propext`、`Classical.choice`、`Quot.sound`。

| 源码 | 原始记录 | 复算内容 |
| --- | --- | --- |
| [ShortCenters.lean](./graded-sections-20270101/ShortCenters.lean) | [shortcenterslean.log](./graded-sections-20270101/shortcenterslean.log) | 15 条长度、阶数与插值定理 |
| [short106.py](./graded-sections-20270101/short106.py) | [short.log](./graded-sections-20270101/short.log) | 15873 组极阶，59 个导数比与 84 个整除恒等式 |
| [LineOrders.lean](./graded-sections-20270101/LineOrders.lean) | [lineorderslean.log](./graded-sections-20270101/lineorderslean.log) | 15 条逐线比较定理 |
| [orders106.py](./graded-sections-20270101/orders106.py) | [orders.log](./graded-sections-20270101/orders.log) | 12032 组水平参数，21 个外积和 54 个直线交数 |
| [PrimitiveChoice.lean](./graded-sections-20270101/PrimitiveChoice.lean) | [primitivechoicelean.log](./graded-sections-20270101/primitivechoicelean.log) | 15 条原函数、相位与权重定理 |
| [primitive106.py](./graded-sections-20270101/primitive106.py) | [primitive.log](./graded-sections-20270101/primitive.log) | 39 组有理原函数方程，18600 组层差和 322 个初层 |
| [MarkedFibers.lean](./graded-sections-20270101/MarkedFibers.lean) | [markedfiberslean.log](./graded-sections-20270101/markedfiberslean.log) | 16 条局部定理，含重数生成和三方向整除 |
| [trees106.py](./graded-sections-20270101/trees106.py) | [trees.log](./graded-sections-20270101/trees.log) | 8237 组参数，139051 个位置，24711 个标记，10395 种六步点吹起 |

- [核验记录](./graded-sections-20270101/verify.log) SHA-256　`2148cdb5ec96e502d7f234d66ade5df0d2b8ee9ea59e8769cbeb211eca31e821`
- [重放记录](./graded-sections-20270101/replay.log) SHA-256　`7f1d18403ec82eea9408a00661dbd725aa71f456e1aea7c12835a78d9cc80f2e`
- [中文论文](./graded-sections-20270101/book.pdf) SHA-256　`9fc9c5dccbb0b8d9e5a77099540c18cfd1a6ceca6b7d58f220189d881fcd345f`。修正六份公式的中文字体，三遍 XeLaTeX 目录一致，86 页，160 个分节标题对照通过，抽看第 1、28、43、59、82 页，见 [编译记录](./graded-sections-20270101/book.log)。

[标记形式化](./graded-sections-20270101/MarkedFibers.lean) 证明给定方向内重数按复制和相加生成时的整除性质。曲面消解、各圆盘赋值的实现与位置、几何一般纤维的亏格仍依赖手证。

## 第一百零五卷 · 2027 年 1 月 1 日

在本项目环境使用 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 与 Mathlib。进入 [本卷核验脚本](./paired-branches-20270101/verify.py) 所在目录运行 `python verify.py` 和 `python replay105.py`，均以 0 退出。[重放源码](./paired-branches-20270101/replay105.py) 默认只核对本卷，未把前卷的整链运行计入本轮。Lean 逐条打印公理依赖，核验仅接受标准的 `propext`、`Classical.choice`、`Quot.sound`。

| 源码 | 原始输出 | 检查范围 |
| --- | --- | --- |
| [PairedRays.lean](./paired-branches-20270101/PairedRays.lean) | [pairedrayslean.log](./paired-branches-20270101/pairedrayslean.log) | 17 条局部定理 |
| [pairs105.py](./paired-branches-20270101/pairs105.py) | [pairs.log](./paired-branches-20270101/pairs.log) | 69 种组型，920 个差商与 105 个均值样本 |
| [DiskIndex.lean](./paired-branches-20270101/DiskIndex.lean) | [diskindexlean.log](./paired-branches-20270101/diskindexlean.log) | 13 条局部定理 |
| [index105.py](./paired-branches-20270101/index105.py) | [index.log](./paired-branches-20270101/index.log) | 39 组行列式，1779 组零组、672 组正组及 222 组短轨道 |
| [StrictRows.lean](./paired-branches-20270101/StrictRows.lean) | [strictrowslean.log](./paired-branches-20270101/strictrowslean.log) | 15 条局部定理 |
| [strict105.py](./paired-branches-20270101/strict105.py) | [strict.log](./paired-branches-20270101/strict.log) | 29133 组选择，4090 组取整及指标检查 |
| [ContactChoice.lean](./paired-branches-20270101/ContactChoice.lean) | [contactchoicelean.log](./paired-branches-20270101/contactchoicelean.log) | 5 条选择定理 |
| [choice105.py](./paired-branches-20270101/choice105.py) | [choice.log](./paired-branches-20270101/choice.log) | 1296 组重复标签，627 组凸壳比较，1137 组弦检验 |

- [核验实录](./paired-branches-20270101/verify.log) SHA-256　`8d83b235a34b32d68a4bd4880f64c5dbb77c32d65eaa2cd4eb34cf17490bac24`
- [重放实录](./paired-branches-20270101/replay.log) SHA-256　`7299c19541cdbbe99333b75127a457646c3f575e0d996a8884e082cb829e0ba1`
- [中文论文](./paired-branches-20270101/book.pdf) SHA-256　`36ec0dd45f30d3c761dcf7b8d79559927d12e882a84033c149d96b57a0ef32f0`。三遍 XeLaTeX 编译，目录稳定，86 页，160 个分节标题逐一对照，另抽看第 1、36、62、85 页。见 [编译实录](./paired-branches-20270101/book.log)。

脚本检验给定范围内的等式和取整，50 条定理只覆盖所列局部步骤。全局几何论证仍须人工复核。

## 第一百零四卷 · 四份独立脚本和历史分段

在仓库根以 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 与配套 Mathlib 运行 `python -B research/conjugate-differences-20270101/verify.py` 和 `python -B research/conjugate-differences-20270101/replay104.py`，均退出零。[核验器](./conjugate-differences-20270101/verify.py) 比较实际输出和记录，检查 55 条局部定理名、公理打印及占位声明，仅准标准环境公理。[核验记录](./conjugate-differences-20270101/verify.log) 的 LF 文本 SHA256 为 `8b0afcc3964113a5014cf21eea7d984681d5306f3f8bcfba3bae7077e8cb690e`。[重放](./conjugate-differences-20270101/replay104.py) 的[实录](./conjugate-differences-20270101/replay.log)为 `aa0e08378cd0f28e9c6236cd154cedafdaefa94970827a6d203cbb673c54c546`。

| 源码 | 输出 | 核对内容 |
|---|---|---|
| [FinitePhase.lean](./conjugate-differences-20270101/FinitePhase.lean) | [finitephaselean.log](./conjugate-differences-20270101/finitephaselean.log) | 12 条局部定理 |
| [phase104.py](./conjugate-differences-20270101/phase104.py) | [phase.log](./conjugate-differences-20270101/phase.log) | 64 个多项式与 140 次整除比较 |
| [RootHeights.lean](./conjugate-differences-20270101/RootHeights.lean) | [rootheightslean.log](./conjugate-differences-20270101/rootheightslean.log) | 15 条局部定理 |
| [heights104.py](./conjugate-differences-20270101/heights104.py) | [heights.log](./conjugate-differences-20270101/heights.log) | 5376 个抽象分裂表 |
| [SquaredProfile.lean](./conjugate-differences-20270101/SquaredProfile.lean) | [squaredprofilelean.log](./conjugate-differences-20270101/squaredprofilelean.log) | 13 条局部定理 |
| [squares104.py](./conjugate-differences-20270101/squares104.py) | [squares.log](./conjugate-differences-20270101/squares.log) | 938 组有理距离及三次多项式恒等式 |
| [ShortRows.lean](./conjugate-differences-20270101/ShortRows.lean) | [shortrowslean.log](./conjugate-differences-20270101/shortrowslean.log) | 15 条局部定理 |
| [short104.py](./conjugate-differences-20270101/short104.py) | [short.log](./conjugate-differences-20270101/short.log) | 2193 组外边、666 组双重行、1577 组大中心 |

**历史**　第 10 至 98 卷默认整链已有[真实输出](./double-origin-20261231/previous.log)。本轮核对第 10 至 102 卷及第 10 至 103 卷两次整链尝试时，原进程均已结束，未取得正常退出记录或非空输出，因此不记通过。改用 [分段程序](./conjugate-differences-20270101/suffix104.py) 逐卷调用，实际标准输出和原卷重放记录相同。各段均退出零，分段结果不能改写成整链成功。

| 卷 | 实际输出的 LF 文本 SHA256 |
|---|---|
| [99](./conjugate-differences-20270101/suffix99.log) | `7f8130ca2d9a453d88411add6ee3179a74c5d76c51a2e203232ad39e65b67de5` |
| [100](./conjugate-differences-20270101/suffix100.log) | `a5506959512ca476c1f20bc904f54c956045e4254d6783dafb436dfc220fc662` |
| [101](./conjugate-differences-20270101/suffix101.log) | `9f6b2829af65a817e4fe574a2885071101437fb5587991919a5247fc2e21062b` |
| [102](./conjugate-differences-20270101/suffix102.log) | `5eaa0cb23fa6347c39ee5b6922bac29ba72a7e68afc8c5fe8cb56313b4605d4b` |
| [103](./conjugate-differences-20270101/suffix103.log) | `2aea18b5ef58dbffb9fc45155aea53918630c404726f103acddeb0422abb8670` |

[生成八十章](./conjugate-differences-20270101/make_chapters.py) 后 XeLaTeX 三遍目录散列相同。[PDF](./conjugate-differences-20270101/book.pdf) 共 86 页，两节标题均逐章定位，抽查封面、物理页 48、85。PDF SHA256 为 `e982862390ab3044649c57be77ffe7c18a01ad8625792754236420bcf7e01995`。本卷有限测试没有证明几何引理。

## 第一百零三卷 · 重放与验证范围

在仓库根执行 `python -B research/simple-directions-20270101/verify.py` 及 `python -B research/simple-directions-20270101/replay103.py`，两者退出零。使用 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 和配套 Mathlib。[复算](./simple-directions-20270101/verify.py) 核对八项，[本卷重放](./simple-directions-20270101/replay103.py) 比较实际日志。五十六条 Lean 局部定理仅用标准环境公理，未形式化全部几何推导。

| 源码 | 实际输出 | 内容 |
|---|---|---|
| [SimpleRays.lean](./simple-directions-20270101/SimpleRays.lean) | [simplerayslean.log](./simple-directions-20270101/simplerayslean.log) | 根重数和幂和递推，13 条 |
| [simple103.py](./simple-directions-20270101/simple103.py) | [simple.log](./simple-directions-20270101/simple.log) | 14843 组重数、120 组矩、73840 个候选 |
| [ThirdRow.lean](./simple-directions-20270101/ThirdRow.lean) | [thirdrowlean.log](./simple-directions-20270101/thirdrowlean.log) | 较大中心及二次余式，22 条 |
| [third103.py](./simple-directions-20270101/third103.py) | [third.log](./simple-directions-20270101/third.log) | 并列权、11224 个单项式及并列处 116 个样本 |
| [FiberBounds.lean](./simple-directions-20270101/FiberBounds.lean) | [fiberboundslean.log](./simple-directions-20270101/fiberboundslean.log) | 根组和亏格消元，11 条 |
| [fibers103.py](./simple-directions-20270101/fibers103.py) | [fibers.log](./simple-directions-20270101/fibers.log) | 472 组极阶、3776 次分组比较和 51 次截断核对 |
| [CrossTerms.lean](./simple-directions-20270101/CrossTerms.lean) | [crosstermslean.log](./simple-directions-20270101/crosstermslean.log) | 临界分裂和正超额，10 条 |
| [traces103.py](./simple-directions-20270101/traces103.py) | [traces.log](./simple-directions-20270101/traces.log) | 24 个常 Jacobian 例、11 个对照和 264924 次比较 |

按 LF 计算文本摘要。[复算日志](./simple-directions-20270101/verify.log) `7c20ddd4212506ad408d387b53b4407042bf3361a841702583d790a5b0aa27df`，[本卷日志](./simple-directions-20270101/replay.log) `2aea18b5ef58dbffb9fc45155aea53918630c404726f103acddeb0422abb8670`。[中文论文](./simple-directions-20270101/book.pdf) 86 页，SHA-256 `5ef861b394614df2b5ec64bb1ed713cdeb486eb4e6985e7b7d024d15a975de88`。XeLaTeX 三轮后未见缺字或溢出。第 6 至 85 页逐页含对应章的 a、b 标记，另抽看八页。

第十至九十八卷的实际递归已有记录。本次在 `0fda550b` 上启动第十至一百零二卷原生递归，UTC 2027 年 1 月 1 日 00 时 51 分 22 秒。[期望文本](./simple-directions-20270101/previous.expected) 只记录应有摘要，本条未把该次递归计为已通过。

## 第一百零二卷 · 重放与验证范围

在仓库根执行 `python -B research/rotating-centers-20270101/verify.py` 与 `python -B research/rotating-centers-20270101/replay102.py`，均退出零。Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 与配套 Mathlib。[核对脚本](./rotating-centers-20270101/verify.py)逐项比对四份精确脚本及四份 Lean 文件的输出，共 45 条局部定理，见 [G6788](./rotating-centers-20270101/faceverify102.md)、[G6804](./rotating-centers-20270101/contactformal102.md)、[G6845](./rotating-centers-20270101/dimensions102.md)、[G6846](./rotating-centers-20270101/exactinterval102.md)。

| 源码 | 记录 | 覆盖内容 |
| --- | --- | --- |
| [WeightSwitch.lean](./rotating-centers-20270101/WeightSwitch.lean) | [weightswitchlean.log](./rotating-centers-20270101/weightswitchlean.log) | 权重换比及同余，7 条 |
| [weightcheck102.py](./rotating-centers-20270101/weightcheck102.py) | [weightcheck.log](./rotating-centers-20270101/weightcheck.log) | 110 组首面与 270 组多图样本 |
| [BranchContact.lean](./rotating-centers-20270101/BranchContact.lean) | [branchcontactlean.log](./rotating-centers-20270101/branchcontactlean.log) | 接触与参数整数关系，7 条 |
| [tangent102.py](./rotating-centers-20270101/tangent102.py) | [tangent.log](./rotating-centers-20270101/tangent.log) | 72 组模型与 38245 对旋转 |
| [OrbitBounds.lean](./rotating-centers-20270101/OrbitBounds.lean) | [orbitboundslean.log](./rotating-centers-20270101/orbitboundslean.log) | 消元、编码和权预算，15 条 |
| [orbitdisks102.py](./rotating-centers-20270101/orbitdisks102.py) | [orbitdisks.log](./rotating-centers-20270101/orbitdisks.log) | 根组插值和 137 组辅助模型 |
| [RotationInterval.lean](./rotating-centers-20270101/RotationInterval.lean) | [rotationintervallean.log](./rotating-centers-20270101/rotationintervallean.log) | 共振、换底及边界计算，16 条 |
| [interval102.py](./rotating-centers-20270101/interval102.py) | [interval.log](./rotating-centers-20270101/interval.log) | 8660 组互素余数和四行首面 |

- [核对日志](./rotating-centers-20270101/verify.log) SHA-256 为 `1234e8083d53348993bae9f9bd9dfd364e991d625a09f7a391f33c16d74e0b26`。[本卷重放](./rotating-centers-20270101/replay.log) SHA-256 为 `5eaa0cb23fa6347c39ee5b6922bac29ba72a7e68afc8c5fe8cb56313b4605d4b`。
- [中文论文](./rotating-centers-20270101/book.pdf) SHA-256 为 `c59e77aa83f50e46004c5b2473144c3e1a97c2b14316b78c6c78c55955f49fc8`。XeLaTeX 三遍构建 86 页，无编译警告和缺字。文本逐一找到 160 个小节标号，另渲染检查封面、目录、正文、四行表和末页。
- 这里本卷的默认重放与历史全链分开。[上卷预存文本](./rotating-centers-20270101/previous.expected) 不代表已经在本卷运行 `--previous`。第十至九十八卷的实际完整递归见下条。

## 2027 年 1 月 1 日 · 第十至九十八卷的原生递归已独立跑通

从 `b63a875a7f1729f5987245cd24a8c6f039af93a5` 启动 `python -B research/conjugate-intersections-20261231/replay98.py --previous`，UTC 2026 年 12 月 31 日 21 时 57 分 43 秒开始，2027 年 1 月 1 日 00 时 37 分 43 秒结束，外层与子进程退出码均为零。[实际输出](./double-origin-20261231/previous.log)按 LF 归一后与第九十九卷的[预存文本](./double-origin-20261231/previous.expected)逐字相同，SHA-256 为 `724075d3fd92f0f703ab008cc95cadec4b584740a0bbf18cb3110d39a608910c`。预存文本在运行途中由 `376f020` 入库。第九十八卷目录从启动至核对没有跟踪文件差异。

本次补上原生整链执行证据。早先第九十七卷递归中断与后续分段验证记录保留。脚本输出复现只覆盖各卷脚本实际检查的内容，正文仍需单独审查。

## 第一百零一卷的重放与核验范围

在仓库根执行 `python -B research/quadratic-bases-20261231/verify.py` 与 `python -B research/quadratic-bases-20261231/replay101.py` 均退出零。使用 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及配套 Mathlib。[验证脚本](./quadratic-bases-20261231/verify.py)逐份核对输出，六份 Lean 文件共 36 条局部定理。形式化范围见 [G6706](./quadratic-bases-20261231/localformal101.md)、[G6726](./quadratic-bases-20261231/quadraticformal101.md)、[G6746](./quadratic-bases-20261231/formalvertex101.md)、[G6764](./quadratic-bases-20261231/sumformal101.md)。

| 源码 | 记录 | 覆盖内容 |
| --- | --- | --- |
| [TraceArea.lean](./quadratic-bases-20261231/TraceArea.lean) | [tracearealean.log](./quadratic-bases-20261231/tracearealean.log) | 隐导数、迹和短边，8 条 |
| [MixedPoles.lean](./quadratic-bases-20261231/MixedPoles.lean) | [mixedpoleslean.log](./quadratic-bases-20261231/mixedpoleslean.log) | 一次项与单一非零根，5 条 |
| [paired101.py](./quadratic-bases-20261231/paired101.py) | [paired.log](./quadratic-bases-20261231/paired.log) | 44 组矩、插值与 300 个分子 |
| [QuadraticGap.lean](./quadratic-bases-20261231/QuadraticGap.lean) | [quadraticgaplean.log](./quadratic-bases-20261231/quadraticgaplean.log) | 固定点、整除及次数间隔，8 条 |
| [oddbranch101.py](./quadratic-bases-20261231/oddbranch101.py) | [oddbranch.log](./quadratic-bases-20261231/oddbranch.log) | 150 组外积与 23370 组轨道 |
| [CriticalRecurrence.lean](./quadratic-bases-20261231/CriticalRecurrence.lean) | [criticalrecurrencelean.log](./quadratic-bases-20261231/criticalrecurrencelean.log) | 初值、递推和最高指标，4 条 |
| [VertexDescent.lean](./quadratic-bases-20261231/VertexDescent.lean) | [vertexdescentlean.log](./quadratic-bases-20261231/vertexdescentlean.log) | 整闭下降和显式逆，5 条 |
| [unicritical101.py](./quadratic-bases-20261231/unicritical101.py) | [unicritical.log](./quadratic-bases-20261231/unicritical.log) | 144 组插值、56 组递推、25 个逆 |
| [rotations101.py](./quadratic-bases-20261231/rotations101.py) | [rotations.log](./quadratic-bases-20261231/rotations.log) | 108 组置换的群阶、分块及中心化子 |
| [RotationSums.lean](./quadratic-bases-20261231/RotationSums.lean) | [rotationsumslean.log](./quadratic-bases-20261231/rotationsumslean.log) | 总平移子群、重数和图数，6 条 |

以 UTF-8 和 LF 计，[验证日志](./quadratic-bases-20261231/verify.log) SHA-256 为 `8d7e54a26eaa04dc92a38a613fe5114c33bc704e34283ec1b4c9c6a46b11042b`，[重放日志](./quadratic-bases-20261231/replay.log)为 `9f6b2829af65a817e4fe574a2885071101437fb5587991919a5247fc2e21062b`。[分章脚本](./quadratic-bases-20261231/make_chapters.py)及 [ctexbook 源](./quadratic-bases-20261231/book.tex)经三遍 XeLaTeX 生成 [86 页论文](./quadratic-bases-20261231/book.pdf)，SHA-256 为 `3dab06ee9ecbdfc68a643403f909252cb440bdc5d0d8725854e5cb200436969b`。末遍无溢出或缺字，160 个小节编号齐全，抽查第 1、3、11、28、36、58、59、61、75、86 页。第 59 页还引用 G6736a，已核实实际标题为 G6741。

[本卷重放](./quadratic-bases-20261231/replay101.py)默认只复算本卷。[前卷期望记录](./quadratic-bases-20261231/previous.expected)来自第 100 卷已有文件。卷 10 至 98 的独立原递归在这条记录写入时尚未取得退出码，整段结果另记。

## 第一百卷的重放与核验范围

仓库根执行 `python -B research/vertical-centers-20261231/verify.py` 与 `python -B research/vertical-centers-20261231/replay100.py` 都退出零。环境为 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及配套 Mathlib。[验证脚本](./vertical-centers-20261231/verify.py)逐份核对输出，四份 Lean 文件共 25 条局部定理，未覆盖全部几何推导。

| 源文件 | 记录 | 核对范围 |
| --- | --- | --- |
| [VerticalCenter.lean](./vertical-centers-20261231/VerticalCenter.lean) | [verticalcenterlean.log](./vertical-centers-20261231/verticalcenterlean.log) | 中心参数、重数与旋转，9 条 |
| [centers100.py](./vertical-centers-20261231/centers100.py) | [centers.log](./vertical-centers-20261231/centers.log) | 30 个多项式和 7140 组旋转 |
| [AxisSplitting.lean](./vertical-centers-20261231/AxisSplitting.lean) | [axissplittinglean.log](./vertical-centers-20261231/axissplittinglean.log) | 分裂与商点算术，4 条 |
| [splitting100.py](./vertical-centers-20261231/splitting100.py) | [splitting.log](./vertical-centers-20261231/splitting.log) | 28440 组轨道与 227520 次复合 |
| [degrees100.py](./vertical-centers-20261231/degrees100.py) | [degrees.log](./vertical-centers-20261231/degrees.log) | 分拆表交叉核对至次数 72 |
| [Passports.lean](./vertical-centers-20261231/Passports.lean) | [passportslean.log](./vertical-centers-20261231/passportslean.log) | 次数表的局部算术，6 条 |
| [shear100.py](./vertical-centers-20261231/shear100.py) | [shear.log](./vertical-centers-20261231/shear.log) | 672 组 Laurent 计算 |
| [ScalingLaw.lean](./vertical-centers-20261231/ScalingLaw.lean) | [scalinglawlean.log](./vertical-centers-20261231/scalinglawlean.log) | 缩放方程的代数步骤，6 条 |

以 UTF-8、LF 计，[验证日志](./vertical-centers-20261231/verify.log) SHA-256 为 `ad16d7b330f9927f78d60988f81e6ab19a86fa5d5c859bf01ce37c267bdf0495`，[重放日志](./vertical-centers-20261231/replay.log)为 `a5506959512ca476c1f20bc904f54c956045e4254d6783dafb436dfc220fc662`。[分章脚本](./vertical-centers-20261231/make_chapters.py)和 [ctexbook 源](./vertical-centers-20261231/book.tex)经 XeLaTeX 三遍生成 [86 页论文](./vertical-centers-20261231/book.pdf)，SHA-256 为 `bb955ea98b84a75efa70fbee6fd0b021326597be2545cc1fddf68812c000e7c2`。检出 160 个小节编号，末遍未报溢出或缺字，抽查第 1、4、10、25、35、65、85、86 页。

[本卷重放](./vertical-centers-20261231/replay100.py)默认只复算本卷。[前卷期望记录](./vertical-centers-20261231/previous.expected)来自第 99 卷已有文件。第 10 至 98 卷整段重放在本条写入时尚未取得退出码。第 10 至 94 卷的成功记录及 95 至 97 卷的分段结果仍分别保留。

## 第九十九卷的重放与核验范围

在仓库根执行 `python -B research/double-origin-20261231/verify.py` 与 `python -B research/double-origin-20261231/replay99.py`，均退出零。使用 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 与配套 Mathlib。[核验脚本](./double-origin-20261231/verify.py)逐项核对五个精确脚本和五份 Lean 输出，42 条局部定理依赖限于 `propext`、`Classical.choice`、`Quot.sound`，未引入证明占位。几何论证和一般猜想不在形式核验范围内。

| 源码 | 输出 | 核验内容 |
| --- | --- | --- |
| [DoubleOrigin.lean](./double-origin-20261231/DoubleOrigin.lean) | [doubleoriginlean.log](./double-origin-20261231/doubleoriginlean.log) | 二次模型与图变换，11 条 |
| [ConicCompanion.lean](./double-origin-20261231/ConicCompanion.lean) | [coniccompanionlean.log](./double-origin-20261231/coniccompanionlean.log) | 伴随方程及两个投影，9 条 |
| [conic99.py](./double-origin-20261231/conic99.py) | [conic.log](./double-origin-20261231/conic.log) | 二次模型的判别式和约分 |
| [PlaneLifts.lean](./double-origin-20261231/PlaneLifts.lean) | [planeliftslean.log](./double-origin-20261231/planeliftslean.log) | 反向平面映射，10 条 |
| [lifts99.py](./double-origin-20261231/lifts99.py) | [lifts.log](./double-origin-20261231/lifts.log) | 两种中心和切比雪夫恒等式 |
| [SingleRoot.lean](./double-origin-20261231/SingleRoot.lean) | [singlerootlean.log](./double-origin-20261231/singlerootlean.log) | 单根分解及导数，4 条 |
| [hermite99.py](./double-origin-20261231/hermite99.py) | [hermite.log](./double-origin-20261231/hermite.log) | 异号插值和奇次修正 |
| [BoundaryStar.lean](./double-origin-20261231/BoundaryStar.lean) | [boundarystarlean.log](./double-origin-20261231/boundarystarlean.log) | 链递推与若干行方程，8 条 |
| [atlas99.py](./double-origin-20261231/atlas99.py) | [atlas.log](./double-origin-20261231/atlas.log) | 35 个交格和 32 组偶极阶 |
| [orbits99.py](./double-origin-20261231/orbits99.py) | [orbits.log](./double-origin-20261231/orbits.log) | 40 个置换群和完整分块 |

按 UTF-8 与 LF 计，[验证日志](./double-origin-20261231/verify.log) SHA-256 为 `fa4203b5ee11b5f6061d52795445a7e0f011b9085ff2fa3e3ae5b357786766bc`，[重放日志](./double-origin-20261231/replay.log)为 `7f8130ca2d9a453d88411add6ee3179a74c5d76c51a2e203232ad39e65b67de5`。由 [分章脚本](./double-origin-20261231/make_chapters.py)生成正文，XeLaTeX 三遍编译 [ctexbook 源码](./double-origin-20261231/book.tex)。[成稿](./double-origin-20261231/book.pdf) 86 页，SHA-256 为 `0dace28cadcdf3e7f59b1009b0d8e0479cbd520bb46367f83052f553f1a09965`。全部 160 个小节编号可检出，抽查第 1、4、9、25、38、61、80、85、86 页。最后一遍未报缺字或溢出。

本卷默认重放只执行本卷。[前卷期望记录](./double-origin-20261231/previous.expected)由第 98 卷既存文件生成。第 10 至 98 卷的独立原递归已于 2026 年 12 月 31 日 21 时 57 分 UTC 从 `b63a875` 启动，本条写入时尚未取得退出结果。此前第 10 至 94 卷整链和 95 至 97 卷分段记录保留如下。

## 第九十八卷的重放与核验范围

在仓库根执行 `python -B research/conjugate-intersections-20261231/verify.py` 及 `python -B research/conjugate-intersections-20261231/replay98.py`。两者均退出零。Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及配套 Mathlib。5 份精确脚本与 4 份 Lean 文件的输出逐字核对。30 条局部声明逐条核验名称与公理清单，仅允许标准基础依赖，源码另查证明占位。几何推导未整体形式化。

| 源码 | 输出 | 核验范围 |
|---|---|---|
| [FourFields.lean](./conjugate-intersections-20261231/FourFields.lean) | [fourfieldslean.log](./conjugate-intersections-20261231/fourfieldslean.log) | 交数投影与方格，7 条 |
| [grid98.py](./conjugate-intersections-20261231/grid98.py) | [grid.log](./conjugate-intersections-20261231/grid.log) | 格点和有限轨道 |
| [PolarGrowth.lean](./conjugate-intersections-20261231/PolarGrowth.lean) | [polargrowthlean.log](./conjugate-intersections-20261231/polargrowthlean.log) | 边界数值与整数余量，7 条 |
| [polar98.py](./conjugate-intersections-20261231/polar98.py) | [polar.log](./conjugate-intersections-20261231/polar.log) | 图的行列式、商群与秩一余量 |
| [diagram98.py](./conjugate-intersections-20261231/diagram98.py) | [diagram.log](./conjugate-intersections-20261231/diagram.log) | 带标记的例外树 |
| [CuspTransfer.lean](./conjugate-intersections-20261231/CuspTransfer.lean) | [cusptransferlean.log](./conjugate-intersections-20261231/cusptransferlean.log) | 三次方程、系数、整除及极阶，8 条 |
| [transfer98.py](./conjugate-intersections-20261231/transfer98.py) | [transfer.log](./conjugate-intersections-20261231/transfer.log) | 有理模型和 66 张局部图 |
| [TwoCharts.lean](./conjugate-intersections-20261231/TwoCharts.lean) | [twochartslean.log](./conjugate-intersections-20261231/twochartslean.log) | 换图、括号及半阶极点，8 条 |
| [twocharts98.py](./conjugate-intersections-20261231/twocharts98.py) | [twocharts.log](./conjugate-intersections-20261231/twocharts.log) | 13 组主部和 221 项首系数 |

按 UTF-8 与 LF 计，[验证日志](./conjugate-intersections-20261231/verify.log) SHA-256 为 `3b626f8c880e1a27b9c64b8630d26ff887a6cc3552ba81865fe3e96647f5985b`，[重放日志](./conjugate-intersections-20261231/replay.log)为 `09fd7bea2b14024674894807fad42089f599eea24eae8654f6dd643ca1ec5797`。运行 [分章脚本](./conjugate-intersections-20261231/make_chapters.py)，XeLaTeX 三遍编译 [ctexbook 源码](./conjugate-intersections-20261231/book.tex)。[成稿](./conjugate-intersections-20261231/book.pdf) 86 页，SHA-256 为 `c176022b7587b16a0f8be26887129b01e03c1894d775e2263a4a9e93cfcb2f08`。文本检查覆盖 G6448–6527 各两小节，抽看封面、目录、正文和末页，编译未报缺字和溢出。

### 历史链衔接

第 10 至 97 卷的递归重跑在第 19 卷执行 `fixed19.py` 时出现退出值 `1073807364`，无成功退出记录。保留第 10 至 94 卷已完成的递归日志。另在 `fcf6b6f327f412352d43fe311ad10f816712ab8a` 所含前卷上执行 `python -B research/conjugate-intersections-20261231/segments98.py`。[脚本](./conjugate-intersections-20261231/segments98.py)核对第 94 卷末端实际摘要、逐卷重跑 95 至 97 并按各卷格式核验前卷相接关系。[分段输出](./conjugate-intersections-20261231/segments.log) SHA-256 为 `1b442b73862cd0e2a0aad6c3ff2ba1d5ed8221d1c0f04188940d39696cdd8d4b`。末端合成摘要与 [本卷前序预期](./conjugate-intersections-20261231/previous.expected)一致。这次检查没有从第 10 卷重新执行整个前缀。

## 第 10 至 94 卷递归重放完成

从提交 `83995d4afc4078dca20db62359a91f8596673edc` 启动 `python -B research/residual-sheets-20261231/replay94.py --previous`。UTC 从 2026 年 12 月 31 日 18 时 19 分 45 秒 至 同日 20 时 56 分 18 秒，实际退出码为零。按 UTF-8 与 LF 对照，[完整输出](./omitted-exponents-20261231/previous.log)与[预期输出](./omitted-exponents-20261231/previous.expected)逐字一致，SHA-256 为 `5aa934e44d9ba65e95ff2231cb40be00de22a3496062dfdd1b9aed2c9bb23b5b`。各级默认脚本自行核对前卷输出。此结果只覆盖脚本列出的检验，未将手写数学证明整体形式化。

## 第九十七卷的重放和核验边界

在仓库根执行 `python -B research/companion-contacts-20261231/verify.py` 和 `python -B research/companion-contacts-20261231/replay97.py`，均返回零。Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及配套 Mathlib。三份脚本及三份 Lean 源码的输出与所存日志逐字相符。20 条局部定理逐条检查名称和公理清单，源码通过证明占位筛查。按 UTF-8、LF 计，[验证日志](./companion-contacts-20261231/verify.log) SHA-256 为 `a8062486af617fb2124f532c36bb2e37d4ad0046d261cf758e13bf2f77c2aade`，[重放日志](./companion-contacts-20261231/replay.log)为 `eb8611a12f2e28bc2aaf43651264de4abb9692e0d4065a1f4cb1c9a1fe72de56`。

| 源码 | 输出 | 核验范围 |
|---|---|---|
| [BoundaryWeights.lean](./companion-contacts-20261231/BoundaryWeights.lean) | [boundaryweightslean.log](./companion-contacts-20261231/boundaryweightslean.log) | 边界相邻极阶和自交数，7 条 |
| [finitecontact97.py](./companion-contacts-20261231/finitecontact97.py) | [finitecontact.log](./companion-contacts-20261231/finitecontact.log) | 逆映射例子与有限接触 |
| [TowerGap.lean](./companion-contacts-20261231/TowerGap.lean) | [towergaplean.log](./companion-contacts-20261231/towergaplean.log) | 两层交数、Euler 数和行列式，6 条 |
| [doublechart97.py](./companion-contacts-20261231/doublechart97.py) | [doublechart.log](./companion-contacts-20261231/doublechart.log) | 二重覆盖的开图与切线 |
| [CubicLift.lean](./companion-contacts-20261231/CubicLift.lean) | [cubicliftlean.log](./companion-contacts-20261231/cubicliftlean.log) | 三次提升和整数排除，7 条 |
| [polecheck97.py](./companion-contacts-20261231/polecheck97.py) | [polecheck.log](./companion-contacts-20261231/polecheck.log) | 四类斜率、奇偶权及严格整除 |

由[中文源码](./companion-contacts-20261231/book.tex)和[分章程序](./companion-contacts-20261231/make_chapters.py)经三遍 XeLaTeX 编成[论文](./companion-contacts-20261231/book.pdf)。86 页，目录 80 章和 160 个小节逐页匹配，另抽看第 1、4、10、25、31、35、65、85、86 页。终版未检出空页、缺字、溢出或排版警告。PDF SHA-256 为 `c1ad325b1b19ede9906b8285479410ac0c9a20c278e894ee933c24ca7166f20c`。

检查包括 14 组缺次数界的逆映射样例、4 张二次覆盖图、16 个带参数的行列式代入、255 个权次数和 65408 个严格不等阶组合。完整几何证明仍须独立复核。历史递归已通过第 10 至 91 卷。第 10 至 94 卷从 `83995d4a` 于 2026 年 12 月 31 日 UTC 18 时 19 分 45 秒另行启动，以实际退出码和完整日志为准。

## 第九十六卷的重放和核验边界

仓库根执行 `python -B research/conjugate-traces-20261231/verify.py`、`python -B research/conjugate-traces-20261231/replay96.py` 均返回零。Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及配套 Mathlib。4 个 Python 脚本和 5 份 Lean 源码的输出与日志逐字一致，30 条局部定理的名称、证明占位筛查及公理清单检查通过。按 UTF-8、LF 计，[验证日志](./conjugate-traces-20261231/verify.log) SHA-256 为 `de9c15bf0b3e0ab08d9971497f7de09ae62533700df85f012948e20eaaf33f72`，[重放日志](./conjugate-traces-20261231/replay.log)为 `9589caaa58dc6cdf0350a722ba42ce930661d3e06ae04d5d73d5d60ea1896644`。

| 源码 | 输出 | 核验范围 |
|---|---|---|
| [ConjugateBound.lean](./conjugate-traces-20261231/ConjugateBound.lean) | [conjugateboundlean.log](./conjugate-traces-20261231/conjugateboundlean.log) | 除子括号与矩形估计，7 条 |
| [FirstVariation.lean](./conjugate-traces-20261231/FirstVariation.lean) | [firstvariationlean.log](./conjugate-traces-20261231/firstvariationlean.log) | 首个变化系数及局部次数，6 条 |
| [residual96.py](./conjugate-traces-20261231/residual96.py) | [residual.log](./conjugate-traces-20261231/residual.log) | 剩余有理函数与低重分歧 |
| [FormalStep.lean](./conjugate-traces-20261231/FormalStep.lean) | [formalsteplean.log](./conjugate-traces-20261231/formalsteplean.log) | 直线提升的归纳步骤，6 条 |
| [conductor96.py](./conjugate-traces-20261231/conductor96.py) | [conductor.log](./conjugate-traces-20261231/conductor.log) | 极轴导子、两尖点一双点与形式反演 |
| [ThreeZeros.lean](./conjugate-traces-20261231/ThreeZeros.lean) | [threezeroslean.log](./conjugate-traces-20261231/threezeroslean.log) | 三倍增长的整数及差阶，4 条 |
| [ExactOrders.lean](./conjugate-traces-20261231/ExactOrders.lean) | [exactorderslean.log](./conjugate-traces-20261231/exactorderslean.log) | 微分阶数和秩的不等式，7 条 |
| [orbitchecks96.py](./conjugate-traces-20261231/orbitchecks96.py) | [orbitchecks.log](./conjugate-traces-20261231/orbitchecks.log) | 七种零端输入与终式配平 |
| [exactdx96.py](./conjugate-traces-20261231/exactdx96.py) | [exactdx.log](./conjugate-traces-20261231/exactdx.log) | 微分模型及单项式留数 |

由[中文源码](./conjugate-traces-20261231/book.tex)和[分章程序](./conjugate-traces-20261231/make_chapters.py)经三遍 XeLaTeX 编成[论文](./conjugate-traces-20261231/book.pdf)。86 页，目录 80 章及 160 个小节逐页匹配，另抽看第 1、4、10、25、35、65、85、86 页。终版未检出空页、缺字、溢出或排版警告。PDF SHA-256 为 `a1a930d387e37f6b45b72dc8665c896b311e752f551244fa64ae0607548d8943`。

脚本复核 45 组剩余有理函数、三组十二阶形式反演、15399 组双标记严格号、$p\le80$ 时通过整除的 374 行局部整数以及 49 组单项式留数等。未以这些有限计算验证一般几何结论。整体手证尚未形式化。

历史递归已通过第 10 至 91 卷。第 10 至 94 卷从 `83995d4a` 于 2026 年 12 月 31 日 UTC 18 时 19 分 45 秒另行启动，须以实际退出码和完整日志为准。

## 第九十五卷的重放与核验边界

从仓库根执行 `python -B research/omitted-exponents-20261231/verify.py` 和 `python -B research/omitted-exponents-20261231/replay95.py` 均返回零。Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及配套 Mathlib。4 份 Python 计算和 5 份 Lean 源码重放，与日志逐字相符。39 条定理按名称、证明占位和所列公理依赖逐条检查，未检出规定范围外依赖。按 UTF-8、LF 计算，[验证日志](./omitted-exponents-20261231/verify.log) SHA-256 为 `5f1653ca27f2865fc7cf684dc7029552c5e52c6c889f4673874fefeca1e4e264`，[当卷重放](./omitted-exponents-20261231/replay.log)为 `c0c1076114442254e571cdc7f226b866597163d6544c4d8e5580a0d7b7e08e5d`。

| 源码 | 输出 | 核验范围 |
|---|---|---|
| [ActivityDescent.lean](./omitted-exponents-20261231/ActivityDescent.lean) | [activitydescentlean.log](./omitted-exponents-20261231/activitydescentlean.log) | 活动逆像与分划，8 条 |
| [supports95.py](./omitted-exponents-20261231/supports95.py) | [supports.log](./omitted-exponents-20261231/supports.log) | 有限置换生成元对 |
| [PrefixDifference.lean](./omitted-exponents-20261231/PrefixDifference.lean) | [prefixdifferencelean.log](./omitted-exponents-20261231/prefixdifferencelean.log) | 四项差数及逐项消失，8 条 |
| [TerminalGap.lean](./omitted-exponents-20261231/TerminalGap.lean) | [terminalgaplean.log](./omitted-exponents-20261231/terminalgaplean.log) | 两种返回、终式上界，7 条 |
| [nodeorders95.py](./omitted-exponents-20261231/nodeorders95.py) | [nodeorders.log](./omitted-exponents-20261231/nodeorders.log) | 节点与终式整数表 |
| [moments95.py](./omitted-exponents-20261231/moments95.py) | [moments.log](./omitted-exponents-20261231/moments.log) | 首面微分方程的显式族 |
| [MarkedSphere.lean](./omitted-exponents-20261231/MarkedSphere.lean) | [markedspherelean.log](./omitted-exponents-20261231/markedspherelean.log) | 闭路、余数和重构宽度，8 条 |
| [rotation95.py](./omitted-exponents-20261231/rotation95.py) | [rotation.log](./omitted-exponents-20261231/rotation.log) | 整数相位及有限纤维表 |
| [ExcessNode.lean](./omitted-exponents-20261231/ExcessNode.lean) | [excessnodelean.log](./omitted-exponents-20261231/excessnodelean.log) | 大分母增长、赋值和单极轴算术，8 条 |

由[中文源码](./omitted-exponents-20261231/book.tex)及[分章程序](./omitted-exponents-20261231/make_chapters.py)经三遍 XeLaTeX 编成[论文](./omitted-exponents-20261231/book.pdf)。共 86 页，目录 80 章及 160 个小节逐页匹配，另抽看第 1、4、18、35、59、65、75、84、86 页。终版无空页、缺字、溢出或排版警告。PDF SHA-256 为 `30c76286c90737617caf22ca01f18a4499efa89140439c7bed313c52a20a3c1b`。

有限验证含 2082 组生成元对、121285 行配平数据、88073 个终式整数例、23308 个通过补充整除的端点及 2784 组分歧表。[G6267](./omitted-exponents-20261231/phasecheck95.md) 保留先前漏掉整除条件的错误输入。解析提升、曲面几何及域论整体仍为手证。

第 10 至 91 卷已递归重放通过。第 10 至 94 卷从 `83995d4a` 于 2026 年 12 月 31 日 UTC 18 时 19 分 45 秒另行启动，须等实际退出码和完整日志，不计入上述通过范围。

## 第九十四卷的复算和验证范围

从根目录执行 `python -B research/residual-sheets-20261231/verify.py` 与 `python -B research/residual-sheets-20261231/replay94.py` 均返回零。Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及配套 Mathlib。4 份 Python 脚本及 6 份 Lean 源码的输出逐字匹配。37 条定理逐条检查名称、证明占位和公理依赖，打印结果中的依赖限于 `propext`、`Classical.choice` 和 `Quot.sound`。按 UTF-8、LF 计算，[验证记录](./residual-sheets-20261231/verify.log)的 SHA-256 为 `dcaaa21ff96952b03d1c0f0aad141b546356a7203053ce805677bbe928bb22cc`，[默认重放记录](./residual-sheets-20261231/replay.log)为 `5a3323fea913bccbfde1abd11e8d53d88fd1a604162c31cbd9cbf26e858d30ef`。

| 源码 | 输出 | 核验范围 |
|---|---|---|
| [OuterPhase.lean](./residual-sheets-20261231/OuterPhase.lean) | [outerphaselean.log](./residual-sheets-20261231/outerphaselean.log) | 首相位片数及有限权增长，6 条 |
| [earlymatrix94.py](./residual-sheets-20261231/earlymatrix94.py) | [earlymatrix.log](./residual-sheets-20261231/earlymatrix.log) | 盘外表及三行矩阵 |
| [CriticalAdjunction.lean](./residual-sheets-20261231/CriticalAdjunction.lean) | [criticaladjunctionlean.log](./residual-sheets-20261231/criticaladjunctionlean.log) | 伴随次数与交叉项，6 条 |
| [phasepowers94.py](./residual-sheets-20261231/phasepowers94.py) | [phasepowers.log](./residual-sheets-20261231/phasepowers.log) | 盘外排列、返回幂和逆类 |
| [DiskReturn.lean](./residual-sheets-20261231/DiskReturn.lean) | [diskreturnlean.log](./residual-sheets-20261231/diskreturnlean.log) | 分块不等式及同余消元，6 条 |
| [AllGroups.lean](./residual-sheets-20261231/AllGroups.lean) | [allgroupslean.log](./residual-sheets-20261231/allgroupslean.log) | 主除子交数算术与整组求和，7 条 |
| [wholesums94.py](./residual-sheets-20261231/wholesums94.py) | [wholesums.log](./residual-sheets-20261231/wholesums.log) | 整组等变投影和严格界 |
| [LastScale.lean](./residual-sheets-20261231/LastScale.lean) | [lastscalelean.log](./residual-sheets-20261231/lastscalelean.log) | 共同链长度、末项界及周期下界，7 条 |
| [onegrowth94.py](./residual-sheets-20261231/onegrowth94.py) | [onegrowth.log](./residual-sheets-20261231/onegrowth.log) | 直接平移和与单次增长整数筛查 |
| [ScaleGap.lean](./residual-sheets-20261231/ScaleGap.lean) | [scalegaplean.log](./residual-sheets-20261231/scalegaplean.log) | 严格正差、整除和重叠推论，5 条 |

[ctexbook 源码](./residual-sheets-20261231/book.tex)和[分章程序](./residual-sheets-20261231/make_chapters.py)经 XeLaTeX 编成[中文论文](./residual-sheets-20261231/book.pdf)。86 页，80 章及 160 个小节逐页核验。抽看第 1、4、10、22、38、57、61、77、85、86 页。终版无空页、缺字、溢出或排版警告，PDF SHA-256 为 `fbed89419f33d01e895d8bf2afb7b32dbaeb9f64935e0ba6ae1842a52580d6bc`。

计算包括 2662 组盘外参数、4960 个整组模型及 18480 个直接平移和。[G6206](./residual-sheets-20261231/arithexample94.md) 中仍通过单次增长算术筛查的 5629 项没有几何实现保证。以上未包括整体拓扑和数值交数理论的形式化。第 10 至 91 卷已递归重放通过。第 10 至 94 卷从提交 `83995d4a` 于 2026 年 12 月 31 日 UTC 18 时 19 分 45 秒另行启动，结果须等退出码和完整输出核对，当前不计为通过。

## 第 10 至 91 卷递归重放完成

2026 年 12 月 31 日 UTC 14:58:20 至 17:25:07，在本项目根目录执行 `python -B research/triangle-families-20261231/replay91.py --previous`。已核对进程退出码为零。[实际输出](./critical-products-20261231/previous.log)与[第 92 卷的预期输出](./critical-products-20261231/previous.expected)逐字一致。另核对第 91 卷的 [previous.expected](./triangle-families-20261231/previous.expected) 及 [verify.log](./triangle-families-20261231/verify.log) 的 SHA-256，均与该次输出吻合。按 UTF-8 和 LF 计算的实际输出摘要为 `2324a52fd64f5cf97c517d9271feced10562a283c667ec5ed120df7f6acf7c19`。

这一记录更新此前的在途状态。覆盖各卷默认路径纳入的历史计算，不包括另选的长算例和未形式化的手证。第 92、93 卷的当卷默认重放另见下文。

## 第九十三卷的重放与核验边界

从仓库根目录执行 `python -B research/corner-valuations-20261231/verify.py` 和 `python -B research/corner-valuations-20261231/replay93.py`，均返回零。环境为 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 与配套 Mathlib。七份精确脚本与七份 Lean 源码逐份匹配记录。49 条局部定理核对名称、占位检查和打印的公理依赖。按 UTF-8 和 LF，[验证记录](./corner-valuations-20261231/verify.log)的 SHA-256 为 `8e48fbefee0a0c62d56f4b7d3367453b203b47239e59d57032ed43590d030a54`，[默认重放记录](./corner-valuations-20261231/replay.log)为 `f144818c59ba048b1ce2adcc6fbb5c7a1e793581a0c42b8e4eaafd0e2cd7303c`。

| 源码 | 记录 | 核验内容 |
|---|---|---|
| [CornerWeights.lean](./corner-valuations-20261231/CornerWeights.lean) | [cornerweightslean.log](./corner-valuations-20261231/cornerweightslean.log) | 角点两端的最高次与根比较，8 条 |
| [cornercheck93.py](./corner-valuations-20261231/cornercheck93.py) | [cornercheck.log](./corner-valuations-20261231/cornercheck.log) | 旋转、角点基及同权项 |
| [ShortCubic.lean](./corner-valuations-20261231/ShortCubic.lean) | [shortcubiclean.log](./corner-valuations-20261231/shortcubiclean.log) | 短三次式、导数及取余，8 条 |
| [FifthResidual.lean](./corner-valuations-20261231/FifthResidual.lean) | [fifthresiduallean.log](./corner-valuations-20261231/fifthresiduallean.log) | 五倍数模型的余项恒等式，7 条 |
| [fifthcheck93.py](./corner-valuations-20261231/fifthcheck93.py) | [fifthcheck.log](./corner-valuations-20261231/fifthcheck.log) | 模型结点和交点 |
| [fifthbands93.py](./corner-valuations-20261231/fifthbands93.py) | [fifthbands.log](./corner-valuations-20261231/fifthbands.log) | 实根与非实结点的次序 |
| [TwoTangencies.lean](./corner-valuations-20261231/TwoTangencies.lean) | [twotangencieslean.log](./corner-valuations-20261231/twotangencieslean.log) | 相切和两个接入次序的集合推断，5 条 |
| [thirdwall93.py](./corner-valuations-20261231/thirdwall93.py) | [thirdwall.log](./corner-valuations-20261231/thirdwall.log) | 三倍数的实根位置和小片数算术 |
| [MiddleRoot.lean](./corner-valuations-20261231/MiddleRoot.lean) | [middlerootlean.log](./corner-valuations-20261231/middlerootlean.log) | 三倍数的覆盖、两点轨道和片数，5 条 |
| [rationalpower93.py](./corner-valuations-20261231/rationalpower93.py) | [rationalpower.log](./corner-valuations-20261231/rationalpower.log) | 二项式符号及正系数证书 |
| [fifthpower93.py](./corner-valuations-20261231/fifthpower93.py) | [fifthpower.log](./corner-valuations-20261231/fifthpower.log) | 四次十次参数、五次元及临界商 |
| [NextPower.lean](./corner-valuations-20261231/NextPower.lean) | [nextpowerlean.log](./corner-valuations-20261231/nextpowerlean.log) | 尾项符号和五次代回，7 条 |
| [SheetBounds.lean](./corner-valuations-20261231/SheetBounds.lean) | [sheetboundslean.log](./corner-valuations-20261231/sheetboundslean.log) | 片数下界及剩余片推论，9 条 |
| [sheetcost93.py](./corner-valuations-20261231/sheetcost93.py) | [sheetcost.log](./corner-valuations-20261231/sheetcost.log) | 分块内积、两种相消及三层整数测试 |

[分章程序](./corner-valuations-20261231/make_chapters.py)与 [ctexbook 源码](./corner-valuations-20261231/book.tex)经 XeLaTeX 编成[中文论文](./corner-valuations-20261231/book.pdf)。86 页，核对 80 章及 160 个小节的页位。调整第 22 章一处字距过松的段落，终版无空白页、缺字、排版警告或溢出。抽看第 1、4、10、27、38、49、72、84、85、86 页。PDF SHA-256 为 `48e23e87623b28897f967a6e73d8da35a5391d945342ae2becdf5e52ab6118a3`。

片对分块的 560 组平均与 14397 组片数检验不代表实际几何实现。拓扑道路、近似根、共同解消及整体论证尚未全篇形式化。本卷默认重放不递归。第 10 至 88 卷已有历史重放存档，第 10 至 91 卷另行运行，以其退出码和[G6047](./critical-products-20261231/scope92.md) 所在卷的预期输出为准。

## 第九十二卷实跑与复核范围

从仓库根目录运行 `python -B research/critical-products-20261231/verify.py` 与 `python -B research/critical-products-20261231/replay92.py`，均返回零。使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 和对应 Mathlib。四份精确脚本和五份 Lean 源码，44 条局部定理。逐份检查输出、定理名、占位及公理依赖。按 UTF-8 和 LF，[验证记录](./critical-products-20261231/verify.log)的 SHA-256 为 `167c2bc39cdc735f63091f53695a4c17f24c5e38e0c1b42ed82ae74cb865efab`，[重放记录](./critical-products-20261231/replay.log)为 `f311d2da37478445e460e9d053aa318edbe431b6a842a4572c5520c75dc0b119`。

| 源码 | 输出 | 核验内容 |
|---|---|---|
| [TwoLevels.lean](./critical-products-20261231/TwoLevels.lean) | [twolevelslean.log](./critical-products-20261231/twolevelslean.log) | 临界值个数、分歧代价和复合，9 条 |
| [ResidueRank.lean](./critical-products-20261231/ResidueRank.lean) | [residueranklean.log](./critical-products-20261231/residueranklean.log) | 低权矩的秩矛盾及三点插值，9 条 |
| [moments92.py](./critical-products-20261231/moments92.py) | [moments.log](./critical-products-20261231/moments.log) | 120 组临界环和 6168 个低权分量 |
| [CubicGap.lean](./critical-products-20261231/CubicGap.lean) | [cubicgaplean.log](./critical-products-20261231/cubicgaplean.log) | 三次外层、连续缺口和直接消元，9 条 |
| [cubiccheck92.py](./critical-products-20261231/cubiccheck92.py) | [cubiccheck.log](./critical-products-20261231/cubiccheck.log) | 三次模型恒等式及 24 组截断 |
| [higherid92.py](./critical-products-20261231/higherid92.py) | [higherid.log](./critical-products-20261231/higherid.log) | 四次六次全族及二阶微分算子 |
| [HigherMoment.lean](./critical-products-20261231/HigherMoment.lean) | [highermomentlean.log](./critical-products-20261231/highermomentlean.log) | 反向权、递推对角和次数窗口，9 条 |
| [layers92.py](./critical-products-20261231/layers92.py) | [layers.log](./critical-products-20261231/layers.log) | 40 组相邻次数的精确多项式计算 |
| [WholeFibres.lean](./critical-products-20261231/WholeFibres.lean) | [wholefibreslean.log](./critical-products-20261231/wholefibreslean.log) | 完整纤维及分裂树的交集和整除，8 条 |

[章节生成](./critical-products-20261231/make_chapters.py) 与 [ctexbook](./critical-products-20261231/book.tex) 经 XeLaTeX 编成[中文论文](./critical-products-20261231/book.pdf)。86 页，80 章及 160 小节逐页核对，无空白页、缺字、末版排版溢出或警告。抽查第 1、4、10、25、30、35、44、62、65、73、85、86 页，缩短了封面副标题。PDF SHA-256 为 `57bc2078f0080fee4bd0f932607ea665f8fcb3eef71c312e7924900f68ba6396`。

近似根、曲线导子、逆分支和整体拓扑均未全篇形式化。本卷执行的是默认重放。第 10 至 88 卷历史递归已有存档。第 10 至 91 卷另行运行，以其退出码和[预期输出](./critical-products-20261231/previous.expected)比对为准。

## 第九十一卷实跑与复核范围

仓库根目录 `python -B research/triangle-families-20261231/verify.py` 与 `python -B research/triangle-families-20261231/replay91.py` 均返回零。Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 和对应 Mathlib。八份 Python 脚本和五份 Lean 源码共 41 条局部定理。逐份核对输出、定理名、证明占位和依赖。按 UTF-8 与 LF 计算，[验证](./triangle-families-20261231/verify.log) 的 SHA-256 为 `6a7ba67f0ad48c457bb472453d01bfd949485c382cc31c472779c12daf180207`，[重放](./triangle-families-20261231/replay.log) 为 `2f84c615e699f66fef9b98ff559e8b481d5efe29a63c8c78bd34da9f5dbb99e1`。

| 源码 | 输出 | 核验内容 |
|---|---|---|
| [triangle91.py](./triangle-families-20261231/triangle91.py) | [triangle.log](./triangle-families-20261231/triangle.log) | 四次三角形及交点 |
| [quartictri91.py](./triangle-families-20261231/quartictri91.py) | [quartictri.log](./triangle-families-20261231/quartictri.log) | 四次参数和重根排除 |
| [TriangleTest.lean](./triangle-families-20261231/TriangleTest.lean) | [triangletestlean.log](./triangle-families-20261231/triangletestlean.log) | 三角形与消元恒等式，9 条 |
| [quintictri91.py](./triangle-families-20261231/quintictri91.py) | [quintictri.log](./triangle-families-20261231/quintictri.log) | 五次参数及线性插值 |
| [parabolaint91.py](./triangle-families-20261231/parabolaint91.py) | [parabolaint.log](./triangle-families-20261231/parabolaint.log) | 五项整数证书 |
| [ParabolaIdentity.lean](./triangle-families-20261231/ParabolaIdentity.lean) | [parabolaidentitylean.log](./triangle-families-20261231/parabolaidentitylean.log) | 二次插值、除法和完整整数恒等式，11 条 |
| [findidentity91.py](./triangle-families-20261231/findidentity91.py) | [findidentity.log](./triangle-families-20261231/findidentity.log) | 从有理线性方程重建证书 |
| [realbands91.py](./triangle-families-20261231/realbands91.py) | [realbands.log](./triangle-families-20261231/realbands.log) | 实根排序及符号区间 |
| [MeridianSupports.lean](./triangle-families-20261231/MeridianSupports.lean) | [meridiansupportslean.log](./triangle-families-20261231/meridiansupportslean.log) | 支撑、块和判别式，8 条 |
| [CycleSplit.lean](./triangle-families-20261231/CycleSplit.lean) | [cyclesplitlean.log](./triangle-families-20261231/cyclesplitlean.log) | 轮换的交换与绕数修正，7 条 |
| [DescendOrbit.lean](./triangle-families-20261231/DescendOrbit.lean) | [descendorbitlean.log](./triangle-families-20261231/descendorbitlean.log) | 片投影、提升和筛选，6 条 |
| [jetmotion91.py](./triangle-families-20261231/jetmotion91.py) | [jetmotion.log](./triangle-families-20261231/jetmotion.log) | 法向行列式与十二参数 |
| [tilted91.py](./triangle-families-20261231/tilted91.py) | [tilted.log](./triangle-families-20261231/tilted.log) | 324 个临界环中的七个主元 |

[章节生成](./triangle-families-20261231/make_chapters.py) 和 [ctexbook](./triangle-families-20261231/book.tex) 经 XeLaTeX 编成[中文论文](./triangle-families-20261231/book.pdf)。86 页、80 章、160 小节，无缺字、空白页、排版溢出或末版警告。抽查第 1、4、10、17、22、25、35、65、85、86 页。PDF SHA-256 为 `f98dc3257718bab1b93baaed6710de951ab4a672e1e2c45765c649c91ea01b04`。

以上结果不含联合补群、射影正规化、Hodge 指标和整体代数分类的形式证明。第 10 至 88 卷历史递归已有实跑记录。[上一卷摘要](./triangle-families-20261231/previous.expected) 用于加 `--previous` 后的另行比对，不代表已运行第 10 至 90 卷的完整递归。

## 第 10 至 88 卷递归重放完成

2026 年 12 月 31 日 UTC 11:14:44 至 14:29:42，在本项目根目录运行 `python -B research/outer-parity-20261231/replay88.py --previous`。进程退出码为零。按第 88 卷入口默认递归路径重做历史链及当卷验证。[实际输出](./trace-interpolation-20261231/previous.log)与[第 89 卷保存的预期输出](./trace-interpolation-20261231/previous.expected)逐字一致，另对第 88 卷的 [previous.expected](./outer-parity-20261231/previous.expected) 和 [verify.log](./outer-parity-20261231/verify.log) 重新计算 SHA-256，均吻合。实际输出的 UTF-8、LF 摘要为 `7c5f5f73745e2cb7c3a8dcf0937d975135c1c04f2c7f8d00bf89613a02366221`。

这一记录更新此前“运行中”的状态。它确认默认入口实际运行及输出一致性，不覆盖没有纳入各卷默认入口的附加实验，也不代替手写证明的审查。

## 第九十卷实跑与复核范围

仓库根目录运行 `python -B research/cubic-minors-20261231/verify.py` 及 `python -B research/cubic-minors-20261231/replay90.py` 均退出零。Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 和对应 Mathlib。五份 Python 和五份 Lean，52 条局部定理，逐份比较输出并检查占位和所用公理。按 UTF-8 和 LF 计算，[整卷验证](./cubic-minors-20261231/verify.log) 的 SHA-256 为 `9f5b5a381d6c2be4e4473352c9dad5a3d66f9973a33af7eea169827f5a6340cc`，[重放](./cubic-minors-20261231/replay.log) 为 `81b82b7dc5b10c4e7e1033bd3c071c176021c825841d09deaf000d8da26d313c`。

| 源码 | 输出 | 核验内容 |
|---|---|---|
| [fourdet90.py](./cubic-minors-20261231/fourdet90.py) | [fourdet.log](./cubic-minors-20261231/fourdet.log) | 自由模及四行子式 |
| [CriticalMinors.lean](./cubic-minors-20261231/CriticalMinors.lean) | [criticalminorslean.log](./cubic-minors-20261231/criticalminorslean.log) | 幂次、子式和区间，10 条 |
| [opposite90.py](./cubic-minors-20261231/opposite90.py) | [opposite.log](./cubic-minors-20261231/opposite.log) | 异纤维混合系数与矩 |
| [OppositeFibers.lean](./cubic-minors-20261231/OppositeFibers.lean) | [oppositefiberslean.log](./cubic-minors-20261231/oppositefiberslean.log) | 极化和相位整除，11 条 |
| [sixrows90.py](./cubic-minors-20261231/sixrows90.py) | [sixrows.log](./cubic-minors-20261231/sixrows.log) | 175 组标准基及秩，含三个常数列例外 |
| [VectorSeparation.lean](./cubic-minors-20261231/VectorSeparation.lean) | [vectorseparationlean.log](./cubic-minors-20261231/vectorseparationlean.log) | 次数次序与线性消去，13 条 |
| [shortgcd90.py](./cubic-minors-20261231/shortgcd90.py) | [shortgcd.log](./cubic-minors-20261231/shortgcd.log) | 导数与公因式界 |
| [ShortDerivative.lean](./cubic-minors-20261231/ShortDerivative.lean) | [shortderivativelean.log](./cubic-minors-20261231/shortderivativelean.log) | 短乘子的次数和整除，9 条 |
| [dualcurve90.py](./cubic-minors-20261231/dualcurve90.py) | [dualcurve.log](./cubic-minors-20261231/dualcurve.log) | 两个特殊族的临界值及退化筛选 |
| [DualBudget.lean](./cubic-minors-20261231/DualBudget.lean) | [dualbudgetlean.log](./cubic-minors-20261231/dualbudgetlean.log) | 判别式、亏格与总额，9 条 |

[章节生成](./cubic-minors-20261231/make_chapters.py) 和 [ctexbook](./cubic-minors-20261231/book.tex) 经 XeLaTeX 编成[中文论文](./cubic-minors-20261231/book.pdf)，最终 86 页，80 章、160 小节，无缺字、空白页、溢出或最终警告。抽查第 1、4、41、44、82、86 页。PDF SHA-256 为 `50505d61034a035c93d315b29fe68a440bfd9d69527acee0331d5d89224c47da`。

[G5884](./cubic-minors-20261231/smallcliques90.md) 的取等参数已写入论文，尚需另以专门脚本核对全部交点。局部 Lean 结果未覆盖几何分类。第 10 至 81 卷的历史递归通过，第 10 至 88 卷的实跑继续单列。[上一卷摘要](./cubic-minors-20261231/previous.expected) 是预期值。含第 89 卷的重放需要 python-flint。

## 第八十九卷实跑与复核范围

根目录运行 `python -B research/trace-interpolation-20261231/verify.py` 和 `python -B research/trace-interpolation-20261231/replay89.py` 均退出零。环境为 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 和对应 Mathlib。八份精确脚本、五个 Lean 文件共 43 条局部定理，输出逐字一致。核对占位、定理名及每条公理依赖。按 UTF-8 和 LF 计算，[整卷验证](./trace-interpolation-20261231/verify.log) SHA-256 为 `b8beaf81b828738bf77462807677e4fedb2f94444e74aab0185af36c8079453d`，[重放](./trace-interpolation-20261231/replay.log) 为 `7d67d70da4babb34b426847b4b07dd3d476b49dc67fa4988fe8c4d6c0bc55c33`。

| 源码 | 输出 | 核验内容 |
|---|---|---|
| [ShiftAudit.lean](./trace-interpolation-20261231/ShiftAudit.lean) | [shiftauditlean.log](./trace-interpolation-20261231/shiftauditlean.log) | 平移与小标号，8 条 |
| [upperwindow89.py](./trace-interpolation-20261231/upperwindow89.py) | [upperwindow.log](./trace-interpolation-20261231/upperwindow.log) | 多中心误差和两种区间 |
| [axisresponse89.py](./trace-interpolation-20261231/axisresponse89.py) | [axisresponse.log](./trace-interpolation-20261231/axisresponse.log) | 固定坐标的微分响应 |
| [AxisVariation.lean](./trace-interpolation-20261231/AxisVariation.lean) | [axisvariationlean.log](./trace-interpolation-20261231/axisvariationlean.log) | 正系数与首阶变化，6 条 |
| [polartable89.py](./trace-interpolation-20261231/polartable89.py) | [polartable.log](./trace-interpolation-20261231/polartable.log) | 相切代数及有理余式 |
| [PolarBounds.lean](./trace-interpolation-20261231/PolarBounds.lean) | [polarboundslean.log](./trace-interpolation-20261231/polarboundslean.log) | 整数权和消元边界，10 条 |
| [exceptional89.py](./trace-interpolation-20261231/exceptional89.py) | [exceptional.log](./trace-interpolation-20261231/exceptional.log) | 六倍数的两次消元 |
| [constantvector89.py](./trace-interpolation-20261231/constantvector89.py) | [constantvector.log](./trace-interpolation-20261231/constantvector.log) | 常斜率全体秩检验 |
| [dickson89.py](./trace-interpolation-20261231/dickson89.py) | [dickson.log](./trace-interpolation-20261231/dickson.log) | 特殊斜率的 Dickson 展开 |
| [affineslope89.py](./trace-interpolation-20261231/affineslope89.py) | [affineslope.log](./trace-interpolation-20261231/affineslope.log) | 一次斜率投影和消元 |
| [dualcheck89.py](./trace-interpolation-20261231/dualcheck89.py) | [dualcheck.log](./trace-interpolation-20261231/dualcheck.log) | 另一顺序降次后重做投影及结果式 |
| [UniversalRows.lean](./trace-interpolation-20261231/UniversalRows.lean) | [universalrowslean.log](./trace-interpolation-20261231/universalrowslean.log) | 特征递推、权界和小次数，11 条 |
| [FiberSections.lean](./trace-interpolation-20261231/FiberSections.lean) | [fibersectionslean.log](./trace-interpolation-20261231/fibersectionslean.log) | 截面数、亏格差和对易幂，8 条 |

[G5792](./trace-interpolation-20261231/independentend89.md) 的另一消元与 [G5786](./trace-interpolation-20261231/specialthree89.md) 均得到次数 40 和 48 的结果式，公因式为一。[G5794](./trace-interpolation-20261231/polarreview89.md) 与 [G5807](./trace-interpolation-20261231/scope89.md) 区别手证和局部核验。[make_chapters.py](./trace-interpolation-20261231/make_chapters.py)、[book.tex](./trace-interpolation-20261231/book.tex) 生成[中文论文](./trace-interpolation-20261231/book.pdf)，XeLaTeX 最终 86 页，80 章、160 小节，无最终警告、缺字或空白页。抽样渲染第 1、4、35、64、75、85、86 页。PDF SHA-256 为 `1db2f78f5e8a7d95386ff34ae1d434062fdd6ea3c16ccf987d4f82dc9369eb46`。

第 10 至 81 卷的递归已完成。第 10 至 88 卷链仍在运行。[previous.expected](./trace-interpolation-20261231/previous.expected) 是由第 88 卷两份文件生成的预期摘要，未作为本轮递归实际输出。

## 2026 年 12 月 31 日 · 第 10 至 81 卷默认链实跑完成

在项目 G 盘的仓库根运行 `python -B research/outer-cycles-20261230/replay81.py --previous`，于 11:14 UTC 退出零。启用断言，保留项目已有 python-flint 0.9.0 的导入路径，SymPy 按原脚本使用 Python 整数实现。第 80 卷输出与第 81 卷预期相符，随后本卷验证输出也逐字匹配。已对外层输出的两个 SHA-256 分别以实际文件重算。

保存的[实际日志](./quartic-descent-20261231/previous.log)与第 82 卷[预期](./quartic-descent-20261231/previous.expected)按 UTF-8、LF 比较完全相同，摘要为 `3ba3fba0d96890eebb3d67483087575265d25d9dcfd00acc0401c4bf95fe9730`。先前的句柄失效、缺少依赖两次尝试均未计为成功。该链只涵盖默认验证。第 88 卷的递归链已接续启动，不提前计入实跑。

## 第八十八卷的实跑与独立复核

在仓库根运行 `python -B research/outer-parity-20261231/verify.py` 和 `python -B research/outer-parity-20261231/replay88.py`，均退出零。使用 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及对应 Mathlib。八份精确脚本和六份 Lean 源码共 44 条局部定理，与各自记录逐字一致。检查了占位、命名、公理依赖和输出行数，覆盖边界见 [G5713](./outer-parity-20261231/traceformal88.md)。按 UTF-8、LF 计，[整卷日志](./outer-parity-20261231/verify.log) SHA-256 为 `effdc572fc5bfae1eef3e67e1cac50bde8c219e3f70779f57e9201c2f1fdaaec`，[重放日志](./outer-parity-20261231/replay.log) 为 `a38282544ef425ac0644f124def082852aa0dfe0a12fc892b283ad8da48c5f69`。

| 源码 | 输出 | 内容 |
|---|---|---|
| [FirstDeviation.lean](./outer-parity-20261231/FirstDeviation.lean) | [firstdeviationlean.log](./outer-parity-20261231/firstdeviationlean.log) | 首次偏离的整数和系数条件，6 条 |
| [firstdeviation88.py](./outer-parity-20261231/firstdeviation88.py) | [firstdeviation.log](./outer-parity-20261231/firstdeviation.log) | 归一化递推及首项变化 |
| [HighMarker.lean](./outer-parity-20261231/HighMarker.lean) | [highmarkerlean.log](./outer-parity-20261231/highmarkerlean.log) | 高标号和相邻格点，8 条 |
| [highmarker88.py](./outer-parity-20261231/highmarker88.py) | [highmarker.log](./outer-parity-20261231/highmarker.log) | 算术条件与低四次展开 |
| [BackCheck.lean](./outer-parity-20261231/BackCheck.lean) | [backchecklean.log](./outer-parity-20261231/backchecklean.log) | 局部审查及反代，6 条 |
| [quartictrace88.py](./outer-parity-20261231/quartictrace88.py) | [quartictrace.log](./outer-parity-20261231/quartictrace.log) | 四次内层的七阶展开和结果式 |
| [lineargraph88.py](./outer-parity-20261231/lineargraph88.py) | [lineargraph.log](./outer-parity-20261231/lineargraph.log) | 一次图的消元与缩放 |
| [elliptictrace88.py](./outer-parity-20261231/elliptictrace88.py) | [elliptictrace.log](./outer-parity-20261231/elliptictrace.log) | 椭圆曲线的乘法和约化 |
| [CubicGraph.lean](./outer-parity-20261231/CubicGraph.lean) | [cubicgraphlean.log](./outer-parity-20261231/cubicgraphlean.log) | 三次判别式与低次消元，8 条 |
| [residuecheck88.py](./outer-parity-20261231/residuecheck88.py) | [residuecheck.log](./outer-parity-20261231/residuecheck.log) | 留数矩阵及独立行列式 |
| [EllipticTrace.lean](./outer-parity-20261231/EllipticTrace.lean) | [elliptictracelean.log](./outer-parity-20261231/elliptictracelean.log) | 迹余项与两点插值，8 条 |
| [smallmodels88.py](./outer-parity-20261231/smallmodels88.py) | [smallmodels.log](./outer-parity-20261231/smallmodels.log) | 特殊水平、显式等号与横截性 |
| [DegreeMonoid.lean](./outer-parity-20261231/DegreeMonoid.lean) | [degreemonoidlean.log](./outer-parity-20261231/degreemonoidlean.log) | 半群封闭性和不可分解性，8 条 |
| [sevennodes88.py](./outer-parity-20261231/sevennodes88.py) | [sevennodes.log](./outer-parity-20261231/sevennodes.log) | 七条曲线的消元和良约化 |

[G5706](./outer-parity-20261231/matrixeight88.md)、[G5709](./outer-parity-20261231/residuecheck88.md) 的两种算法得到的 120 个数逐一相等，矩阵摘要均为 `ded8870af1e2452e1a73768bfd9f4e2a8ada83b34ea24756ac5c5edafdc28d85`。[make_chapters.py](./outer-parity-20261231/make_chapters.py) 和 [book.tex](./outer-parity-20261231/book.tex) 生成[中文论文](./outer-parity-20261231/book.pdf)。XeLaTeX 最终 86 页，80 章、160 小节，无空页、缺字或最终警告。抽样渲染第 1、5、12、66、78、86 页。PDF SHA-256 为 `fac8476e5a09dc515c1f0e1b6d1cc663f2a6368e2806b64cc3764e974ed89dba`。

第 10 至 80 卷历史链已有实跑。第 81 卷链在此次记账时仍在运行，已观察到第 69 卷。[previous.expected](./outer-parity-20261231/previous.expected) 是从第 87 卷两份文件预先计算的摘要，不计为本卷递归历史已完成。

## 第八十七卷的实际复算

在仓库根先运行 `python -B research/split-centers-20261231/verify.py`，再运行 `python -B research/split-centers-20261231/replay87.py`。两次退出码均为零。Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及配套 Mathlib。六份脚本逐字比对。八份 Lean 源码共 60 条局部定理，检查命名、数量、依赖列表和禁用占位。几何与级数论证仅部分覆盖。

按 UTF-8、LF 计，[整卷日志](./split-centers-20261231/verify.log) SHA-256 为 `53cb69af2c44f6ce95cca33804a0188de990044302061ad8cd8feb01d3bcb966`，[单卷日志](./split-centers-20261231/replay.log)为 `9b6126c68c58b308b22f4019f97ec556fe4a4824e95051fc25da62f740fe6a24`。

| 源码 | 输出 | 复核范围 |
|---|---|---|
| [latecenters87.py](./split-centers-20261231/latecenters87.py) | [latecenters.log](./split-centers-20261231/latecenters.log) | 第二类单根、三次迹、五元循环子集 |
| [FifthDistances.lean](./split-centers-20261231/FifthDistances.lean) | [fifthdistanceslean.log](./split-centers-20261231/fifthdistanceslean.log) | 五进距离与三列分离，8 条 |
| [FirstCharacters.lean](./split-centers-20261231/FirstCharacters.lean) | [firstcharacterslean.log](./split-centers-20261231/firstcharacterslean.log) | 第一类响应、模二十五及行数，9 条 |
| [earlycenters87.py](./split-centers-20261231/earlycenters87.py) | [earlycenters.log](./split-centers-20261231/earlycenters.log) | 第一类的初式和剩余类 |
| [WideDegrees.lean](./split-centers-20261231/WideDegrees.lean) | [widedegreeslean.log](./split-centers-20261231/widedegreeslean.log) | 最小次数、次数比较、边界消元，7 条 |
| [OuterRows.lean](./split-centers-20261231/OuterRows.lean) | [outerrowslean.log](./split-centers-20261231/outerrowslean.log) | 整数首项及干扰范围，9 条 |
| [outercells87.py](./split-centers-20261231/outercells87.py) | [outercells.log](./split-centers-20261231/outercells.log) | 小参数列表及有限行数检查 |
| [TailRows.lean](./split-centers-20261231/TailRows.lean) | [tailrowslean.log](./split-centers-20261231/tailrowslean.log) | 高区间、负半整数和投影，9 条 |
| [QuarterPair.lean](./split-centers-20261231/QuarterPair.lean) | [quarterpairlean.log](./split-centers-20261231/quarterpairlean.log) | 两行首次数同余，7 条 |
| [quartergrid87.py](./split-centers-20261231/quartergrid87.py) | [quartergrid.log](./split-centers-20261231/quartergrid.log) | 至 z=500 的必要条件及重合例 |
| [OrderDigits.lean](./split-centers-20261231/OrderDigits.lean) | [orderdigitslean.log](./split-centers-20261231/orderdigitslean.log) | 插值阶、短余数与同余，5 条 |
| [orderdigits87.py](./split-centers-20261231/orderdigits87.py) | [orderdigits.log](./split-centers-20261231/orderdigits.log) | 四个旋转结果式与相消样本 |
| [MirrorWindow.lean](./split-centers-20261231/MirrorWindow.lean) | [mirrorwindowlean.log](./split-centers-20261231/mirrorwindowlean.log) | 倒数对称、误差区间及格点，6 条 |
| [mirrorcoeff87.py](./split-centers-20261231/mirrorcoeff87.py) | [mirrorcoeff.log](./split-centers-20261231/mirrorcoeff.log) | 换元、首项导数及分圆示例 |

以 [make_chapters.py](./split-centers-20261231/make_chapters.py) 生成 80 章，[book.tex](./split-centers-20261231/book.tex) 经 XeLaTeX 编译。[论文](./split-centers-20261231/book.pdf)共 86 页，160 个小节逐一核对，没有空页或最终日志警告。封面、目录、相邻公式及末章抽样渲染。PDF 的 SHA-256 为 `08f571b5741bac152dfae59c65f717aba4d56f117f5c8132f480361045fea5fb`。

历史链已实跑至第 80 卷。第 81 卷早先一次进程句柄失效，空文件不计入。重新执行时第 18 卷缺少 python-flint，补入项目已有的 0.9.0 搜索目录后从根重跑，记账时仍在运行。[previous.expected](./split-centers-20261231/previous.expected) 是据第 86 卷既有两份日志重建的预期摘要。与本卷单独实跑分列。

## 第八十六卷的复算

仓库根运行 `python -B research/separated-heights-20261231/verify.py` 与 `python -B research/separated-heights-20261231/replay86.py`。Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 和配套 Mathlib。两次退出码为零，五个精确脚本和五份 Lean 源码中的 34 条局部定理逐项吻合。依赖输出未使用证明占位。几何和一般分类尚未整体形式化。

按 UTF-8、LF 计算，[整卷记录](./separated-heights-20261231/verify.log)的 SHA-256 为 `ec10952d78f1b9840c661da35f9ebdc57e8d550851c4d19c3dff5525acb96fd8`，[单卷重放](./separated-heights-20261231/replay.log)为 `570e23f1bafcdf2c5e11be3d652f2dea227802571157d7522e572923b1b4a5d4`。

| 源码 | 输出 | 核对内容 |
|---|---|---|
| [CriticalPieces.lean](./separated-heights-20261231/CriticalPieces.lean) | [criticalpieceslean.log](./separated-heights-20261231/criticalpieceslean.log) | 分组次数与旋转稳定子，7 条 |
| [rotations86.py](./separated-heights-20261231/rotations86.py) | [rotations.log](./separated-heights-20261231/rotations.log) | 旋转相位与低阶式 |
| [endcoeff86.py](./separated-heights-20261231/endcoeff86.py) | [endcoeff.log](./separated-heights-20261231/endcoeff.log) | 差式的末端系数 |
| [SmallIntersections.lean](./separated-heights-20261231/SmallIntersections.lean) | [smallintersectionslean.log](./separated-heights-20261231/smallintersectionslean.log) | 余长界与极小交数，8 条 |
| [cubicfamilies86.py](./separated-heights-20261231/cubicfamilies86.py) | [cubicfamilies.log](./separated-heights-20261231/cubicfamilies.log) | 三次外层的系数消去和回代 |
| [squaretrace86.py](./separated-heights-20261231/squaretrace86.py) | [squaretrace.log](./separated-heights-20261231/squaretrace.log) | 平方分解和参数恒等式 |
| [RotatedSquares.lean](./separated-heights-20261231/RotatedSquares.lean) | [rotatedsquareslean.log](./separated-heights-20261231/rotatedsquareslean.log) | 相位比较和排除条件，8 条 |
| [directfive86.py](./separated-heights-20261231/directfive86.py) | [directfive.log](./separated-heights-20261231/directfive.log) | 五次外层倍数三的独立消去 |
| [EarlyTail.lean](./separated-heights-20261231/EarlyTail.lean) | [earlytaillean.log](./separated-heights-20261231/earlytaillean.log) | 平方根尾项与误差界，6 条 |
| [ShortComplement.lean](./separated-heights-20261231/ShortComplement.lean) | [shortcomplementlean.log](./separated-heights-20261231/shortcomplementlean.log) | 互补因子与两幂检测，5 条 |

[previous.expected](./separated-heights-20261231/previous.expected)是第 10 至 85 卷默认重放的预期摘要。本次单卷重放未加 `--previous`。分段实跑已核至第 80 卷，其后须以单独的退出码和输出为准。

[中文论文](./separated-heights-20261231/book.pdf)由 [make_chapters.py](./separated-heights-20261231/make_chapters.py) 生成分章后以 XeLaTeX 编译。统一标题后再编译两遍，终遍无警告、缺字、空页或溢出。共 86 页、80 章，逐页核对 160 节。排版中抽查第 1、4、43、64、76、83、86 页，统一标题后再查第 1、5 页。PDF 的 SHA-256 为 `323a5f2289e1206beccd388f61977dc9ba1e8db43fa03b3f161fac9b6f609bb5`。

## 第 10–80 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/ramification-traces-20261230/replay80.py --previous`，进程以零退出。[实际输出](./outer-cycles-20261230/previous.log)与[下一卷所需的预期文本](./outer-cycles-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `5f88dba0190765224efadd508085a98b59424f9d1c41f83afd3805710e280fce`。另核对输出中各文件的摘要。仅计默认历史链，未另行运行可选穷举。

## 第八十五卷的复算

在仓库根用 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 与配套 Mathlib，执行 `python -B research/extra-meridians-20261231/verify.py` 和 `python -B research/extra-meridians-20261231/replay85.py`。两次退出码均为零。六个精确脚本和三份 Lean 源码的十九条局部定理逐项输出吻合。另查证明占位和公理清单，几何证明尚未整体形式化。

按 UTF-8、LF 计算，[整卷输出](./extra-meridians-20261231/verify.log)的 SHA-256 为 `332cc097c7f39e7b9ee1e2c7949607c671a3fbb7a1bb61124a74ce3f5887f151`，[单卷重放](./extra-meridians-20261231/replay.log)为 `8b8ab7f1148fd68c59b6f6ca0cca285e7a4459695a13e13fe2bb3b360f2d211d`。

| 源码 | 输出 | 核对内容 |
|---|---|---|
| [CableCenters.lean](./extra-meridians-20261231/CableCenters.lean) | [cablecenterslean.log](./extra-meridians-20261231/cablecenterslean.log) | 子群中心、外围方向及斜率，6 条 |
| [arms85.py](./extra-meridians-20261231/arms85.py) | [arms.log](./extra-meridians-20261231/arms.log) | 三臂及偶数路径的特征多项式 |
| [eliminate85.py](./extra-meridians-20261231/eliminate85.py) | [eliminate.log](./extra-meridians-20261231/eliminate.log) | 三次投影两组系数和退化主元 |
| [models85.py](./extra-meridians-20261231/models85.py) | [models.log](./extra-meridians-20261231/models.log) | 两模型的本原参数与临界点 |
| [height85.py](./extra-meridians-20261231/height85.py) | [height.log](./extra-meridians-20261231/height.log) | 勒让德、平方根、固定网格反例 |
| [HeightRoots.lean](./extra-meridians-20261231/HeightRoots.lean) | [heightrootslean.log](./extra-meridians-20261231/heightrootslean.log) | 半波计数、反射比较及单调式，6 条 |
| [lowthird85.py](./extra-meridians-20261231/lowthird85.py) | [lowthird.log](./extra-meridians-20261231/lowthird.log) | 第三曲线消元和重合点 |
| [phasecount85.py](./extra-meridians-20261231/phasecount85.py) | [phasecount.log](./extra-meridians-20261231/phasecount.log) | 人工有理支撑的换根计数 |
| [PrefixLevels.lean](./extra-meridians-20261231/PrefixLevels.lean) | [prefixlevelslean.log](./extra-meridians-20261231/prefixlevelslean.log) | 截断分层和负幂修正，7 条 |

[previous.expected](./extra-meridians-20261231/previous.expected)为第 10–84 卷预期摘要。本次单卷重放未加 `--previous`。分段实跑另记，已核实第 10–79 卷默认链。

[中文论文](./extra-meridians-20261231/book.pdf)从 Markdown 分章生成。将第七十章首段的顶点改为行间公式后再用 XeLaTeX 编译两遍，终遍无警告、缺字、空页或溢出。共 86 页、80 章，逐页核对 160 节，抽查第 1、5、31、49、62、66、75、78、86 页。PDF 的 SHA-256 为 `ef5e9325e240ae3bdf278420215b8a796ec3ddd87494783166220bf8ef9c8649`。

## 第八十四卷的复算

在仓库根启用断言，沿用 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及配套 Mathlib，执行 `python -B research/translated-contacts-20261231/verify.py` 和 `python -B research/translated-contacts-20261231/replay84.py`。两进程均以零退出，四个精确脚本和七份 Lean 文件的 68 条局部定理逐项输出匹配，另核对证明占位和打印的公理清单。几何与全覆盖推导未整体形式化。

按 UTF-8、LF 计，[整卷输出](./translated-contacts-20261231/verify.log)的 SHA-256 为 `444834806d2029704c68abda3db6e10ee03264acd4a1d903427c2d26614c6769`，[单卷重放](./translated-contacts-20261231/replay.log)为 `ed8d1b354c9c41337b970f2a3c788fbbf1e5a910adf155bf2c79cf6f14ad8907`。

| 源文件 | 输出 | 核对项目 |
|---|---|---|
| [shifts84.py](./translated-contacts-20261231/shifts84.py) | [shifts.log](./translated-contacts-20261231/shifts.log) | 互素指数、判别式与常值分量 |
| [FibreContact.lean](./translated-contacts-20261231/FibreContact.lean) | [fibrecontactlean.log](./translated-contacts-20261231/fibrecontactlean.log) | 分歧求和及损失下界，10 条 |
| [polar84.py](./translated-contacts-20261231/polar84.py) | [polar.log](./translated-contacts-20261231/polar.log) | 40 个奇次数、重极曲线和有限极限 |
| [PolarPairs.lean](./translated-contacts-20261231/PolarPairs.lean) | [polarpairslean.log](./translated-contacts-20261231/polarpairslean.log) | 极阶、局部长度及结点等号，11 条 |
| [SheetCuts.lean](./translated-contacts-20261231/SheetCuts.lean) | [sheetcutslean.log](./translated-contacts-20261231/sheetcutslean.log) | 闭路奇偶式、森林和割集，10 条 |
| [IntersectionTree.lean](./translated-contacts-20261231/IntersectionTree.lean) | [intersectiontreelean.log](./translated-contacts-20261231/intersectiontreelean.log) | 剪切递推与二次型，9 条 |
| [ResidualSheets.lean](./translated-contacts-20261231/ResidualSheets.lean) | [residualsheetslean.log](./translated-contacts-20261231/residualsheetslean.log) | 余片集与按树归纳，7 条 |
| [CubicCover.lean](./translated-contacts-20261231/CubicCover.lean) | [cubiccoverlean.log](./translated-contacts-20261231/cubiccoverlean.log) | 四次式、判别式及块数预算，11 条 |
| [FourBlocks.lean](./translated-contacts-20261231/FourBlocks.lean) | [fourblockslean.log](./translated-contacts-20261231/fourblockslean.log) | 共轭搬运、局部换序与轨道，10 条 |
| [grids84.py](./translated-contacts-20261231/grids84.py) | [grids.log](./translated-contacts-20261231/grids.log) | 四组片的有限枚举和 64 个循环模型 |
| [cubic84.py](./translated-contacts-20261231/cubic84.py) | [cubic.log](./translated-contacts-20261231/cubic.log) | 代数消元、参数、行列式和次数抵消 |

[previous.expected](./translated-contacts-20261231/previous.expected)为第 10–83 卷预期输出。此次单卷重放未加 `--previous`，分段实测记录另列。第 10–79 卷默认链本次已实际完成。

[中文论文](./translated-contacts-20261231/book.pdf)按原稿生成后用 XeLaTeX 编译。修订一处段落断行后重编两遍，终遍无警告、缺字、空页或溢出。共 86 页、80 章，逐页核对 160 节，抽查第 1、5、6、58、69、73、78、86 页。PDF 的 SHA-256 为 `e808e8c71b20fffe5578072ab7c5b996fdf3597149809663e18ae16fff29c756`。

## 第 10–79 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/shift-relations-20261230/replay79.py --previous`，进程以零退出。[实际输出](./ramification-traces-20261230/previous.log)与[下一卷所需的预期文本](./ramification-traces-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `9cdcf51890347bbdcc2d8e5871043cc806bc271826b8ba8a8de4052eeee7df31`。另核对输出中各文件的摘要。本次只计默认历史链，未另行运行可选穷举。

## 第八十三卷的复算

在仓库根启用断言，沿用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 与配套 Mathlib。执行 `python -B research/branch-moments-20261231/verify.py` 与 `python -B research/branch-moments-20261231/replay83.py`，均以零退出。七份精确程序和七份 Lean 文件的 81 条局部定理输出匹配。脚本检查占位与公理清单，未机器化整个几何推导。

按 UTF-8、LF 计，[整卷验证](./branch-moments-20261231/verify.log)的 SHA-256 为 `4d8b8bc7ffb14465bc4b405e0a224f5cf518984211c9dc76b6d9577c81376b2c`，[单卷重放](./branch-moments-20261231/replay.log)为 `27d948c08dad796ac12379e7149f392fc65e15127e721861cd61b4bea1b09154`。

| 源文件 | 记录 | 核验范围 |
|---|---|---|
| [shapes83.py](./branch-moments-20261231/shapes83.py) | [shapes.log](./branch-moments-20261231/shapes.log) | 701 组首根多项式的有限域因子次数交集 |
| [SlopeDefect.lean](./branch-moments-20261231/SlopeDefect.lean) | [slopedefectlean.log](./branch-moments-20261231/slopedefectlean.log) | 斜率代数与次数比较，9 条 |
| [TraceCompose.lean](./branch-moments-20261231/TraceCompose.lean) | [tracecomposelean.log](./branch-moments-20261231/tracecomposelean.log) | 半整数幂与复合多项式，14 条 |
| [frobenius83.py](./branch-moments-20261231/frobenius83.py) | [frobenius.log](./branch-moments-20261231/frobenius.log) | 603 组 Frobenius 约束 |
| [jets83.py](./branch-moments-20261231/jets83.py) | [jets.log](./branch-moments-20261231/jets.log) | 首根商环中的导数与秩 |
| [integrals83.py](./branch-moments-20261231/integrals83.py) | [integrals.log](./branch-moments-20261231/integrals.log) | 另一组有理原函数恒等式 |
| [TwoGaps.lean](./branch-moments-20261231/TwoGaps.lean) | [twogapslean.log](./branch-moments-20261231/twogapslean.log) | 互补支集和指数空缺，12 条 |
| [twogap83.py](./branch-moments-20261231/twogap83.py) | [twogap.log](./branch-moments-20261231/twogap.log) | 198 组参数的支集传播 |
| [SquareTail.lean](./branch-moments-20261231/SquareTail.lean) | [squaretaillean.log](./branch-moments-20261231/squaretaillean.log) | 平方根截断与尾项，13 条 |
| [BoundedWeights.lean](./branch-moments-20261231/BoundedWeights.lean) | [boundedweightslean.log](./branch-moments-20261231/boundedweightslean.log) | 有界支权重的插值，12 条 |
| [tiny83.py](./branch-moments-20261231/tiny83.py) | [tiny.log](./branch-moments-20261231/tiny.log) | 三组低次数的独立模幂证书 |
| [direction83.py](./branch-moments-20261231/direction83.py) | [direction.log](./branch-moments-20261231/direction.log) | 4924 组参数的逐权三套整基 |
| [OrdinaryIndex.lean](./branch-moments-20261231/OrdinaryIndex.lean) | [ordinaryindexlean.log](./branch-moments-20261231/ordinaryindexlean.log) | 对偶整值测试和逐权长度递推，13 条 |
| [ResidualCount.lean](./branch-moments-20261231/ResidualCount.lean) | [residualcountlean.log](./branch-moments-20261231/residualcountlean.log) | 多轴求和和逐点原像数，8 条 |

[previous.expected](./branch-moments-20261231/previous.expected)对应第 10–82 卷的默认输出，本次单卷重放未加 `--previous`。第 10–78 卷的历史链已有独立实测，其后分段进度另记。

[中文论文](./branch-moments-20261231/book.pdf)以 XeLaTeX 编译三遍，末两遍页数相同。终遍无警告、缺字和空页，核对了 86 页、80 章、160 节的位置并抽查第 1、4、59、70、79、86 页。PDF SHA-256 为 `2b80a28be0c2242cc21828941e6121a0af33d6e25b1c1229b6768464b0c5b693`。

## 第 10–78 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/sparse-root-scales-20261230/replay78.py --previous`，进程以零退出。[实际输出](./shift-relations-20261230/previous.log)与[下一卷所需的预期文本](./shift-relations-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `aa32354b47cb3bba2c06db53178236f8fc023eab49b87a0b2c31ca787c9d13d9`。另核对输出中各文件的摘要。仅计默认历史链，未另行运行可选穷举。

## 第八十二卷的复算

在仓库根启用断言，使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 和配套 Mathlib。执行 `python -B research/quartic-descent-20261231/verify.py` 及 `python -B research/quartic-descent-20261231/replay82.py`，均以零退出。七份精确计算程序及九份 Lean 文件共 92 条局部定理的输出匹配，检查占位与公理依赖。整卷的手写推导和从多项式到所有矩阵元的转换仍需复核。

按 UTF-8 和 LF 计，[整卷验证](./quartic-descent-20261231/verify.log)的 SHA-256 为 `dd2949040520ce468e18a3ff81bd7e18d872e7922e560e691047bf064a6434e8`，[单卷重放](./quartic-descent-20261231/replay.log)的 SHA-256 为 `eef8f8bfe70dfaec44400d80e561ea8a38915844a78ca2c7dd5d8e462741f0c6`。

| 源文件 | 输出 | 检查范围 |
|---|---|---|
| [rankpoly82.py](./quartic-descent-20261231/rankpoly82.py) | [rankpoly.log](./quartic-descent-20261231/rankpoly.log) | 首行、次数和线性消元 |
| [resultants82.py](./quartic-descent-20261231/resultants82.py) | [resultants.log](./quartic-descent-20261231/resultants.log) | 中心三、四次的结果式 |
| [LeadingQuartic.lean](./quartic-descent-20261231/LeadingQuartic.lean) | [leadingquarticlean.log](./quartic-descent-20261231/leadingquarticlean.log) | 四次首系数约束，8 条 |
| [SpecializeResult.lean](./quartic-descent-20261231/SpecializeResult.lean) | [specializelean.log](./quartic-descent-20261231/specializelean.log) | 专化结果式的次数，4 条 |
| [DetectedMinor.lean](./quartic-descent-20261231/DetectedMinor.lean) | [detectedminorlean.log](./quartic-descent-20261231/detectedminorlean.log) | 非零子式及特征零提升，8 条 |
| [products82.py](./quartic-descent-20261231/products82.py) | [products.log](./quartic-descent-20261231/products.log) | 带权乘积矩阵和满列秩 |
| [seventh82.py](./quartic-descent-20261231/seventh82.py) | [seventh.log](./quartic-descent-20261231/seventh.log) | 中心七次的消元 |
| [CoupledTop.lean](./quartic-descent-20261231/CoupledTop.lean) | [coupledtopl.log](./quartic-descent-20261231/coupledtopl.log) | 耦合系数与取值，9 条 |
| [PolynomialPair.lean](./quartic-descent-20261231/PolynomialPair.lean) | [polynomialpairlean.log](./quartic-descent-20261231/polynomialpairlean.log) | 一元参数和二元映射，25 条 |
| [RankWindow.lean](./quartic-descent-20261231/RankWindow.lean) | [rankwindowlean.log](./quartic-descent-20261231/rankwindowlean.log) | 线性截断的秩和核，17 条 |
| [octave82.py](./quartic-descent-20261231/octave82.py) | [octave.log](./quartic-descent-20261231/octave.log) | 八次首系数的五组解 |
| [octsmall82.py](./quartic-descent-20261231/octsmall82.py) | [octsmall.log](./quartic-descent-20261231/octsmall.log) | 八次首系数的小次数矩阵 |
| [OctaveTop.lean](./quartic-descent-20261231/OctaveTop.lean) | [octavetoplean.log](./quartic-descent-20261231/octavetoplean.log) | 八次首行及标量化，7 条 |
| [octseven82.py](./quartic-descent-20261231/octseven82.py) | [octseven.log](./quartic-descent-20261231/octseven.log) | 八次首系数与中心七次 |
| [LinearReduction.lean](./quartic-descent-20261231/LinearReduction.lean) | [linearreductionlean.log](./quartic-descent-20261231/linearreductionlean.log) | 消去投影及还原，5 条 |
| [FourOrders.lean](./quartic-descent-20261231/FourOrders.lean) | [fourorderslean.log](./quartic-descent-20261231/fourorderslean.log) | 四个阶数余类分离，9 条 |

另实测 `products82.py --full-eight` 和 `products82.py --diagnostics`，见[fulleight.log](./quartic-descent-20261231/fulleight.log)及[rankdiagnostics.log](./quartic-descent-20261231/rankdiagnostics.log)。这两项不计入默认链。[previous.expected](./quartic-descent-20261231/previous.expected)对应第 10–81 卷的默认输出，本卷单卷实测未加 `--previous`，历史分段进度单独记录。

[中文论文](./quartic-descent-20261231/book.pdf)用 XeLaTeX 编译三遍，末两遍页数稳定，终遍无警告、缺字或空页。核对 86 页、80 章、160 节的位置，抽看第 1、2、43、70、84、85、86 页。PDF SHA-256 为 `62e837510fdf09830b5e09c1a0d48ce17333776cf2589c64d48b8cb6982aaca5`。

## 第 10–77 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/adjacent-coefficients-20261230/replay77.py --previous`，进程以零退出。[实际输出](./sparse-root-scales-20261230/previous.log)与[下一卷所需的预期文本](./sparse-root-scales-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `ba071775353f7158a05c37d9658111fe6d770fccba9d8d62d1e74be71e7cc336`。另核对输出中各文件的摘要。仅默认历史链，未另行运行可选穷举。

## 第八十一卷的复算

在仓库根用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 和配套 Mathlib，启用断言执行 `python -B research/outer-cycles-20261230/verify.py` 和 `python -B research/outer-cycles-20261230/replay81.py`。两次均以零退出。七份精确计算程序、六份 Lean 文件合计 69 条局部定理的输出逐项匹配，检查证明占位和公理依赖。几何与形式级数证明仍须复核。

按 UTF-8 和 LF 计，[整卷验证](./outer-cycles-20261230/verify.log)的 SHA-256 为 `83ce09d0d2cbfa0d5520f5c2095d4d612e9ca1851bfb042e86fcfe66624be6b3`，[单卷重放](./outer-cycles-20261230/replay.log)的 SHA-256 为 `af0bb87a5da3f2c3da226d912b9f7a1fd5817d15f2059c1e614a8df381e2ec4a`。

| 源文件 | 输出 | 检查范围 |
|---|---|---|
| [JetLength.lean](./outer-cycles-20261230/JetLength.lean) | [jetlengthlean.log](./outer-cycles-20261230/jetlengthlean.log) | 判别式的整数修正，14 条 |
| [jetfamily81.py](./outer-cycles-20261230/jetfamily81.py) | [jetfamily.log](./outer-cycles-20261230/jetfamily.log) | 尖点厚轴与普通像环 |
| [height81.py](./outer-cycles-20261230/height81.py) | [height.log](./outer-cycles-20261230/height.log) | 投影交长及额外接触 |
| [HeightCount.lean](./outer-cycles-20261230/HeightCount.lean) | [heightcountlean.log](./outer-cycles-20261230/heightcountlean.log) | 计数与局部不等式，17 条 |
| [OddObstruction.lean](./outer-cycles-20261230/OddObstruction.lean) | [oddobstructionlean.log](./outer-cycles-20261230/oddobstructionlean.log) | 反射式的多项式下降，6 条 |
| [CycleRange.lean](./outer-cycles-20261230/CycleRange.lean) | [cyclerangelean.log](./outer-cycles-20261230/cyclerangelean.log) | 外侧迹的次数及误差，14 条 |
| [cyclemask81.py](./outer-cycles-20261230/cyclemask81.py) | [cyclemask.log](./outer-cycles-20261230/cyclemask.log) | 最小周期和幂和 |
| [phasejet81.py](./outer-cycles-20261230/phasejet81.py) | [phasejet.log](./outer-cycles-20261230/phasejet.log) | 逐根提升与参数导数 |
| [quarticcell81.py](./outer-cycles-20261230/quarticcell81.py) | [quarticcell.log](./outer-cycles-20261230/quarticcell.log) | 平移与整数恒等式 |
| [QuarticCell.lean](./outer-cycles-20261230/QuarticCell.lean) | [quarticcelllean.log](./outer-cycles-20261230/quarticcelllean.log) | 缩放和两种矛盾，5 条 |
| [unshift81.py](./outer-cycles-20261230/unshift81.py) | [unshift.log](./outer-cycles-20261230/unshift.log) | 原始行列式与一次项整除 |
| [ShortGap.lean](./outer-cycles-20261230/ShortGap.lean) | [shortgaplean.log](./outer-cycles-20261230/shortgaplean.log) | 较小次数区间及两行消元，13 条 |
| [shortgap81.py](./outer-cycles-20261230/shortgap81.py) | [shortgap.log](./outer-cycles-20261230/shortgap.log) | 支集与边界比较 |

[中文论文](./outer-cycles-20261230/book.pdf)用 XeLaTeX 编译。将[G5115](./outer-cycles-20261230/unionheight81.md)的一行过宽公式分成两行后再编译三遍。终遍无警告、缺字或空页。核对 86 页、80 章、160 节的位置，抽看十二页。PDF SHA-256 为 `4f0e39427157c331c1f7c32b68008929a025028d95ba30bf245e5804e741175f`。

[previous.expected](./outer-cycles-20261230/previous.expected)对应第 10–80 卷默认链。本卷单独重放未加 `--previous`，各段历史实测独立记录。

## 第 10–76 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/odd-obstructions-20261230/replay76.py --previous`，进程以零退出。[实际输出](./adjacent-coefficients-20261230/previous.log)与[下一卷所需的预期文本](./adjacent-coefficients-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `ff3613a9f3aad5772a07d5768ef662d85e4ac97bc7bfa0402575e1f0f2b0c199`。另核对输出中各文件的摘要。仅默认历史链，未另行运行可选穷举。

## 第八十卷的复算

在仓库根用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 与配套 Mathlib，启用断言执行 `python -B research/ramification-traces-20261230/verify.py` 和 `python -B research/ramification-traces-20261230/replay80.py`。两次均以零退出，六份精确程序和六份 Lean 文件合计 59 条命题的输出与记录一致。几何证明的边界见[G5087](./ramification-traces-20261230/auditnext80.md)。

按 UTF-8 和 LF 计，[整卷验证](./ramification-traces-20261230/verify.log)的 SHA-256 为 `e692b00e50b197eda264a7ca29ccb9ef32c1edb72d4b07c71bc627999e1006e0`，[单卷重放](./ramification-traces-20261230/replay.log)的 SHA-256 为 `1e076fb1768cdcd3d36b34751339bedfcdb7b21a02d1bcc5e1aa00f16e3d51ba`。

| 源文件 | 输出 | 检查范围 |
|---|---|---|
| [JointLoss.lean](./ramification-traces-20261230/JointLoss.lean) | [jointlosslean.log](./ramification-traces-20261230/jointlosslean.log) | 混合项估计，7 条 |
| [labeltest80.py](./ramification-traces-20261230/labeltest80.py) | [labeltest.log](./ramification-traces-20261230/labeltest.log) | 标号递推与样本 |
| [ContactIndex.lean](./ramification-traces-20261230/ContactIndex.lean) | [contactindexlean.log](./ramification-traces-20261230/contactindexlean.log) | 交数比较及奇偶，11 条 |
| [contact80.py](./ramification-traces-20261230/contact80.py) | [contact.log](./ramification-traces-20261230/contact.log) | 换底的分段公式 |
| [AxialSign.lean](./ramification-traces-20261230/AxialSign.lean) | [axialsignlean.log](./ramification-traces-20261230/axialsignlean.log) | 自参数与轴的符号，7 条 |
| [axial80.py](./ramification-traces-20261230/axial80.py) | [axial.log](./ramification-traces-20261230/axial.log) | 商点和置换符号样本 |
| [Coincidence.lean](./ramification-traces-20261230/Coincidence.lean) | [coincidencelean.log](./ramification-traces-20261230/coincidencelean.log) | 同像参数计数与不等式，13 条 |
| [wronskian80.py](./ramification-traces-20261230/wronskian80.py) | [wronskian.log](./ramification-traces-20261230/wronskian.log) | 共轭微分与消失阶 |
| [evenpoints80.py](./ramification-traces-20261230/evenpoints80.py) | [evenpoints.log](./ramification-traces-20261230/evenpoints.log) | 三个尺度的方程和次数 |
| [EvenFibers.lean](./ramification-traces-20261230/EvenFibers.lean) | [evenfiberslean.log](./ramification-traces-20261230/evenfiberslean.log) | 无穷点、分歧及导子计数，10 条 |
| [OuterFactor.lean](./ramification-traces-20261230/OuterFactor.lean) | [outerfactorlean.log](./ramification-traces-20261230/outerfactorlean.log) | 迹、范数和重数中的局部推断，11 条 |
| [outercheck80.py](./ramification-traces-20261230/outercheck80.py) | [outercheck.log](./ramification-traces-20261230/outercheck.log) | 负次系数矩阵的秩 |

[中文论文](./ramification-traces-20261230/book.pdf)由 XeLaTeX 三遍编译，终遍无警告、缺字或空页。核对 86 页、80 章和 160 节的位置，并抽看十二页。PDF SHA-256 为 `b26b7f24787f624fa20f371ca7905af443a6c2f400c80184d8bc1f7a3a3bb43d`。

[previous.expected](./ramification-traces-20261230/previous.expected)对应第 10–79 卷默认链。上述单卷重放未加 `--previous`，各段历史实测独立记录。

## 第七十九卷的复算

在仓库根用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 与配套 Mathlib，开启断言运行 `python -B research/shift-relations-20261230/verify.py` 及 `python -B research/shift-relations-20261230/replay79.py`。二者以零退出，六份精确脚本和七份 Lean 文件共 71 条命题与记录一致。局部验证的边界见[G5005](./shift-relations-20261230/checkingtrace79.md)、[G5006](./shift-relations-20261230/auditpoints79.md)。

按 UTF-8、LF 计，[整卷复算](./shift-relations-20261230/verify.log)的 SHA-256 为 `561151892d8848edf6660f4209822a97c1fe66c4d01369e1aaff3fee48aa3024`，[单卷重放](./shift-relations-20261230/replay.log)的 SHA-256 为 `94f6d54c5c411a6b9be30c3878ac48166cd731a51f1d957bc4c1ac75c5c0dcb8`。

| 源文件 | 输出 | 检查范围 |
|---|---|---|
| [LogGap.lean](./shift-relations-20261230/LogGap.lean) | [loggaplean.log](./shift-relations-20261230/loggaplean.log) | 实根间距与变号中的不等式，15 条 |
| [rootpairs79.py](./shift-relations-20261230/rootpairs79.py) | [rootpairs.log](./shift-relations-20261230/rootpairs.log) | 根与相邻平移的样本 |
| [momentcheck79.py](./shift-relations-20261230/momentcheck79.py) | [momentcheck.log](./shift-relations-20261230/momentcheck.log) | 标号展开与低阶矩 |
| [CentralBounds.lean](./shift-relations-20261230/CentralBounds.lean) | [centralboundslean.log](./shift-relations-20261230/centralboundslean.log) | 归一化递推的上下界，15 条 |
| [LeadingRange.lean](./shift-relations-20261230/LeadingRange.lean) | [leadingrangelean.log](./shift-relations-20261230/leadingrangelean.log) | 系数界的归纳闭合，5 条 |
| [second79.py](./shift-relations-20261230/second79.py) | [second.log](./shift-relations-20261230/second.log) | 二阶系数及重合条件 |
| [CriticalDegree.lean](./shift-relations-20261230/CriticalDegree.lean) | [criticaldegreelean.log](./shift-relations-20261230/criticaldegreelean.log) | 次数比较，6 条 |
| [QuadraticCut.lean](./shift-relations-20261230/QuadraticCut.lean) | [quadraticcutlean.log](./shift-relations-20261230/quadraticcutlean.log) | 两类平衡与参数限制，10 条 |
| [vertical79.py](./shift-relations-20261230/vertical79.py) | [vertical.log](./shift-relations-20261230/vertical.log) | 竖直偏导与首项 |
| [OddCritical.lean](./shift-relations-20261230/OddCritical.lean) | [oddcriticallean.log](./shift-relations-20261230/oddcriticallean.log) | 临界参数奇次项，8 条 |
| [oddjet79.py](./shift-relations-20261230/oddjet79.py) | [oddjet.log](./shift-relations-20261230/oddjet.log) | 有理局部模型及次数 |
| [CompanionTerms.lean](./shift-relations-20261230/CompanionTerms.lean) | [companiontermslean.log](./shift-relations-20261230/companiontermslean.log) | 近支修正、迹的系数和 Newton 递推，12 条 |
| [trace79.py](./shift-relations-20261230/trace79.py) | [trace.log](./shift-relations-20261230/trace.log) | 最高权投影与精确余式 |

[中文论文](./shift-relations-20261230/book.pdf)经 XeLaTeX 三次编译，最后一遍无警告、缺字或空页。核对 86 页、80 章、160 节的位置并抽看九页。PDF SHA-256 为 `81e0b085cece129cd3b3f2935f800f79b5ad158977fdc3cd84daa77f1de806f1`。

[previous.expected](./shift-relations-20261230/previous.expected)对应第 10–78 卷默认链，单卷重放未加 `--previous`。历史实测已保存至第 75 卷，第 10–76 卷单独运行。

## 第 10–75 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/residual-poles-20261230/replay75.py --previous`，进程以零退出。[实际输出](./odd-obstructions-20261230/previous.log)与[下一卷所需的预期文本](./odd-obstructions-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `d187c0028c29ff13d3125ee1592c9bdd150f2ee680ae78bd07626777eecea416`。另核对输出中各文件的摘要。仅运行默认历史链，未另行运行可选穷举。

## 第七十八卷的复算

使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 与配套 Mathlib。在仓库根启用断言，执行 `python -B research/sparse-root-scales-20261230/verify.py` 和 `python -B research/sparse-root-scales-20261230/replay78.py`，均以零退出。六份计算与四份 Lean 文件的 39 条命题逐条与记录相符。Lean 只核验表中列出的局部结论，未形式化整条极限推导。

按 UTF-8、LF 计算，[整卷复算](./sparse-root-scales-20261230/verify.log)的 SHA-256 为 `38bea5ba9689fd6753da0d17f09fd9651bc975196526a1da827dcd382003046e`，[单卷重放](./sparse-root-scales-20261230/replay.log)的 SHA-256 为 `6e02d2f11e1280756d1c67822525b2b46c6d21287768b15bb5eb2144266cc0bb`。

| 源文件 | 输出 | 检查范围 |
|---|---|---|
| [InverseFourth.lean](./sparse-root-scales-20261230/InverseFourth.lean) | [inversefourthlean.log](./sparse-root-scales-20261230/inversefourthlean.log) | 逆微分算子的多项式解和非平方性，7 条 |
| [inverse78.py](./sparse-root-scales-20261230/inverse78.py) | [inverse.log](./sparse-root-scales-20261230/inverse.log) | 两种求逆及重根 |
| [CollisionWeights.lean](./sparse-root-scales-20261230/CollisionWeights.lean) | [collisionweightslean.log](./sparse-root-scales-20261230/collisionweightslean.log) | 有限解集与整数权，4 条 |
| [shared78.py](./sparse-root-scales-20261230/shared78.py) | [shared.log](./sparse-root-scales-20261230/shared.log) | 两类结果式系数 |
| [phase78.py](./sparse-root-scales-20261230/phase78.py) | [phase.log](./sparse-root-scales-20261230/phase.log) | 隔离根和相位界 |
| [NegativeAxis.lean](./sparse-root-scales-20261230/NegativeAxis.lean) | [negativeaxislean.log](./sparse-root-scales-20261230/negativeaxislean.log) | 负实根与上升阶乘，23 条 |
| [ShiftAngle.lean](./sparse-root-scales-20261230/ShiftAngle.lean) | [shiftanglelean.log](./sparse-root-scales-20261230/shiftanglelean.log) | 加权角差及复指数，5 条 |
| [boxangle78.py](./sparse-root-scales-20261230/boxangle78.py) | [boxangle.log](./sparse-root-scales-20261230/boxangle.log) | 有理区间独立核对 |
| [divisor78.py](./sparse-root-scales-20261230/divisor78.py) | [divisor.log](./sparse-root-scales-20261230/divisor.log) | 十二维矩阵及插值 |
| [linear78.py](./sparse-root-scales-20261230/linear78.py) | [linear.log](./sparse-root-scales-20261230/linear.log) | 一次和二次因子余式 |

另行执行 `python -B research/sparse-root-scales-20261230/divisor78.py --nested`，[嵌套结果式](./sparse-root-scales-20261230/nested.log)与乘法行列式相符。[论文](./sparse-root-scales-20261230/book.pdf)经 XeLaTeX 编译三遍，86 页、80 章、160 小节，逐页核对章节位置，抽看八页。末遍无编译警告、缺字和空页，PDF SHA-256 为 `7f82679c1a507fdf5d9a4df1e57fa38bca71f42eead72cd33945184750ac6482`。

[previous.expected](./sparse-root-scales-20261230/previous.expected)对应第 10–77 卷默认链。本次单卷重放未加 `--previous`。全链独立实测已保存至第 74 卷，第 10–75 卷另行运行。

## 第 10–74 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/punctured-graphs-20261230/replay74.py --previous`，进程以零退出。[实际输出](./residual-poles-20261230/previous.log)与[下一卷所需的预期文本](./residual-poles-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `69dcf4f3c699f100f1540dc56a1eb8d5a8c3e17fc3889662196cc162b23731fa`。另核对输出中各文件的摘要。本次只运行默认链，未追加可选长测。

## 第七十七卷 · 整卷实测与单卷重放

使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 与配套 Mathlib。仓库根启用断言，运行 `python -B research/adjacent-coefficients-20261230/verify.py` 和 `python -B research/adjacent-coefficients-20261230/replay77.py`，均以零退出。六份精确计算、六份 Lean 文件合计 84 条形式命题输出逐字一致。逐条核对定理名及公理清单，识别含撇号的定理名。

按 UTF-8、LF 计算，[整卷核验](./adjacent-coefficients-20261230/verify.log)的 SHA-256 为 `fd7f1c3543898ffca1c3951933bc72171fbbd260efc5ce3b741403d33e212097`，[单卷重放](./adjacent-coefficients-20261230/replay.log)的 SHA-256 为 `8f496cc8d8718fc28a56e43ded76d565bbc7b28208b1459bc853043b90d3735d`。

| 源文件 | 输出 | 复核范围 |
|---|---|---|
| [neighbor77.py](./adjacent-coefficients-20261230/neighbor77.py) | [neighbor.log](./adjacent-coefficients-20261230/neighbor.log) | 相邻三项有限域两张图 |
| [PlaneCriterion.lean](./adjacent-coefficients-20261230/PlaneCriterion.lean) | [planecriterionlean.log](./adjacent-coefficients-20261230/planecriterionlean.log) | 整平面条件反例定理及其引理，23 条 |
| [reciprocal77.py](./adjacent-coefficients-20261230/reciprocal77.py) | [reciprocal.log](./adjacent-coefficients-20261230/reciprocal.log) | 有理换元与参数曲线 |
| [QuadraticChart.lean](./adjacent-coefficients-20261230/QuadraticChart.lean) | [quadraticchartlean.log](./adjacent-coefficients-20261230/quadraticchartlean.log) | 二次坐标和有理次数，13 条 |
| [sixth77.py](./adjacent-coefficients-20261230/sixth77.py) | [sixth.log](./adjacent-coefficients-20261230/sixth.log) | 六次首系数的有理矩阵 |
| [sixthdual77.py](./adjacent-coefficients-20261230/sixthdual77.py) | [sixthdual.log](./adjacent-coefficients-20261230/sixthdual.log) | 余式矩阵与二次域回代 |
| [SixthCase.lean](./adjacent-coefficients-20261230/SixthCase.lean) | [sixthcaselean.log](./adjacent-coefficients-20261230/sixthcaselean.log) | 六次情形的局部恒等式，8 条 |
| [PositiveMoments.lean](./adjacent-coefficients-20261230/PositiveMoments.lean) | [positivemomentslean.log](./adjacent-coefficients-20261230/positivemomentslean.log) | 任意平移正定性及短递推，22 条 |
| [CutoffLimit.lean](./adjacent-coefficients-20261230/CutoffLimit.lean) | [cutofflimitlean.log](./adjacent-coefficients-20261230/cutofflimitlean.log) | 截断代数、四次式和奇偶性，8 条 |
| [cutoff77.py](./adjacent-coefficients-20261230/cutoff77.py) | [cutoff.log](./adjacent-coefficients-20261230/cutoff.log) | 两套行方程与有限秩 |
| [ShortDrop.lean](./adjacent-coefficients-20261230/ShortDrop.lean) | [shortdroplean.log](./adjacent-coefficients-20261230/shortdroplean.log) | 短段展开、碰撞和曲率，10 条 |
| [shortdrop77.py](./adjacent-coefficients-20261230/shortdrop77.py) | [shortdrop.log](./adjacent-coefficients-20261230/shortdrop.log) | 形式三阶项和 7626 个列恒等式 |

[论文](./adjacent-coefficients-20261230/book.pdf)用 XeLaTeX 编译三遍，共 86 页。80 章、160 小节逐页核对位置并抽看七页。末遍无排版警告、缺字或空白页。PDF SHA-256 为 `a63d8a63e246dd6c9f5cd1f1b842813b973d81948a2c609f3087ba364fbb9207`。

[previous.expected](./adjacent-coefficients-20261230/previous.expected)为第 10–76 卷默认历史链的预期文本，单卷重放未用 `--previous`。已保存的实测历史链到第 73 卷，第 10–74 卷另行运行。默认链不包含另列的可选长测。

## 第 10–73 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/digit-edges-20261230/replay73.py --previous`，进程以零退出。[实际输出](./punctured-graphs-20261230/previous.log)与[下一卷所需的预期文本](./punctured-graphs-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `6db1af073ae0b13b9c47a3bb5a659878ad091391fdfb4626f275e7adbb9c57fa`。另核对输出中各文件的摘要。仅默认历史链，未另行运行可选穷举。

## 第七十六卷 · 整卷实测与报告更正

环境为 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 与配套 Mathlib。仓库根启用断言执行 `python -B research/odd-obstructions-20261230/verify.py` 及 `python -B research/odd-obstructions-20261230/replay76.py`。更正[TopSupport.lean](./odd-obstructions-20261230/TopSupport.lean)中重复打印的定理名后，两次都以零退出。十个程序、七份 Lean 源码共 73 条局部定理的输出完全匹配。UTF-8、LF 下的 SHA-256 为[整卷实测](./odd-obstructions-20261230/verify.log) `b1bc1de071959044f6280ed5bd13ff7d134b6bb747e43616bd3c9b227265c0fe` 和[单卷重放](./odd-obstructions-20261230/replay.log) `775f8e929696cb691e6acd5a08635217fc862b6b459fc3ad7b2e01b19005704f`。

| 源文件 | 实测 | 范围 |
|---|---|---|
| [TwoDisk.lean](./odd-obstructions-20261230/TwoDisk.lean) | [twodisklean.log](./odd-obstructions-20261230/twodisklean.log) | 二进缩放、奇偶分解和约化，10 条 |
| [firstdisk76.py](./odd-obstructions-20261230/firstdisk76.py) | [firstdisk.log](./odd-obstructions-20261230/firstdisk.log) | 约化与小次数限制 |
| [TopSupport.lean](./odd-obstructions-20261230/TopSupport.lean) | [topsupportlean.log](./odd-obstructions-20261230/topsupportlean.log) | 首项、无共振与连续区间，9 条 |
| [binomial76.py](./odd-obstructions-20261230/binomial76.py) | [binomial.log](./odd-obstructions-20261230/binomial.log) | 二项式恒等式和两类平移 |
| [RatioDigits.lean](./odd-obstructions-20261230/RatioDigits.lean) | [ratiodigitslean.log](./odd-obstructions-20261230/ratiodigitslean.log) | 数位、赋值和反号条件，14 条 |
| [topratio76.py](./odd-obstructions-20261230/topratio76.py) | [topratio.log](./odd-obstructions-20261230/topratio.log) | 间距三及边界的有理式符号 |
| [finitegap76.py](./odd-obstructions-20261230/finitegap76.py) | [finitegap.log](./odd-obstructions-20261230/finitegap.log) | 间距三最后重叠的两种根 |
| [Renewal.lean](./odd-obstructions-20261230/Renewal.lean) | [renewallean.log](./odd-obstructions-20261230/renewallean.log) | 从卷积到严格对数凸性，12 条 |
| [BoundaryRank.lean](./odd-obstructions-20261230/BoundaryRank.lean) | [boundaryranklean.log](./odd-obstructions-20261230/boundaryranklean.log) | 小间距、零阶与权，10 条 |
| [weightcert76.py](./odd-obstructions-20261230/weightcert76.py) | [weightcert.log](./odd-obstructions-20261230/weightcert.log) | 六个次数的分裂素数秩证书 |
| [weightdual76.py](./odd-obstructions-20261230/weightdual76.py) | [weightdual.log](./odd-obstructions-20261230/weightdual.log) | 换素数与第二种构造复算 |
| [uniform76.py](./odd-obstructions-20261230/uniform76.py) | [uniform.log](./odd-obstructions-20261230/uniform.log) | 差分递推和整数区间包含 |
| [sparsecheck76.py](./odd-obstructions-20261230/sparsecheck76.py) | [sparsecheck.log](./odd-obstructions-20261230/sparsecheck.log) | 间距二的 5396 组有限域核验 |
| [twoends76.py](./odd-obstructions-20261230/twoends76.py) | [twoends.log](./odd-obstructions-20261230/twoends.log) | 间距二的两个小矩形符号 |
| [shiftcheck76.py](./odd-obstructions-20261230/shiftcheck76.py) | [shiftcheck.log](./odd-obstructions-20261230/shiftcheck.log) | 346 步与六个末端比 |
| [FiniteSteps.lean](./odd-obstructions-20261230/FiniteSteps.lean) | [finitestepslean.log](./odd-obstructions-20261230/finitestepslean.log) | 区间、行列式和递推局部恒等式，8 条 |
| [AdjacentOnly.lean](./odd-obstructions-20261230/AdjacentOnly.lean) | [adjacentonlylean.log](./odd-obstructions-20261230/adjacentonlylean.log) | 实性、实轴与消元符号，10 条 |

[论文](./odd-obstructions-20261230/book.pdf)共 86 页，核对 80 章、160 小节的编排并另抽看六页。无排版警告、缺字或空白页。PDF 的 SHA-256 为 `b5511b085859ffcdd21fb1f769dabfcf5bbbd1eab1c701bbe09dc078f2568d45`。

[previous.expected](./odd-obstructions-20261230/previous.expected)是第 10–75 卷默认链的预期文本。本卷单卷复算未加 `--previous`。历史链实测已到第 72 卷，第 10–73 卷单独运行。可选长测按各次记录单列。

## 第 10–72 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/coordinate-support-20261230/replay72.py --previous`，进程以零退出。[实际输出](./digit-edges-20261230/previous.log)与[下一卷所需的预期文本](./digit-edges-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `9ba1a6c74cc2298920b21752c7278b37d452daa9ee2f601964fd92ae5cb6bb33`。另核对输出中各文件的摘要。仅默认历史链，未另行运行可选穷举。

## 第 10–71 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/quartic-support-20261230/replay71.py --previous`，进程以零退出。[实际输出](./coordinate-support-20261230/previous.log)与[下一卷所需的预期文本](./coordinate-support-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `cb7bf096d28452e49419dffee678476bc40d5f77509421524bad7ae166a24460`。另核对输出中各文件的摘要。只含默认链，未另行运行可选扩展穷举。

## 第七十五卷 · 单卷实测与复核

使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 及配套 Mathlib。仓库根启用断言运行 `python -B research/residual-poles-20261230/verify.py` 与 `python -B research/residual-poles-20261230/replay75.py`。两次退出码均为零，五个程序及七份 Lean 源码的所有记录逐字匹配，共 77 条局部命题。UTF-8、LF 的 SHA-256 分别为[首次实测](./residual-poles-20261230/verify.log) `187dc743a088a7159d4a21699572b9659a2b2bc34c2ed541750f0a64ab8fb1f6` 和[单卷重放](./residual-poles-20261230/replay.log) `1ef62fbdf2c05310f4738c1d5bfdaed567008d2784ee3c56319a092302459ddf`。

| 源文件 | 实测 | 范围 |
|---|---|---|
| [firsttop75.py](./residual-poles-20261230/firsttop75.py) | [firsttop.log](./residual-poles-20261230/firsttop.log) | 四组四重整除、1314 组剩余式、147 个素数的幂和 |
| [FirstEdge.lean](./residual-poles-20261230/FirstEdge.lean) | [firstedgelean.log](./residual-poles-20261230/firstedgelean.log) | 交叉式、根处系数及传递，12 条 |
| [CentralSum.lean](./residual-poles-20261230/CentralSum.lean) | [centralsumlean.log](./residual-poles-20261230/centralsumlean.log) | 全部模四余一素数的二项式平方，10 条 |
| [TwoPoles.lean](./residual-poles-20261230/TwoPoles.lean) | [twopoleslean.log](./residual-poles-20261230/twopoleslean.log) | 九组导数结式与临界值范数，含五组特殊值重合，13 条 |
| [dualnorm75.py](./residual-poles-20261230/dualnorm75.py) | [dualnorm.log](./residual-poles-20261230/dualnorm.log) | 两端次数、相邻系数与宽度 |
| [LogCount.lean](./residual-poles-20261230/LogCount.lean) | [logcountlean.log](./residual-poles-20261230/logcountlean.log) | 对数导数的多项式整除版，8 条 |
| [seventh75.py](./residual-poles-20261230/seventh75.py) | [seventh.log](./residual-poles-20261230/seventh.log) | 七十五组至七组、三种幂次代入及八十一种差商 |
| [SevenCases.lean](./residual-poles-20261230/SevenCases.lean) | [sevencaseslean.log](./residual-poles-20261230/sevencaseslean.log) | 七次整数分拆与一般投影的极阶，10 条 |
| [criticalunit75.py](./residual-poles-20261230/criticalunit75.py) | [criticalunit.log](./residual-poles-20261230/criticalunit.log) | 八组中心平移及六组重根特化 |
| [CriticalUnit.lean](./residual-poles-20261230/CriticalUnit.lean) | [criticalunitlean.log](./residual-poles-20261230/criticalunitlean.log) | 临界值判据、整数直线和覆盖阶，13 条 |
| [oddequations75.py](./residual-poles-20261230/oddequations75.py) | [oddequations.log](./residual-poles-20261230/oddequations.log) | 固定符号、奇偶部恒等式及一次二次 Gröbner 基 |
| [LastSign.lean](./residual-poles-20261230/LastSign.lean) | [lastsignlean.log](./residual-poles-20261230/lastsignlean.log) | 反号单项式、次数和行列式，11 条 |

[论文](./residual-poles-20261230/book.pdf)后两轮 XeLaTeX 编译均为 86 页，逐页核对 80 章及 160 个小节的编号位置，另抽看八页。无缺字、空白页或排版警告。PDF 的 SHA-256 为 `4f1bd85acd8d9f84c78aa9a4448555c1362c964ef88672a369cf9eae8de62d1c`。

[previous.expected](./residual-poles-20261230/previous.expected)记录第 10–74 卷默认链的预期文本。本卷单卷复算未加 `--previous`。已实测历史默认链到第 70 卷，第 10–71 卷另行运行，依退出码与实际日志单列。可选长测的范围仍按各次记录。

## 第 10–70 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/axis-contact-20261230/replay70.py --previous`，进程以零退出。[实际输出](./quartic-support-20261230/previous.log)与[下一卷所需的预期文本](./quartic-support-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `1968df51e9bf0895e53d467aeeb5284686ef1123e4af1b84adaec1025113cd8e`。另核对输出中各文件的摘要。只含默认链，未另行运行可选扩展穷举。

## 第七十四卷 · 验证与单卷重放

使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 及配套 Mathlib。从仓库根启用断言，运行 `python -B research/punctured-graphs-20261230/verify.py` 与 `python -B research/punctured-graphs-20261230/replay74.py`，两次均以零退出。四个程序及四份 Lean 源文件的输出均逐字匹配，含 52 条局部命题的公理报告。以 UTF-8、LF 取 SHA-256，[首轮实测](./punctured-graphs-20261230/verify.log)为 `89eb2ebf3c73352de07b016f9dff55c1a04c6962a8f6fe15f444613fbba1e731`，[单卷重放](./punctured-graphs-20261230/replay.log)为 `c6944d5f4fb2931ed528d36dcc69a7cccb4202e428ff15abf12bd65ac0339c23`。

| 源码 | 实测 | 范围 |
|---|---|---|
| [graphwidth74.py](./punctured-graphs-20261230/graphwidth74.py) | [graphwidth.log](./punctured-graphs-20261230/graphwidth.log) | 特殊值、两种投影次数、126 组次数比较及范数宽度 |
| [GraphWidth.lean](./punctured-graphs-20261230/GraphWidth.lean) | [graphwidthlean.log](./punctured-graphs-20261230/graphwidthlean.log) | 宽度、临界值及整除，12 条 |
| [swapped74.py](./punctured-graphs-20261230/swapped74.py) | [swapped.log](./punctured-graphs-20261230/swapped.log) | 37125 组旋转、255 组复合限制、交换平面的双向代入 |
| [SwappedChart.lean](./punctured-graphs-20261230/SwappedChart.lean) | [swappedlean.log](./punctured-graphs-20261230/swappedlean.log) | 支撑指数、纵次数与形式取阶，13 条 |
| [fixedaxis74.py](./punctured-graphs-20261230/fixedaxis74.py) | [fixedaxis.log](./punctured-graphs-20261230/fixedaxis.log) | 三组指数、45 个最高系数、58 个有限点与逃逸样本 |
| [FixedAxis.lean](./punctured-graphs-20261230/FixedAxis.lean) | [fixedaxislean.log](./punctured-graphs-20261230/fixedaxislean.log) | 三组无界分类、反号与根数矛盾，12 条 |
| [logdepth74.py](./punctured-graphs-20261230/logdepth74.py) | [logdepth.log](./punctured-graphs-20261230/logdepth.log) | 直接带权除法 847 次，另验十一进三重整除不足 |
| [LogDepth.lean](./punctured-graphs-20261230/LogDepth.lean) | [logdepthlean.log](./punctured-graphs-20261230/logdepthlean.log) | 多项式环的四重整除、有限和、深度与数码比较，15 条 |

[论文](./punctured-graphs-20261230/book.pdf)末两次 XeLaTeX 编译均为 86 页。核对 80 章、160 个小节及页序，抽看十页，无缺字、空白页或排版警告。PDF 的 SHA-256 为 `897cf1e55aa6b2cdc09dcc5fa107790940c73fcb0c63b5ccb316f281e4a96655`。

[previous.expected](./punctured-graphs-20261230/previous.expected)是第 10–73 卷默认链应产生的文本。本卷两次单卷复算均未加 `--previous`。已实测历史默认链到第 69 卷，第 10–70 卷另行重放，按退出码和实测摘要单列。实际日志不包含可选长测。

## 第 10–69 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/mixed-cubic-20261230/replay69.py --previous`，进程以零退出。[实际输出](./axis-contact-20261230/previous.log)与[下一卷所需的预期文本](./axis-contact-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `6b11d1edf2c410bb2f8de8e51e0891967c16b6e425247b063b67f5b27ba1c20d`。另核对输出中各文件的摘要。本次核验默认链，未另行运行可选扩展穷举。

## 第七十三卷 · 单卷两次实测

使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 及配套 Mathlib。根目录启用断言，执行 `python -B research/digit-edges-20261230/verify.py` 和 `python -B research/digit-edges-20261230/replay73.py`。两次均以零退出，六个程序、六份 Lean 源码的输出逐字匹配，核对 73 条局部定理的公理报告。以 UTF-8、LF 取 SHA-256，[首轮](./digit-edges-20261230/verify.log)为 `c77ecc21fcd80f025e378fd4fab3caaafa8495c18376371935db054aa05c18a3`，[第二轮](./digit-edges-20261230/replay.log)为 `f741d2b6eec0b7ed0d537b2ebf7e621bcc92166ed248f4710cc695d4bab1d5c7`。

| 源码 | 实测 | 核查范围 |
|---|---|---|
| [differences73.py](./digit-edges-20261230/differences73.py) | [differences.log](./digit-edges-20261230/differences.log) | 四个奇素数各 120 对，素数二反例及 95324 组非整数层输入 |
| [ParameterShift.lean](./digit-edges-20261230/ParameterShift.lean) | [parametershiftlean.log](./digit-edges-20261230/parametershiftlean.log) | 参数平移、导数比与赋值界，12 条 |
| [polygon73.py](./digit-edges-20261230/polygon73.py) | [polygon.log](./digit-edges-20261230/polygon.log) | 六个素数各 1209 个下标与下边 |
| [DigitEdges.lean](./digit-edges-20261230/DigitEdges.lean) | [digitedgeslean.log](./digit-edges-20261230/digitedgeslean.log) | 进位、奇偶和斜率界，12 条 |
| [wronskian73.py](./digit-edges-20261230/wronskian73.py) | [wronskian.log](./digit-edges-20261230/wronskian.log) | 1908 对交叉式，含五进低权另查 |
| [CrossPowers.lean](./digit-edges-20261230/CrossPowers.lean) | [crosspowerslean.log](./digit-edges-20261230/crosspowerslean.log) | 交换环多项式的三重与四重整除、权比较，12 条 |
| [third73.py](./digit-edges-20261230/third73.py) | [third.log](./digit-edges-20261230/third.log) | 1395 组行符号、5128 组换元及乘积图 |
| [ThreeSupports.lean](./digit-edges-20261230/ThreeSupports.lean) | [threesupportslean.log](./digit-edges-20261230/threesupportslean.log) | 符号、整除及原底放大，12 条 |
| [pairseven73.py](./digit-edges-20261230/pairseven73.py) | [pairseven.log](./digit-edges-20261230/pairseven.log) | 两类图线各 11 组与 10 个二重覆盖 |
| [ConicGraph.lean](./digit-edges-20261230/ConicGraph.lean) | [conicgraphlean.log](./digit-edges-20261230/conicgraphlean.log) | 匹配数、临界方程及奇次幂，13 条 |
| [hyperbola73.py](./digit-edges-20261230/hyperbola73.py) | [hyperbola.log](./digit-edges-20261230/hyperbola.log) | 25 个范数、73 个缩放首式与三段整数比较 |
| [Hyperbola.lean](./digit-edges-20261230/Hyperbola.lean) | [hyperbolalean.log](./digit-edges-20261230/hyperbolalean.log) | 交换阶数后的算术、指数与整除，12 条 |

[论文](./digit-edges-20261230/book.pdf)末两次 XeLaTeX 运行均为 86 页。核对 80 章、160 个小节及页序，抽看九页。未见缺字、空白页或排版警告。PDF 的 SHA-256 为 `83224e1ca116a8df75d5d08199ab41b4dc33d6c67964fe69a65612439cc84b56`。

[previous.expected](./digit-edges-20261230/previous.expected)是加 `--previous` 后第 10–72 卷默认链的预期摘要。本卷上述两次运行未加此开关。第 10–68 卷默认链已有实测，第 10–69 卷单独运行，完成后另记。有限复算、局部形式化和几何论证的适用范围分开。

## 第 10–68 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/punctured-chart-20261230/replay68.py --previous`，进程以零退出。[实际输出](./mixed-cubic-20261230/previous.log)与[下一卷所需的预期文本](./mixed-cubic-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `cf0dfe7c9d3579e35b08acf0283ba2968823c276f407d1dac55d9ec07fa12f9a`。另核对输出中各文件的摘要。只核验默认链，未运行可选扩展穷举。

## 第七十二卷 · 单卷与独立全量实测

使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 及配套 Mathlib。从根目录启用断言，先后执行 `python -B research/coordinate-support-20261230/verify.py` 与 `python -B research/coordinate-support-20261230/replay72.py`。两轮均以零退出，七个程序和七份 Lean 文件的输出与记录逐字一致。核对 80 条局部定理的公理报告。按 UTF-8 和 LF 取 SHA-256，[首轮](./coordinate-support-20261230/verify.log)为 `090f6b4c644d4079e8973422244f834bec4a7a39dc94394692486aa3c55b6081`，[第二轮](./coordinate-support-20261230/replay.log)为 `d10406a9c0db977036f5fa9ca84258c03f6980e00717629e2db281877b492b5f`。

| 源码 | 实测 | 范围 |
|---|---|---|
| [bezout72.py](./coordinate-support-20261230/bezout72.py) | [bezout.log](./coordinate-support-20261230/bezout.log) | 28 个 Sylvester 矩阵及七点短测 |
| [DiagonalSigns.lean](./coordinate-support-20261230/DiagonalSigns.lean) | [diagonalsignslean.log](./coordinate-support-20261230/diagonalsignslean.log) | 反向差分、次数界与整数半轴传递，9 条 |
| [WeightedResidue.lean](./coordinate-support-20261230/WeightedResidue.lean) | [weightedresiduelean.log](./coordinate-support-20261230/weightedresiduelean.log) | 加权零极阶、排序和两条支撑的符号，11 条 |
| [weighted72.py](./coordinate-support-20261230/weighted72.py) | [weighted.log](./coordinate-support-20261230/weighted.log) | 39312 组下界、矩阵和穿孔曲线的微分 |
| [branches72.py](./coordinate-support-20261230/branches72.py) | [branches.log](./coordinate-support-20261230/branches.log) | 两个形式分支、5005 组齐次项和二十个旧方向 |
| [DistinctEnds.lean](./coordinate-support-20261230/DistinctEnds.lean) | [distinctendslean.log](./coordinate-support-20261230/distinctendslean.log) | 分支、交数与首项外积，12 条 |
| [coordinate72.py](./coordinate-support-20261230/coordinate72.py) | [coordinate.log](./coordinate-support-20261230/coordinate.log) | 9120 个范数指数、三种图和 180 组平方约束 |
| [OldBase.lean](./coordinate-support-20261230/OldBase.lean) | [oldbaselean.log](./coordinate-support-20261230/oldbaselean.log) | 原底和补线的极阶、范数及整除，12 条 |
| [triples72.py](./coordinate-support-20261230/triples72.py) | [triples.log](./coordinate-support-20261230/triples.log) | 双曲线方程、49920 组宽度检查与乘积曲面 |
| [LaurentWidth.lean](./coordinate-support-20261230/LaurentWidth.lean) | [laurentwidthlean.log](./coordinate-support-20261230/laurentwidthlean.log) | 指数、符号及普通补线，12 条 |
| [sixth72.py](./coordinate-support-20261230/sixth72.py) | [sixth.log](./coordinate-support-20261230/sixth.log) | 七组首项、两次配方和一般水平微分 |
| [SingleSix.lean](./coordinate-support-20261230/SingleSix.lean) | [singlesixlean.log](./coordinate-support-20261230/singlesixlean.log) | 六次分类、判别式与下界，12 条 |
| [blocks72.py](./coordinate-support-20261230/blocks72.py) | [blocks.log](./coordinate-support-20261230/blocks.log) | 192 组分块共 299244 个系数，180 对整数多项式最大公因式 |
| [BlockWeights.lean](./coordinate-support-20261230/BlockWeights.lean) | [blockweightslean.log](./coordinate-support-20261230/blockweightslean.log) | 数位界、两次修正、共同因子平方和过滤消去，12 条 |

另执行 `python -B research/coordinate-support-20261230/bezout72.py --full`，以零退出。[全量日志](./coordinate-support-20261230/bezout-full.log)中 $2\le h\le6127$ 的 6126 次整数行列式求值全部非零，最后一个负值在 $93$。起点 $128$ 的第 $0$ 至 $5828$ 阶差分全部为正，第 $5829$ 至 $5999$ 阶全部为零。[G4369](./coordinate-support-20261230/bezout72.md)的符号与缩放、[G4371](./coordinate-support-20261230/diagonal72.md)的反向差分和[G4372](./coordinate-support-20261230/propagate72.md)的次数传递共同说明有限核查怎样覆盖所有整数 $h\ge2$。两输入仍由前卷程序生成，Lean 没有核验输入的生成和大整数行列式计算。

[论文](./coordinate-support-20261230/book.pdf)末两轮 XeLaTeX 编译均为 86 页。核对 80 章和 160 个小节的位置，抽看八页。无空白页、缺字与排版警告。PDF 的 SHA-256 为 `8d4331225d7fa6d80e1ef42fbc5c7223c560d85e24e53cb0cb66d4a1a119dc5e`。

[previous.expected](./coordinate-support-20261230/previous.expected)是另加 `--previous` 时第 10–71 卷默认链的预期文本。单卷两次实测未加这一开关。第 10–67 卷默认链已经实测，第 10–68 卷另行记录。精确复算和局部形式化均不能单独解决一般情形。

## 第七十一卷 · 单卷实测

使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 和配套 Mathlib。仓库根开启断言，先后执行 `python -B research/quartic-support-20261230/verify.py` 与 `python -B research/quartic-support-20261230/replay71.py`。两轮均以零退出，比较七个程序与五份 Lean 源文件的输出，含 67 条局部定理的公理报告。按 UTF-8 和 LF 计算，[首轮输出](./quartic-support-20261230/verify.log)的 SHA-256 为 `2d544566bb89a9467aea8445f24b17e9fd34f89cd9a2058564e2920778641bc3`，[第二轮输出](./quartic-support-20261230/replay.log)为 `a4607ab2213c4efe79e1331efdd92718d3a4eb845d1d01521d948736546cd99e`。

| 源码 | 实测 | 范围 |
|---|---|---|
| [QuarticContact.lean](./quartic-support-20261230/QuarticContact.lean) | [quarticcontactlean.log](./quartic-support-20261230/quarticcontactlean.log) | 四次接触与次数关系，15 条 |
| [profiles71.py](./quartic-support-20261230/profiles71.py) | [profiles.log](./quartic-support-20261230/profiles.log) | 至五次的首指数及二次换元 |
| [AxisResidue.lean](./quartic-support-20261230/AxisResidue.lean) | [axisresiduelean.log](./quartic-support-20261230/axisresiduelean.log) | 余微分、零极阶与整除，14 条 |
| [differential71.py](./quartic-support-20261230/differential71.py) | [differential.log](./quartic-support-20261230/differential.log) | 一般水平外积与 63250 组不等式检查 |
| [projection71.py](./quartic-support-20261230/projection71.py) | [projection.log](./quartic-support-20261230/projection.log) | 投影范数、9936 个非恒定变换向量及三张图 |
| [NormProjection.lean](./quartic-support-20261230/NormProjection.lean) | [normprojectionlean.log](./quartic-support-20261230/normprojectionlean.log) | 投影与指数关系，12 条 |
| [fifthray71.py](./quartic-support-20261230/fifthray71.py) | [fifthray.log](./quartic-support-20261230/fifthray.log) | 二十组首项及二次整数环子式 |
| [FiniteDirections.lean](./quartic-support-20261230/FiniteDirections.lean) | [finitedirectionslean.log](./quartic-support-20261230/finitedirectionslean.log) | 方向和系数，12 条 |
| [companion71.py](./quartic-support-20261230/companion71.py) | [companion.log](./quartic-support-20261230/companion.log) | 二重覆盖判别式与反对称系数 |
| [ShiftSeparation.lean](./quartic-support-20261230/ShiftSeparation.lean) | [shiftseparationlean.log](./quartic-support-20261230/shiftseparationlean.log) | 间距与素数幂赋值，14 条 |
| [oddcheck71.py](./quartic-support-20261230/oddcheck71.py) | [oddcheck.log](./quartic-support-20261230/oddcheck.log) | 16368 列缺项检验、微分差分与反例 |
| [prime71.py](./quartic-support-20261230/prime71.py) | [prime.log](./quartic-support-20261230/prime.log) | 3196 组模检验与 33852 个系数阶 |

[中文论文](./quartic-support-20261230/book.pdf)最后两轮 XeLaTeX 编译均为 86 页。按页核对 80 章、160 个小节并抽看七页。最终无缺字、空白页及排版警告。PDF 的 SHA-256 为 `1c2d1c6a6542715b8fa54d834b9a1e0c9e031b6008486c2fa7a9c99e7380e5be`。

[previous.expected](./quartic-support-20261230/previous.expected)是加 `--previous` 时第 10–70 卷默认链的预期结果。上述两轮单卷实测未加此开关。第 10–67 卷默认链已经实测，编写本条时第 10–68 卷在运行。重放与局部 Lean 验证不能替代完整几何证明。

## 第 10–67 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/conjugate-axis-20261230/replay67.py --previous`，进程以零退出。[实际输出](./punctured-chart-20261230/previous.log)与[下一卷所需的预期文本](./punctured-chart-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `094db0ec93e9bdce56660d0261a50a98f0d8a55512001fd43419febe328e84b2`。另核对输出中各文件的摘要。本轮只运行默认链，不含可选扩展穷举。

## 第七十卷 · 单卷实测

使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 和配套 Mathlib。保持 Python 断言开启。在仓库根依次运行 `python -B research/axis-contact-20261230/verify.py` 和 `python -B research/axis-contact-20261230/replay70.py`，分别以零退出。[核验程序](./axis-contact-20261230/verify.py)比较 11 份精确脚本、4 份 Lean 源码及 45 条局部定理的公理报告。按 UTF-8 和 LF 计算，[首轮输出](./axis-contact-20261230/verify.log)的 SHA-256 为 `6730d076b75377c7cfddabf70a6c7104e69ae2e4ac856b16c1e5a7f6e676ffa3`，[第二轮输出](./axis-contact-20261230/replay.log)为 `838fa802e9ce405c10f1b8e52798caaed0723d592964208686aa1bd9d98af4a6`。

| 源码 | 实测 | 范围 |
|---|---|---|
| [flow70.py](./axis-contact-20261230/flow70.py) | [flow.log](./axis-contact-20261230/flow.log) | 54 个有理函数恒等式 |
| [bracket70.py](./axis-contact-20261230/bracket70.py) | [bracket.log](./axis-contact-20261230/bracket.log) | 按两组偏导重算至第七层 |
| [wedge70.py](./axis-contact-20261230/wedge70.py) | [wedge.log](./axis-contact-20261230/wedge.log) | 逐项乘回差商与 135 个四阶子式 |
| [sylvester70.py](./axis-contact-20261230/sylvester70.py) | [sylvester.log](./axis-contact-20261230/sylvester.log) | 四个固定次数结果式，合计 426 次完整的多项式比较 |
| [QuadraticFlow.lean](./axis-contact-20261230/QuadraticFlow.lean) | [quadraticflowlean.log](./axis-contact-20261230/quadraticflowlean.log) | 仿射递推和次数界，11 条 |
| [power70.py](./axis-contact-20261230/power70.py) | [power.log](./axis-contact-20261230/power.log) | 低接触与高接触的首项检验 |
| [equal70.py](./axis-contact-20261230/equal70.py) | [equal.log](./axis-contact-20261230/equal.log) | 325 个等权条件多项式 |
| [WeightedContact.lean](./axis-contact-20261230/WeightedContact.lean) | [weightedcontactlean.log](./axis-contact-20261230/weightedcontactlean.log) | 加权首项、整除与导数，11 条 |
| [lift70.py](./axis-contact-20261230/lift70.py) | [lift.log](./axis-contact-20261230/lift.log) | 导数互素、自由位置与第二项 |
| [fork70.py](./axis-contact-20261230/fork70.py) | [fork.log](./axis-contact-20261230/fork.log) | 2000 对权次矩阵、奇偶缺项与高阶障碍 |
| [ForkOrders.lean](./axis-contact-20261230/ForkOrders.lean) | [forkorderslean.log](./axis-contact-20261230/forkorderslean.log) | 整除、极点和三次关系，12 条 |
| [normal70.py](./axis-contact-20261230/normal70.py) | [normal.log](./axis-contact-20261230/normal.log) | 多项式余式与配方检验 288 例 |
| [shifted70.py](./axis-contact-20261230/shifted70.py) | [shifted.log](./axis-contact-20261230/shifted.log) | 两组行列式及 424 组非整指数抽查 |
| [support70.py](./axis-contact-20261230/support70.py) | [support.log](./axis-contact-20261230/support.log) | 两条二次支撑的结果式、外积、次数及整数指数 |
| [FourSupports.lean](./axis-contact-20261230/FourSupports.lean) | [foursupportslean.log](./axis-contact-20261230/foursupportslean.log) | 四次分拆的局部等式，11 条 |

[论文](./axis-contact-20261230/book.pdf)以 XeLaTeX 编译三次，末两次 86 页。核对 80 章与 160 个小节在各页的编号，抽看七页。最终无缺字、排版警告或空白页。PDF 的 SHA-256 为 `c0a68735cc5bf3f1e4fa28c4c83fb0bd458807bc71a11ef3a8a35d7502d9b9ac`。

[previous.expected](./axis-contact-20261230/previous.expected)是加 `--previous` 时第 10–69 卷默认递归链的预期结果。以上单卷实测未加该开关。第 10–66 卷默认链实测已入库，第 10–67 卷重放仍在运行。有限抽查、单卷重放和 Lean 局部定理均未验证完整几何证明。

## 第 10–66 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/volume-form-20261230/replay66.py --previous`，进程以零退出。[实际输出](./conjugate-axis-20261230/previous.log)与[下一卷所需的预期文本](./conjugate-axis-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `f7183875e2fd08d73e0ba9632d4fba31338d8af6a6be246e3fb4ea243b160742`。另核对输出中各文件的摘要。本轮只运行默认链，不含可选扩展穷举。

## 第六十九卷 · 单卷实测与新依赖

使用 Python 3.12.16、SymPy 1.14.0、python-flint 0.9.0、Lean 4.37.1 与对应的 Mathlib。部分新脚本从 `flint` 导入整数多项式运算。本地通过项目内临时依赖目录提供，重新配置时将 `python-flint==0.9.0` 安装到当前 Python 环境即可。保持断言开启。

从仓库根先后运行 `python -B research/mixed-cubic-20261230/verify.py` 和 `python -B research/mixed-cubic-20261230/replay69.py`。两轮均以零退出。[核验程序](./mixed-cubic-20261230/verify.py)逐项对照 11 份精确脚本、5 份 Lean 源码和 45 条局部定理的公理报告。按 UTF-8 和 LF 计算，[首轮汇总](./mixed-cubic-20261230/verify.log)的 SHA-256 为 `e0ba5e5b03193337c00641eae7c3e3ae93a1858576e4d65e06c41a9bb481af71`，[第二轮汇总](./mixed-cubic-20261230/replay.log)为 `4194ae591227ac094bee7db2ccd01026aae3bf02f688b3e2148d58b6c2af1cec`。

| 源码 | 实测 | 范围 |
|---|---|---|
| [rebuild69.py](./mixed-cubic-20261230/rebuild69.py) | [rebuild.log](./mixed-cubic-20261230/rebuild.log) | 独立重建前卷 G4115 的两组行列式 |
| [fourth69.py](./mixed-cubic-20261230/fourth69.py) | [fourth.log](./mixed-cubic-20261230/fourth.log) | 第四层的双指数条件 |
| [eight69.py](./mixed-cubic-20261230/eight69.py) | [eight.log](./mixed-cubic-20261230/eight.log) | 余一类三行消元 |
| [JetSigns.lean](./mixed-cubic-20261230/JetSigns.lean) | [jetsignslean.log](./mixed-cubic-20261230/jetsignslean.log) | 层系数关系与符号，7 条 |
| [partpair69.py](./mixed-cubic-20261230/partpair69.py) | [partpair.log](./mixed-cubic-20261230/partpair.log) | 一次分母的奇偶分层 |
| [double69.py](./mixed-cubic-20261230/double69.py) | [double.log](./mixed-cubic-20261230/double.log) | 二次分母的完整最高边 |
| [OddShift.lean](./mixed-cubic-20261230/OddShift.lean) | [oddshiftlean.log](./mixed-cubic-20261230/oddshiftlean.log) | 小参数、组合系数和平移，9 条 |
| [six69.py](./mixed-cubic-20261230/six69.py) | [six.log](./mixed-cubic-20261230/six.log) | 余二类前五层 |
| [dixon69.py](./mixed-cubic-20261230/dixon69.py) | [dixon.log](./mixed-cubic-20261230/dixon.log) | 三十阶差商矩阵及七个核方向 |
| [ProjectiveJet.lean](./mixed-cubic-20261230/ProjectiveJet.lean) | [projectivelean.log](./mixed-cubic-20261230/projectivelean.log) | 射影方向及测试泛函，10 条 |
| [lattice69.py](./mixed-cubic-20261230/lattice69.py) | [lattice.log](./mixed-cubic-20261230/lattice.log) | 二十三阶子式及二元整数差分 |
| [seven69.py](./mixed-cubic-20261230/seven69.py) | [seven.log](./mixed-cubic-20261230/seven.log) | 一次分母第七层的五个子式 |
| [SingleEdge.lean](./mixed-cubic-20261230/SingleEdge.lean) | [singleedgelean.log](./mixed-cubic-20261230/singleedgelean.log) | 下降来源、单位组合和界，8 条 |
| [long69.py](./mixed-cubic-20261230/long69.py) | [long.log](./mixed-cubic-20261230/long.log) | 四个结果式和八十四阶行列式 |
| [AxisOrders.lean](./mixed-cubic-20261230/AxisOrders.lean) | [axisorderslean.log](./mixed-cubic-20261230/axisorderslean.log) | 真轴阶数与切向矩阵，11 条 |
| [contacts69.py](./mixed-cubic-20261230/contacts69.py) | [contacts.log](./mixed-cubic-20261230/contacts.log) | 共振、局部余长与线性变化抽查 |

[中文论文](./mixed-cubic-20261230/book.pdf)由 XeLaTeX 编译，86 页、80 章、160 节。修正[G4201](./mixed-cubic-20261230/globalpole69.md)的缺字问题后重新编译，逐页核对小节编号，抽看六页。最终无缺字、排版警告及空白页。PDF 的 SHA-256 为 `dfde8b25e4efe3149767adb7c5c797aded56b10937943e0a761f47e96111707f`。

[previous.expected](./mixed-cubic-20261230/previous.expected)记录加 `--previous` 时第 10–68 卷默认重放的预期文本。前述两次单卷实测均未调用此开关。第 10–65 卷的递归链实测已入库，至第 66 卷的重放仍在运行。局部计算与形式化均未验证整个几何归约。

## 第 10–65 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/double-model-20261230/replay65.py --previous`，进程以零退出。[实际输出](./volume-form-20261230/previous.log)与[下一卷所需的预期文本](./volume-form-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `59420206ac00dd238afdd157a47e41d166b475de93a2a3ed26c1a2af2a3342fe`。另核对输出中各文件的摘要。本轮只运行默认链，不含可选扩展穷举。

## 第六十八卷 · 单卷实测与递归链

Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 和对应 Mathlib。开启断言，从仓库根运行 `python -B research/punctured-chart-20261230/verify.py` 和 `python -B research/punctured-chart-20261230/replay68.py`，两轮均以零退出。

[verify.py](./punctured-chart-20261230/verify.py)逐项对照 10 份精确程序与 7 份 Lean 源码，检查 56 个定理的基础公理依赖。以 UTF-8、LF 计，[首轮汇总](./punctured-chart-20261230/verify.log)的 SHA-256 为 `45f7d278a7fa8afa3efcb468859f13d5f4ad88ce7c170087baacf5884b12cb66`，[第二轮汇总](./punctured-chart-20261230/replay.log)为 `bd47585a010835cc519b6a127855a945b1b584f6ff039b95282fe9e8b0f9a55e`。

| 源码 | 实测 | 范围 |
|---|---|---|
| [cubic68.py](./punctured-chart-20261230/cubic68.py) | [cubic.log](./punctured-chart-20261230/cubic.log) | 低次项与常数矛盾 |
| [LowBracket.lean](./punctured-chart-20261230/LowBracket.lean) | [lowbracketlean.log](./punctured-chart-20261230/lowbracketlean.log) | 线性底的代数约束，8 条 |
| [DirectionCost.lean](./punctured-chart-20261230/DirectionCost.lean) | [directioncostlean.log](./punctured-chart-20261230/directioncostlean.log) | 方向的重数和次数，10 条 |
| [extent68.py](./punctured-chart-20261230/extent68.py) | [extent.log](./punctured-chart-20261230/extent.log) | 补线 Taylor 系数和留数 |
| [RootOrders.lean](./punctured-chart-20261230/RootOrders.lean) | [rootorderslean.log](./punctured-chart-20261230/rootorderslean.log) | 极阶与剩余参数，8 条 |
| [quadratic68.py](./punctured-chart-20261230/quadratic68.py) | [quadratic.log](./punctured-chart-20261230/quadratic.log) | 第二层恒等式与小次数结果式 |
| [six68.py](./punctured-chart-20261230/six68.py) | [six.log](./punctured-chart-20261230/six.log) | 六层消元与整系数平移 |
| [ExceptionalTwo.lean](./punctured-chart-20261230/ExceptionalTwo.lean) | [exceptionaltwolean.log](./punctured-chart-20261230/exceptionaltwolean.log) | 次数二的 Bézout 等式，5 条 |
| [bareiss68.py](./punctured-chart-20261230/bareiss68.py) | [bareiss.log](./punctured-chart-20261230/bareiss.log) | 整数行列式与差分 |
| [moment68.py](./punctured-chart-20261230/moment68.py) | [moment.log](./punctured-chart-20261230/moment.log) | 用边值和形式求导重建矩阵 |
| [LayerRecurrence.lean](./punctured-chart-20261230/LayerRecurrence.lean) | [layerrecurrencelean.log](./punctured-chart-20261230/layerrecurrencelean.log) | 层次数与消元等式，9 条 |
| [many68.py](./punctured-chart-20261230/many68.py) | [many.log](./punctured-chart-20261230/many.log) | 双参数消元和三角形差分 |
| [residual68.py](./punctured-chart-20261230/residual68.py) | [residual.log](./punctured-chart-20261230/residual.log) | 混合第二层的两个修正 |
| [LayerWeights.lean](./punctured-chart-20261230/LayerWeights.lean) | [layerweightslean.log](./punctured-chart-20261230/layerweightslean.log) | 低权项、整除与混合恒等式，8 条 |
| [seventh68.py](./punctured-chart-20261230/seventh68.py) | [seventh.log](./punctured-chart-20261230/seventh.log) | 第七层的十七阶行列式 |
| [homogeneous68.py](./punctured-chart-20261230/homogeneous68.py) | [homogeneous.log](./punctured-chart-20261230/homogeneous.log) | 第四层恒等式与递推抽查 |
| [ShortInterval.lean](./punctured-chart-20261230/ShortInterval.lean) | [shortintervallean.log](./punctured-chart-20261230/shortintervallean.log) | 区间下界和消元，8 条 |

[中文论文](./punctured-chart-20261230/book.pdf)由 XeLaTeX 编译。调整[G4072](./punctured-chart-20261230/generalforms68.md)一处段落后重新编译两次，86 页、80 章、160 节。逐页核对小节编号并抽看八页，最终日志无排版警告或缺字，未发现空白页。PDF 的 SHA-256 为 `f8db4c0ec44a9e153c66ff3e5901661344415eea490670e09c876b750bf28310`。

[previous.expected](./punctured-chart-20261230/previous.expected)是 `replay68.py --previous` 所需的前卷预期文本。当前两次单卷复算都未调用该开关。第 10–64 卷默认链已实测，第 10–65 卷重放仍在运行。有限试验没有证明一般结论，局部 Lean 文件也未涵盖几何归约。

## 第 10–64 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/split-scales-20261230/replay64.py --previous`，进程以零退出。[实际输出](./double-model-20261230/previous.log)与[下一卷所需的预期文本](./double-model-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `ddce1726378664d84f9e10370d2bdd02a0f46962b231f233b329ce9c771edf49`。另核对输出中各文件的摘要。本轮只运行默认链，不含可选扩展穷举。

## 第六十七卷 · 两轮单卷实测

Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及对应 Mathlib，开启断言。在仓库根分别运行 `python -B research/conjugate-axis-20261230/verify.py` 和 `python -B research/conjugate-axis-20261230/replay67.py`，两次均以零退出。

[verify.py](./conjugate-axis-20261230/verify.py)对 4 份精确程序和 6 份 Lean 文件的 54 条局部命题逐项比较实际输出和基础公理记录。按 UTF-8 和 LF，[首轮汇总](./conjugate-axis-20261230/verify.log)的 SHA-256 为 `bb15e52506b2c11b9f33ee416f27ab75bd3b4f54ccd6191616fd7d5d33fc2fe1`，[第二轮汇总](./conjugate-axis-20261230/replay.log)为 `18c994a8d3c022b088fd3d81d84ba040aa0a193f331e93b1313dcb43a98b01f3`。

| 源码 | 实测记录 | 范围 |
|---|---|---|
| [ConjugateOrder.lean](./conjugate-axis-20261230/ConjugateOrder.lean) | [conjugateorderlean.log](./conjugate-axis-20261230/conjugateorderlean.log) | 极阶和指数恒等式，10 条 |
| [packets67.py](./conjugate-axis-20261230/packets67.py) | [packets.log](./conjugate-axis-20261230/packets.log) | 根簇与距离枚举 |
| [ChartChains.lean](./conjugate-axis-20261230/ChartChains.lean) | [chartchainslean.log](./conjugate-axis-20261230/chartchainslean.log) | 链上次数和单位矩阵，9 条 |
| [transfer67.py](./conjugate-axis-20261230/transfer67.py) | [transfer.log](./conjugate-axis-20261230/transfer.log) | 三次转移与留数 |
| [TripleTransfer.lean](./conjugate-axis-20261230/TripleTransfer.lean) | [tripletransferlean.log](./conjugate-axis-20261230/tripletransferlean.log) | 次数差与转移，9 条 |
| [TorusChart.lean](./conjugate-axis-20261230/TorusChart.lean) | [toruschartlean.log](./conjugate-axis-20261230/toruschartlean.log) | 补线阶和第三张图，9 条 |
| [torus67.py](./conjugate-axis-20261230/torus67.py) | [torus.log](./conjugate-axis-20261230/torus.log) | 环面反射、行列式、次数 |
| [CubicContact.lean](./conjugate-axis-20261230/CubicContact.lean) | [cubiccontactlean.log](./conjugate-axis-20261230/cubiccontactlean.log) | 首次接触与次数三，9 条 |
| [punctured67.py](./conjugate-axis-20261230/punctured67.py) | [punctured.log](./conjugate-axis-20261230/punctured.log) | 分数幂试验与整数表 |
| [FixedLevels.lean](./conjugate-axis-20261230/FixedLevels.lean) | [fixedlevelslean.log](./conjugate-axis-20261230/fixedlevelslean.log) | 固定层整数分类，8 条 |

[论文](./conjugate-axis-20261230/book.pdf)经 XeLaTeX 编译。初版 G3979 的数学下标有中文漏字，改为文本模式后重编两次，共 86 页。80 章、160 个小节编号和页内位置均已核对，无空页或最终编译警告。另抽看九页。PDF 的 SHA-256 为 `b2c05218140c83562d34135bd48597a90771e90ac6b9510a9e1d08397a3935f0`。

[previous.expected](./conjugate-axis-20261230/previous.expected)是 `replay67.py --previous` 所需第 10–66 卷的预期文本。本节两轮都只重放本卷。递归默认链已实测到第 63 卷，第 64 卷仍在运行。有限枚举没有证明几何存在性或一般结论。

## 第 10–63 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/intermediate-orbits-20261229/replay63.py --previous`，进程以零退出。[实际输出](./split-scales-20261230/previous.log)与[下一卷所需的预期文本](./split-scales-20261230/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `8c476b6fe269e1f655564401941910c73f94e664166f2c21934f9a4a8b2fa953`。另核对输出中各文件的摘要。本轮仅运行默认链，不含可选扩展穷举。

## 第六十六卷 · 两轮单卷实测

Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及相应 Mathlib，断言开启。从仓库根依次运行以下命令，两次都零退出。第二次重新运行本卷各项检查。

```text
python -B research/volume-form-20261230/verify.py
python -B research/volume-form-20261230/replay66.py
```

按 UTF-8 和 LF，[首次汇总](./volume-form-20261230/verify.log)的 SHA-256 为 `54dd925118a41a55446bb71a23a2e88964356f59078dbf8234d56b567748d59d`，[第二轮汇总](./volume-form-20261230/replay.log)为 `5d907891b314dab8155f3d95e63243bae783a25af33e43cb8d950dcee72ed9f5`。[verify.py](./volume-form-20261230/verify.py)复算 5 个精确程序、6 个 Lean 文件的 54 条局部命题，并核对逐条定理和基础公理输出。

| 源码 | 实际记录 | 范围 |
|---|---|---|
| [VolumeOrder.lean](./volume-form-20261230/VolumeOrder.lean) | [volumeorderlean.log](./volume-form-20261230/volumeorderlean.log) | 特殊轴与权，7 条 |
| [FirstSlope.lean](./volume-form-20261230/FirstSlope.lean) | [firstslopelean.log](./volume-form-20261230/firstslopelean.log) | 斜率和整除，11 条 |
| [slope66.py](./volume-form-20261230/slope66.py) | [slope.log](./volume-form-20261230/slope.log) | 斜率试验 |
| [ChartDrop.lean](./volume-form-20261230/ChartDrop.lean) | [chartdroplean.log](./volume-form-20261230/chartdroplean.log) | 交替降次，10 条 |
| [ends66.py](./volume-form-20261230/ends66.py) | [ends.log](./volume-form-20261230/ends.log) | 端点试验 |
| [OrderGap.lean](./volume-form-20261230/OrderGap.lean) | [ordergaplean.log](./volume-form-20261230/ordergaplean.log) | 亏格与抵消界，9 条 |
| [sharp66.py](./volume-form-20261230/sharp66.py) | [sharp.log](./volume-form-20261230/sharp.log) | 取等族 |
| [BranchCost.lean](./volume-form-20261230/BranchCost.lean) | [branchcostlean.log](./volume-form-20261230/branchcostlean.log) | 交数和赋值指标，9 条 |
| [profiles66.py](./volume-form-20261230/profiles66.py) | [profiles.log](./volume-form-20261230/profiles.log) | 交数表枚举 |
| [OtherEnd.lean](./volume-form-20261230/OtherEnd.lean) | [otherendlean.log](./volume-form-20261230/otherendlean.log) | 对合端的极阶，8 条 |
| [otherend66.py](./volume-form-20261230/otherend66.py) | [otherend.log](./volume-form-20261230/otherend.log) | 两类局部方程 |

[论文](./volume-form-20261230/book.pdf)经三次 XeLaTeX 编译共 86 页。检查全部 80 章、160 个小节的页内位置，无空页或编译警告，另抽查 7 页。PDF 的 SHA-256 为 `741d9ca6f5023c284f828205f8b1ea18ebf2e581c2fd655cb10609b5c3c601c4`。

[previous.expected](./volume-form-20261230/previous.expected)是 `replay66.py --previous` 所需第 10–65 卷默认链的预期输出。本节两轮均只验证第 66 卷。历史递归实测已完成到第 62 卷，第 63 卷在途。程序未覆盖整套几何推导。

## 第 10–62 卷默认历史链 · 实测完成

在仓库根执行 `python -B research/pencil-monodromy-20261229/replay62.py --previous`，进程以零退出。[实际输出](./intermediate-orbits-20261229/previous.log)与[下一卷所需的预期文本](./intermediate-orbits-20261229/previous.expected)按 UTF-8 和 LF 完全一致，SHA-256 为 `dce1fdce5f2438c4082514003589b50733561b614a4608f669de9244682e4ffa`。另核对输出中各文件的摘要。此前一次运行被中断，另一次缺少 python-flint 导入路径。确认没有遗留进程后补齐路径并从头重跑，仅登记成功运行。未启动各卷的可选扩展穷举。

## 第六十五卷 · 本卷两轮复算

从仓库根在启用断言的 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 和对应 Mathlib 下执行。两轮均零退出，第二轮重新运行第一轮的各项检查。

```text
python -B research/double-model-20261230/verify.py
python -B research/double-model-20261230/replay65.py
```

按 UTF-8 和 LF，[首次汇总](./double-model-20261230/verify.log)的 SHA-256 为 `f839a144db48c1acbe4c8222b4432d4a74f05c6733af1065af510eca2d2d118a`，[第二轮输出](./double-model-20261230/replay.log)为 `441fa3aa1b06755399003eaef84c58192d1735bb28ab8be88440e33589618981`。[verify.py](./double-model-20261230/verify.py)逐项比较实测输出与日志，检查定理名和基础公理依赖。5 份 Lean 源码共 39 条局部定理，另有 3 份精确程序。

| 源码 | 实际记录 | 范围 |
|---|---|---|
| [ModelWeight.lean](./double-model-20261230/ModelWeight.lean) | [modelweightlean.log](./double-model-20261230/modelweightlean.log) | 最高权和整除，7 条 |
| [swap65.py](./double-model-20261230/swap65.py) | [swap.log](./double-model-20261230/swap.log) | 末端交换 |
| [EvenFace.lean](./double-model-20261230/EvenFace.lean) | [evenfacelean.log](./double-model-20261230/evenfacelean.log) | 奇偶与端点，8 条 |
| [leading65.py](./double-model-20261230/leading65.py) | [leading.log](./double-model-20261230/leading.log) | 首项递推 |
| [AxisChain.lean](./double-model-20261230/AxisChain.lean) | [axischainlean.log](./double-model-20261230/axischainlean.log) | 轴次数链，8 条 |
| [axischain65.py](./double-model-20261230/axischain65.py) | [axischain.log](./double-model-20261230/axischain.log) | 有限链和小块枚举 |
| [BlockBudget.lean](./double-model-20261230/BlockBudget.lean) | [blockbudgetlean.log](./double-model-20261230/blockbudgetlean.log) | 分歧预算，9 条 |
| [EndWeight.lean](./double-model-20261230/EndWeight.lean) | [endweightlean.log](./double-model-20261230/endweightlean.log) | 等模线端点和次数，7 条 |

[论文](./double-model-20261230/book.pdf)经三次 XeLaTeX 编译，共 86 页。核对 G3808a 至 G3887b 共 160 个小节的位置，另抽查 7 页排版。PDF 的 SHA-256 为 `20c6cafb8672e6555ada88acc832389036d5b9ff8668a96c77aeae88ed9fea6b`。

[previous.expected](./double-model-20261230/previous.expected)是 `replay65.py --previous` 要求的第 10–64 卷递归链**预期**输出。本节记录的两轮仅为第 65 卷。历史默认链已经实测至第 61 卷，第 62 卷重放在途。计算和局部定理均未验证整套几何推导。

## 第六十四卷 · 两轮本卷实测

仓库根，启用断言，Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 和对应 Mathlib。下列两次调用均以零退出，第二次重新计算完整本卷并核对第一次汇总。

```text
python -B research/split-scales-20261230/verify.py
python -B research/split-scales-20261230/replay64.py
```

[首次汇总](./split-scales-20261230/verify.log)的 SHA-256 为 `4d1b322875cf71f1613e19fe2c4492a173e393fda5d708b4723677ce18cb3d28`，[第二次输出](./split-scales-20261230/replay.log)为 `ef384889d68dfb914f20d3e4bee9f1b69859b1c24e5d74650bd4aaef9374e5c9`，均按 UTF-8 和 LF 计算。另行核算各自所列文件的摘要。[verify.py](./split-scales-20261230/verify.py)检查 4 份程序和 6 份 Lean 源码的实际输出，33 条局部定理逐名核对基础依赖，拒绝占位和新公理。未形式化一般几何推导。

| 源码 | 实际记录 | 范围 |
|---|---|---|
| [SupportStep.lean](./split-scales-20261230/SupportStep.lean) | [supportlean.log](./split-scales-20261230/supportlean.log) | 6 条，活动片预算与后继 |
| [LastMixed.lean](./split-scales-20261230/LastMixed.lean) | [lastmixedlean.log](./split-scales-20261230/lastmixedlean.log) | 5 条，混合节点整数分配 |
| [families64.py](./split-scales-20261230/families64.py) | [families.log](./split-scales-20261230/families.log) | 末次分裂的算术条件 |
| [cost64.py](./split-scales-20261230/cost64.py) | [cost.log](./split-scales-20261230/cost.log) | 负后继分组与费用 |
| [NegativeBound.lean](./split-scales-20261230/NegativeBound.lean) | [negativelean.log](./split-scales-20261230/negativelean.log) | 6 条，横截指数和极点预算 |
| [weights64.py](./split-scales-20261230/weights64.py) | [weights.log](./split-scales-20261230/weights.log) | 两色交数筛 |
| [BothWeights.lean](./split-scales-20261230/BothWeights.lean) | [bothlean.log](./split-scales-20261230/bothlean.log) | 3 条，等权及实权行列式 |
| [TerminalWindow.lean](./split-scales-20261230/TerminalWindow.lean) | [windowlean.log](./split-scales-20261230/windowlean.log) | 6 条，终式间隔、极阶和等号 |
| [rootpart64.py](./split-scales-20261230/rootpart64.py) | [rootpart.log](./split-scales-20261230/rootpart.log) | 根组反例与仿射换元 |
| [TwoCharts.lean](./split-scales-20261230/TwoCharts.lean) | [twochartslean.log](./split-scales-20261230/twochartslean.log) | 7 条，两图宽度与端点不等式 |

[replay64.py](./split-scales-20261230/replay64.py)追加 `--previous` 会调用第 63 卷的原生递归。[previous.expected](./split-scales-20261230/previous.expected)由上卷记录推得。写入本段时，第 10–61 卷默认整链已通过，至第 62 卷的递归仍在运行，后续各卷已各自单独实测。默认链不包含历史可选的大型计算。

[make_chapters.py](./split-scales-20261230/make_chapters.py)和[book.tex](./split-scales-20261230/book.tex)生成[86 页中文论文](./split-scales-20261230/book.pdf)，SHA-256 为 `581b7f3914366c708a1c20beb44d115d2c1f736028a547b20f7ce6d48a9096df`。80 章 160 个小节按页匹配，抽查第 1、2、39、80、85、86 页，末两次 XeLaTeX 编译无缺字、溢出、未定义命令或排版警告。

## 第 10–61 卷原生递归重放补记 · 2026 年 12 月 30 日 UTC

本次在仓库根实际执行 `python -B research/terminal-covers-20261229/replay61.py --previous`，保留原生子进程链，退出码为零。[实际输出](./pencil-monodromy-20261229/previous.log)与此前保留的[预期值](./pencil-monodromy-20261229/previous.expected)按 UTF-8、LF 逐字一致。实测 SHA-256 为 `a81235f37defe8845e73527e5f13876ebdd16211091d52776ba516a6251f3245`。再次读取实际输出中引用的各个文件并核对各行摘要。该记录只覆盖默认历史链，不包含全部可选大型实验，也不验证几何推理。下方各卷原有的进行中状态按写入时间保留。

## 第六十三卷 · 本卷两次实测

仓库根，Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 和对应 Mathlib，启用断言，以下两次均以零退出。第二条实际重跑全部本卷程序。

```text
python -B research/intermediate-orbits-20261229/verify.py
python -B research/intermediate-orbits-20261229/replay63.py
```

[首次汇总](./intermediate-orbits-20261229/verify.log)的 UTF-8、LF 摘要为 `7f8cde6000ebcb4454501a70bd3b50a24b548126d6de4f824fd7167bfb1d5628`。[第二次输出](./intermediate-orbits-20261229/replay.log)为 `1252d2b2de7a8ff7721b1fac6f3e5f8936dd6f22707f5cb13226d0fa6251730b`。已独立重算所引文件的 SHA-256。[verify.py](./intermediate-orbits-20261229/verify.py)检查 35 条局部定理的名字、依赖和输出，限定为标准基础依赖，拒绝占位或新增公理。以下程序均不验证整体几何。

| 源码 | 实际输出 | 核对范围 |
|---|---|---|
| [double63.py](./intermediate-orbits-20261229/double63.py) | [double.log](./intermediate-orbits-20261229/double.log) | 两片支撑的交数恒等式和权 |
| [PairIndex.lean](./intermediate-orbits-20261229/PairIndex.lean) | [pairlean.log](./intermediate-orbits-20261229/pairlean.log) | 5 条。邻接和与不等式差额 |
| [OrbitOrders.lean](./intermediate-orbits-20261229/OrbitOrders.lean) | [orderslean.log](./intermediate-orbits-20261229/orderslean.log) | 3 条。两片及三片的次数限制 |
| [FiveEnds.lean](./intermediate-orbits-20261229/FiveEnds.lean) | [fivelean.log](./intermediate-orbits-20261229/fivelean.log) | 6 条。五片与端点算术 |
| [orders63.py](./intermediate-orbits-20261229/orders63.py) | [orders.log](./intermediate-orbits-20261229/orders.log) | 低次数置换和整数核对 |
| [TripleCounts.lean](./intermediate-orbits-20261229/TripleCounts.lean) | [triplelean.log](./intermediate-orbits-20261229/triplelean.log) | 5 条。三元组 Hodge 系数与费用 |
| [GroupedEnds.lean](./intermediate-orbits-20261229/GroupedEnds.lean) | [grouplean.log](./intermediate-orbits-20261229/grouplean.log) | 6 条。公共高度和多色算术 |
| [triple63.py](./intermediate-orbits-20261229/triple63.py) | [triple.log](./intermediate-orbits-20261229/triple.log) | 秩零局部计数与二元权平均 |
| [braid63.py](./intermediate-orbits-20261229/braid63.py) | [braid.log](./intermediate-orbits-20261229/braid.log) | 九片与四点 Hurwitz 作用 |
| [TwistAction.lean](./intermediate-orbits-20261229/TwistAction.lean) | [twistlean.log](./intermediate-orbits-20261229/twistlean.log) | 5 条。换位与整圈转动 |
| [LastSplit.lean](./intermediate-orbits-20261229/LastSplit.lean) | [lastlean.log](./intermediate-orbits-20261229/lastlean.log) | 5 条。末次带负后继的分裂 |
| [parents63.py](./intermediate-orbits-20261229/parents63.py) | [parents.log](./intermediate-orbits-20261229/parents.log) | 倒推树与十八次剩余项 |

[replay63.py](./intermediate-orbits-20261229/replay63.py)加 `--previous` 会先调用第 62 卷的递归模式。[previous.expected](./intermediate-orbits-20261229/previous.expected)只按上卷的预期记录和上卷实测汇总计算。写入本段时已经实测到第 60 卷的原生递归，第 61 卷启动的递归仍在执行。第 62、63 卷单独实测。各卷另设的可选大型实验不在该默认链内。

[make_chapters.py](./intermediate-orbits-20261229/make_chapters.py)从 Markdown 生成 80 章，[book.tex](./intermediate-orbits-20261229/book.tex)以 XeLaTeX 编译。[86 页中文论文](./intermediate-orbits-20261229/book.pdf)的 SHA-256 为 `d775ad764fc6804dab844e8540648266fac04503392d75e6edf34fb6ebdeca06`。80 章、160 个小节已逐页匹配，抽看第 1、2、39、83、86 页，末两次编译无缺字、未定义命令、溢出或排版警告。

## 第六十二卷 · 本卷实测和上卷递归分开记录

在仓库根、Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 和对应 Mathlib 环境下，保持 Python 断言启用，先后独立执行以下入口，均以零退出。第二条再次执行各项，并逐字比较第一条的汇总记录。

```text
python -B research/pencil-monodromy-20261229/verify.py
python -B research/pencil-monodromy-20261229/replay62.py
```

[首次输出](./pencil-monodromy-20261229/verify.log)的 UTF-8、LF 摘要为 `d3044f93579a1dfb7b67a11c729b80435c715cb6176e88f050fa8e7ac26b4547`，[本卷重放输出](./pencil-monodromy-20261229/replay.log)为 `7b71291bb331efd2f264b67913aa815c7e7e5a8a33b83be4ae7ffb388df015a0`。另按记录中列出的文件逐一重新计算 SHA-256。[verify.py](./pencil-monodromy-20261229/verify.py)检查 37 个局部声明与对应的公理依赖输出，允许标准 Lean 基础依赖，拒绝证明占位与自行引入的公理。未形式化整体几何。四个 Python 文件仅检验所列条件。

| 源码 | 实际输出 | 作用 |
|---|---|---|
| [NormalReach.lean](./pencil-monodromy-20261229/NormalReach.lean) | [normallean.log](./pencil-monodromy-20261229/normallean.log) | 4 条。共轭路径和块像 |
| [CyclicRoots.lean](./pencil-monodromy-20261229/CyclicRoots.lean) | [cycliclean.log](./pencil-monodromy-20261229/cycliclean.log) | 5 条。局部循环作用限制 |
| [radial62.py](./pencil-monodromy-20261229/radial62.py) | [radial.log](./pencil-monodromy-20261229/radial.log) | 自由坐标中的方向与根 |
| [TriangleBound.lean](./pencil-monodromy-20261229/TriangleBound.lean) | [trianglelean.log](./pencil-monodromy-20261229/trianglelean.log) | 5 条。三值与正亏量次数界 |
| [sphere62.py](./pencil-monodromy-20261229/sphere62.py) | [sphere.log](./pencil-monodromy-20261229/sphere.log) | 球面群本原作用，参照 G3627–3629 |
| [DirectionOne.lean](./pencil-monodromy-20261229/DirectionOne.lean) | [directionlean.log](./pencil-monodromy-20261229/directionlean.log) | 4 条。特殊方向重合的整数排除 |
| [twofixed62.py](./pencil-monodromy-20261229/twofixed62.py) | [twofixed.log](./pencil-monodromy-20261229/twofixed.log) | 只固定两根时的次数与亏格 |
| [DiskGenus.lean](./pencil-monodromy-20261229/DiskGenus.lean) | [disklean.log](./pencil-monodromy-20261229/disklean.log) | 5 条。平面分量、遗忘映射及轴界 |
| [AffineBudget.lean](./pencil-monodromy-20261229/AffineBudget.lean) | [affinelean.log](./pencil-monodromy-20261229/affinelean.log) | 7 条。费用下降、接点及交数 |
| [RiccatiCross.lean](./pencil-monodromy-20261229/RiccatiCross.lean) | [riccatilean.log](./pencil-monodromy-20261229/riccatilean.log) | 4 条。Riccati 交比微分 |
| [projective62.py](./pencil-monodromy-20261229/projective62.py) | [projective.log](./pencil-monodromy-20261229/projective.log) | 五行矩阵、换元和特化反例 |
| [RegularKernel.lean](./pencil-monodromy-20261229/RegularKernel.lean) | [regularlean.log](./pencil-monodromy-20261229/regularlean.log) | 3 条。固定子群和核的传递性 |

第 10–60 卷实际递归重放的结论见下方补记。[replay62.py](./pencil-monodromy-20261229/replay62.py)的 `--previous` 会调用上卷的 `replay61.py --previous`。[previous.expected](./pencil-monodromy-20261229/previous.expected)是按已验证的上卷历史预期及本卷之前第 61 卷 `verify.log` 计算的预期摘要。此次从第 61 卷启动的原生递归在本段写入时仍在运行，不将其提前列为通过。默认递归入口不等于所有可选大型实验。

[make_chapters.py](./pencil-monodromy-20261229/make_chapters.py)从 80 篇 Markdown 生成正文。以 XeLaTeX 编译[book.tex](./pencil-monodromy-20261229/book.tex)至目录稳定，[86 页论文](./pencil-monodromy-20261229/book.pdf)的 SHA-256 为 `f0ea8437918adc55afbe7b851b83791990a7c45c532b12b793449e32a760cdb3`。共 80 个正文章、160 个小节，已逐项核对对应页。定稿另抽看第 1、5、35、62、69、79、86 页，末三次编译无缺字、溢出、未定义命令或排版警告。

## 第六十一卷补记 · 第 10–60 卷实际递归重放完成

在分支 `research/20261229-contracted-lines` 完成 `python -B research/axis-20261229/replay60.py --previous`。2026 年 12 月 29 日（UTC）确认退出码零。[真实输出](./terminal-covers-20261229/previous.log) 与[事先写入的预期输出](./terminal-covers-20261229/previous.expected) 逐字相同，按 UTF-8、LF 取 SHA-256 为 `040986b3b99ca52c61c42cb0d318931e78dbafd2d233ffd77c30b4c2a43420d4`。另读取实际输出中的各目标路径，分别计算日志摘要匹配。此前标注的未完成状态保留作历史断点。这里只确认默认验证链，未将所有可选计算纳入。第 61 卷本身的 `verify.py` 和默认 `replay61.py` 已分别运行，不能把分段执行描述成当时已执行了第 61 卷 `--previous` 整条命令。

## 第六十一卷 · 复算范围与核验断点

在仓库根以 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 与对应 Mathlib，保持断言启用，依次执行以下两个入口，均以零退出。第二次重新运行各文件并比较汇总输出。

```text
python -B research/terminal-covers-20261229/verify.py
python -B research/terminal-covers-20261229/replay61.py
```

[逐份验证记录](./terminal-covers-20261229/verify.log) 按 UTF-8、LF 取 SHA-256 为 `7562536cfaeff57dbd64c9927dd71839efc1345a4b6a2de033dc93c018eb9779`。[本卷重放记录](./terminal-covers-20261229/replay.log) 的摘要为 `f5086cba73944860209cdb690238e1109e72635a423effadd345dd5a05e4422b`。[verify.py](./terminal-covers-20261229/verify.py) 核对每条定理与 `#print axioms` 的名字、数量及输出，只接受无公理或标准 Lean 基础项 `propext`、`Classical.choice`、`Quot.sound`。未覆盖全部解析延拓、几何归约和中间域推导。

| 源码 | 实际输出 | 覆盖范围 |
|---|---|---|
| [small61.py](./terminal-covers-20261229/small61.py) | [small.log](./terminal-covers-20261229/small.log) | 小参数表、轮换型和本原性 |
| [TerminalRange.lean](./terminal-covers-20261229/TerminalRange.lean) | [rangelean.log](./terminal-covers-20261229/rangelean.log) | 5 条。内层次数与小表界 |
| [lifts61.py](./terminal-covers-20261229/lifts61.py) | [lifts.log](./terminal-covers-20261229/lifts.log) | 首式和回程平移 |
| [independent61.py](./terminal-covers-20261229/independent61.py) | [independent.log](./terminal-covers-20261229/independent.log) | 独立枚举有标号三元组 |
| [ShiftGauge.lean](./terminal-covers-20261229/ShiftGauge.lean) | [gaugelean.log](./terminal-covers-20261229/gaugelean.log) | 7 条。相对平移与原点变换 |
| [columns61.py](./terminal-covers-20261229/columns61.py) | [columns.log](./terminal-covers-20261229/columns.log) | 三固定列的全部小单射 |
| [FiveColumns.lean](./terminal-covers-20261229/FiveColumns.lean) | [columnslean.log](./terminal-covers-20261229/columnslean.log) | 7 条。五列检测、分划与传递性 |
| [simultaneous61.py](./terminal-covers-20261229/simultaneous61.py) | [simultaneous.log](./terminal-covers-20261229/simultaneous.log) | 同步平移的群阶 |
| [TerminalShifts.lean](./terminal-covers-20261229/TerminalShifts.lean) | [terminallean.log](./terminal-covers-20261229/terminallean.log) | 4 条。底圈和差向量 |
| [CrossBounds.lean](./terminal-covers-20261229/CrossBounds.lean) | [crosslean.log](./terminal-covers-20261229/crosslean.log) | 9 条。四个整数与最大重数下界 |
| [cross61.py](./terminal-covers-20261229/cross61.py) | [cross.log](./terminal-covers-20261229/cross.log) | 临界参数与各轴整数核算 |
| [SameWeight.lean](./terminal-covers-20261229/SameWeight.lean) | [samelean.log](./terminal-covers-20261229/samelean.log) | 7 条。零权、极点和轴外次数 |
| [ProjectiveEnd.lean](./terminal-covers-20261229/ProjectiveEnd.lean) | [projlean.log](./terminal-covers-20261229/projlean.log) | 5 条。射影分母及外积下界 |
| [projective61.py](./terminal-covers-20261229/projective61.py) | [projective.log](./terminal-covers-20261229/projective.log) | 两个外积及倒序导数 |
| [ContactBudget.lean](./terminal-covers-20261229/ContactBudget.lean) | [contactlean.log](./terminal-covers-20261229/contactlean.log) | 7 条。接触阶下的整数组合 |
| [contact61.py](./terminal-covers-20261229/contact61.py) | [contact.log](./terminal-covers-20261229/contact.log) | 400817 组参数和接触项的必要性 |
| [twocol61.py](./terminal-covers-20261229/twocol61.py) | [twocol.log](./terminal-covers-20261229/twocol.log) | 两固定列的 45060 个单射 |
| [TwoAnchors.lean](./terminal-covers-20261229/TwoAnchors.lean) | [twolean.log](./terminal-covers-20261229/twolean.log) | 7 条。立方、成对命中和五点乘积 |

[replay61.py](./terminal-covers-20261229/replay61.py) 的 `--previous` 分支调用第 60 卷的 `replay60.py --previous`，覆盖第 10–60 卷默认链。[上卷预期输出](./terminal-covers-20261229/previous.expected) 由第 60 卷已存的 [previous.log](./axis-20261229/previous.log) 和 [verify.log](./axis-20261229/verify.log) 分别取摘要得到，单独标为预期值。此前一次递归未加载所需的 python-flint，补入包路径后另一次在第 19 卷 `quintic19.py` 进程异常退出，另有会话中断。该程序单独重算的两个 $15355\times13681$ 矩阵均列满秩，69 行输出摘要为 `3fe2c4583efb3e953ae9b993b05bec4a4074269c0e675435622d0fc599e8afe9`，与原件一致。本次第 60 卷的递归重放已越过该项并进入第 24 卷。截至本段提交，尚未把此次递归列为完成。历史验证未覆盖所有可选的大型实验。

[make_chapters.py](./terminal-covers-20261229/make_chapters.py) 生成分章，在本卷目录用 XeLaTeX 编译 [book.tex](./terminal-covers-20261229/book.tex) 至目录稳定。[论文 PDF](./terminal-covers-20261229/book.pdf) 共 101 页，SHA-256 为 `1b813354b68ffde0384a4455ec488f022d88ece8e1b36d0aafa167b5cd6c6a0f`。检查了 95 个目录章和 190 个小节对应页面，抽看第 1、2、33、92、97、101 页。定稿未见空白页、缺字、溢出或未定义命令。

## 第六十卷的核验 · 2026-12-29

以 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 和对应的 Mathlib，保持断言启用，在仓库根实际执行以下三个入口，均以零退出。

```text
python -B research/five-terms-20261229/replay59.py --previous
python -B research/axis-20261229/verify.py
python -B research/axis-20261229/replay60.py
```

第一条为第 10–59 卷完整默认递归重放，含第 58 卷的补充脚本。实际输出存于 [previous.log](./axis-20261229/previous.log)，按 UTF-8、LF 取 SHA-256 为 `506574ad1986533e4a1d8ec5c8a73a7a02bdcb139547126f8867ae156c88aa1d`。另逐个复核它引用的三份文本摘要。此前的分段重放另有记录。这里未运行前卷全部可选大型实验。

后两条分别逐份验证本卷与通过入口再核对汇总输出。[verify.log](./axis-20261229/verify.log) 的 SHA-256 为 `e2eafae65b167c781c8d98e40a482ac456b64ae0dac128b4605a87e4dc219143`。若要一次串联，运行 [replay60.py](./axis-20261229/replay60.py) 并加 `--previous`。本次前卷递归和本卷分别执行。

| 文件 | 输出 | 检查项目 |
|---|---|---|
| [moments60.py](./axis-20261229/moments60.py) | [moments.log](./axis-20261229/moments.log) | 反解、五矩以及 $3\le R\le16$ 的有理多项式复算 |
| [AxisCubic.lean](./axis-20261229/AxisCubic.lean) | [axislean.log](./axis-20261229/axislean.log) | 9 条。严格区间、符号和排除末步 |
| [AxisMoments.lean](./axis-20261229/AxisMoments.lean) | [mlean.log](./axis-20261229/mlean.log) | 4 条。矩递推、三次消元及多标记代数 |
| [TerminalBlocks.lean](./axis-20261229/TerminalBlocks.lean) | [blockslean.log](./axis-20261229/blockslean.log) | 9 条。分块、旋转和伴随次数 |
| [blocks60.py](./axis-20261229/blocks60.py) | [blocks.log](./axis-20261229/blocks.log) | 小置换输入及八次极限覆盖 |
| [isolate60.py](./axis-20261229/isolate60.py) | [isolate.log](./axis-20261229/isolate.log) | 3810 个单射与三次交换子 |
| [BlockTransport.lean](./axis-20261229/BlockTransport.lean) | [transportlean.log](./axis-20261229/transportlean.log) | 6 条。对应、等价类分离和自同构阶 |
| [transport60.py](./axis-20261229/transport60.py) | [transport.log](./axis-20261229/transport.log) | 五个四十八片的抽象群阶 |
| [EdgePowers.lean](./axis-20261229/EdgePowers.lean) | [edgelean.log](./axis-20261229/edgelean.log) | 9 条。行列式、临界方程及一般次数矛盾 |
| [edge60.py](./axis-20261229/edge60.py) | [edge.log](./axis-20261229/edge.log) | 符号外积、重根和 475713 组整数核查 |
| [review60.py](./axis-20261229/review60.py) | [review.log](./axis-20261229/review.log) | 两轴取值、Hessian、齐次次数与割线代换 |

[verify.py](./axis-20261229/verify.py) 对 37 条定理逐条检查名称与 `#print axioms` 的实际输出。结果为不依赖公理或仅依赖标准 Lean 基础项。形式化未覆盖积分延拓、终式恢复、群作用全部构造或代数曲面几何。有限例的通过不能替代全称命题的证明。

用 [make_chapters.py](./axis-20261229/make_chapters.py) 生成分章，在本卷目录以 XeLaTeX 编译 [book.tex](./axis-20261229/book.tex) 到目录稳定。[论文 PDF](./axis-20261229/book.pdf) 共 86 页。逐页检查 81 章和 162 个小节编号，抽看定稿的 8 页。未见缺字、越界、空白页或未定义命令。PDF 的 SHA-256 为 `880839c5904174676bc9e69612f6e34d734c08098cb97484ade1fc8ecd68b24a`。

## 第五十九卷的核验 · 2026-12-29

环境沿用前卷。已使用 Python 3.12.16、SymPy 1.14.0、Lean 4.37.1 及对应 Mathlib。保持断言启用。在仓库根分别运行过以下三个入口，均以退出码零结束。

```text
python -B research/contracted-lines-20261229/replay58.py --previous
python -B research/five-terms-20261229/verify.py
python -B research/five-terms-20261229/replay59.py
```

第一条是第 10–58 卷的默认原生递归链，输出归档于 [previous.log](./five-terms-20261229/previous.log)，逐行复核其所引四个文件的 SHA-256。该文本按 UTF-8 和 LF 计的摘要为 `a40fc2fa00423e2771224ccb14125c57a7a760ef47cce585b96be4007967c341`。它与此前第 10–57 卷分段重放是两项独立的执行记录。

第二条逐份重跑下表并核对每份输出，见 [verify.log](./five-terms-20261229/verify.log)。第三条另含第 58 卷的[补充脚本](./contracted-lines-20261229/supplement58.py)，其对照日志摘要为 `c35f3e74645bb66ea2cab1cdccdadfa29ed56eb6fa3aa7271eb4147252d2a634`。本卷汇总日志摘要为 `c2893510feff8f401059cc41de4127651597d38c7d08884c481a09874cb88a37`。今后可运行 `replay59.py --previous` 将第一、三条连起来。本次两段分别执行，未重复启动串联版本，未启用前卷所有可选大型实验。

| 精确脚本和输出 | Lean 文件和输出 | 实际覆盖 |
|---|---|---|
| [intersections59.py](./five-terms-20261229/intersections59.py)、[intersections.log](./five-terms-20261229/intersections.log) | [CriticalLength.lean](./five-terms-20261229/CriticalLength.lean)、[lengthlean.log](./five-terms-20261229/lengthlean.log) | 11 条定理。梯度代数、分量交数和既约分数，含长度三的非约化例。 |
| [endpoint59.py](./five-terms-20261229/endpoint59.py)、[endpoint.log](./five-terms-20261229/endpoint.log) | [EndpointDegrees.lean](./five-terms-20261229/EndpointDegrees.lean)、[endpointlean.log](./five-terms-20261229/endpointlean.log) | 12 条定理。端点、投影、次数和两种剩余整数情形。 |
| [pyramid59.py](./five-terms-20261229/pyramid59.py)、[pyramid.log](./five-terms-20261229/pyramid.log) | [Pyramid.lean](./five-terms-20261229/Pyramid.lean)、[pyramidlean.log](./five-terms-20261229/pyramidlean.log) | 12 条定理。高阶递推、Hessian、消失阶不等式和交叉次数。 |

逐条比对 35 个定理名及其 `#print axioms` 输出，只出现标准 Lean 基础依赖。全体程序都没有形式化 Newton 多面体、非固有值曲线和全部赋值几何。详见 [G3348](./five-terms-20261229/length59.md)、[G3375](./five-terms-20261229/checks59.md) 和 [G3391](./five-terms-20261229/pyramidcheck59.md)。

运行 [make_chapters.py](./five-terms-20261229/make_chapters.py) 后，在本卷目录用 XeLaTeX 编译 [book.tex](./five-terms-20261229/book.tex) 至目录稳定。[PDF](./five-terms-20261229/book.pdf) 共 66 页，逐页核对 61 章的 122 个小节编号，抽看 7 页渲染。最终日志未见缺字、越界和未定义命令。PDF 的 SHA-256 为 `f46e716d6d5541c8005051bec12ce7f21f370df369d2f2bdb3001e5a61d1a726`。

## 第五十八卷的核验 · 2026-12-29

在仓库根使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5 及 Lean 4.37.1 配套 Mathlib。保持断言启用，Lean 在 PATH 中，LEAN_PATH 指向已编译的 Mathlib。先运行以下两条命令。

```text
python -B research/contracted-lines-20261229/replay58.py
python -B research/contracted-lines-20261229/supplement58.py
```

两条均已分别实际运行并与日志对照。第一条核对[十组 Python 输出](./contracted-lines-20261229/verify.log)、[79 条 Lean 引理](./contracted-lines-20261229/lean.log)及[13 条商点与块作用引理](./contracted-lines-20261229/blockslean.log)。第二条复核[历史摘要](./contracted-lines-20261229/links58.py)、[矩形精算](./contracted-lines-20261229/powercheck.log)、[27 条矩形引理](./contracted-lines-20261229/poweredlean.log)、[指数与赋值计算](./contracted-lines-20261229/fourterms.log)和[13 条局部引理](./contracted-lines-20261229/fourlean.log)，见[补充输出](./contracted-lines-20261229/supplement.log)。

- [ContractedLines.lean](./contracted-lines-20261229/ContractedLines.lean)、[BlockBounds.lean](./contracted-lines-20261229/BlockBounds.lean)、[PoweredRectangle.lean](./contracted-lines-20261229/PoweredRectangle.lean) 和 [FourTerms.lean](./contracted-lines-20261229/FourTerms.lean) 合计 132 条。逐条核对公理报告，只使用 Lean 标准基础中的 propext、Classical.choice、Quot.sound 或其子集。未使用证明占位。未形式化整个代数几何论证。
- [powercheck58.py](./contracted-lines-20261229/powercheck58.py) 对 511875 组次数数据检验数值筛选，7469 组通过放宽后的界。[fourterms58.py](./contracted-lines-20261229/fourterms58.py) 核对 286 个满秩矩阵样本，四种排列各检查 15360、20640、48960、24480 组允许的轴上取阶。通过的数值数据不代表可实现的多项式映射。
- [chain58.py](./contracted-lines-20261229/chain58.py) 分段历史核对已贯通第十至五十七卷。先递归运行第十至十八卷，再逐卷运行第十九至三十四卷。第三十五卷中断后分段重试至第四十三卷。第四十四卷曾因环境和暂停中断。续跑前核对第 43 卷摘要 `262188a61530aabb55e2f853f05662a63e41a16cc9951b3dbcea15793cbba5c7`，从 `--start 44` 正常执行至第五十七卷。[40 条摘要](./contracted-lines-20261229/segments.log) 只汇集实际成功的输出。逐一核对下一卷保存的输入及内层摘要，终值为 [previous.log](./contracted-lines-20261229/previous.log) 的 `8d18f21ede31d7346ea1e5a9cb7f91846620d49824ee593f9efa381343ae6108`。单独执行 `links58.py` 只读摘要，附加 `--run` 才从头执行分段程序。本条记录不代表一次递归调用通过，也不含可选的大规模任务。
- [论文](./contracted-lines-20261229/book.pdf) 的生成顺序为 `make_chapters.py` 后在卷目录用 XeLaTeX 禁用 shell escape 编译至目录稳定。154 页，147 章，294 小节。按页提取文本核对编号，抽查封面、目录、公式及 G3275 的更正页。最后三次目录摘要相同，日志无缺字、溢出或排版警告。PDF 的 SHA-256 为 `be6c428c3a14ec5b764978bb3b13d97ee414e58e6035036b00310bf22ad3e3d8`。

## 第五十七卷的核验 · 2026-12-29

在仓库根执行 `python -B research/projection-gap-20261228/replay57.py`，或加 `--previous` 串联第十至第五十六卷的常规检查。沿用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5 和 Lean 4.37.1 配套 Mathlib。Lean 可执行文件须在 PATH，Mathlib 已编译并可由 LEAN_PATH 找到。勿关闭断言。

- [八个脚本的输出摘要](./projection-gap-20261228/verify.log)与[69 条定理的公理报告](./projection-gap-20261228/lean.log)已实际重算并逐字比对。[Lean 源码](./projection-gap-20261228/ProjectionGap.lean) 的报告仅含 propext、Classical.choice、Quot.sound 的子集。没有对全部复曲面、外部定理或相位分析做形式化。
- [各组极阶](./projection-gap-20261228/polecost57.py)、[终式与三次消元](./projection-gap-20261228/cubic57.py)、[小盘整数条件](./projection-gap-20261228/smalldisk57.py)及[曲面模型](./projection-gap-20261228/model57.py)核验中间计算。[多项式切线族](./projection-gap-20261228/sweep57.py)、[射影极点](./projection-gap-20261228/dual57.py)和[直线族](./projection-gap-20261228/incidence57.py)检查微分恒等式、阶及有限整数端点。
- [两标记脚本](./projection-gap-20261228/phase57.py)在有理数域核对偶数 l=2 至 20 的互素性，模 1000003 保次数核对偶数 l=2 至 192，另检查有理三角界。全体偶数的论证见 G3154–3156。脚本只对 K=2 的 15540 组整数作有限核查。
- 首次串联重放在后段以非零状态退出，外层异常没有保留内层原因。第 48 至 56 卷分别执行各自的重放入口均通过。将实际输出与各卷上一份记录的摘要合并，逐项核对第 49 至 56 卷中的承接文件，包含第 53 卷单独命名的 history.log。当前 previous.log 为按此方法核实的期望输出。整链重跑须取得完整成功记录后另行登记。
- [排版脚本](./projection-gap-20261228/make_chapters.py)在本卷目录生成 115 个排版片段，随后以 XeLaTeX 编译 [ctexbook 源文件](./projection-gap-20261228/book.tex)至目录稳定。核实 115 章、229 节和 121 页，未报缺字或公式超宽。两次独立目录生成的 PDF 逐字节一致，SHA-256 为 `bd221aad0a4a92f88acb2de3bb6a4669b735060d96d1d953284ea7fc3ea10871`。检查原有七个 ZIP 与四个嵌套包的 CRC，保留原始文件。

## 第五十六卷 · 2026-12-28

在仓库根使用 python -B research/local-fibres-20261227/replay56.py。所需版本为 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5，Lean 4.37.1 及对应 Mathlib。开启断言，设置 LEAN_PATH 使其能找到 Mathlib 及依赖。

- [常规检查](./local-fibres-20261227/verify.py)逐字比较九个输出，摘要见 [验证日志](./local-fibres-20261227/verify.log)。incidence 检查 8445 个拼接图，edgecoeff 检查 13959 组系数，lifted 复算置换词，powers 和 directions 检查不同幂、分区和严格损失。
- nodes 与 signednodes 对 G3034 所列范围的 42255 组进行检查。其中 1089 组不满足次数界，154 组进一步被公因数排除，41012 组通过单层条件。smallbase 复算小分母表，crosswidth 检查 42555 个宽度恒等式样本及第二层表。原输出各自单列。有限表只说明指定范围，手证消元见 G3060–3061、G3064–3067。
- [形式证明](./local-fibres-20261227/LocalFibres.lean)有 62 条定理，[逐项依赖](./local-fibres-20261227/lean.log)仅涉及 propext、Classical.choice、Quot.sound 的子集。复核包括多项式分裂、代数消元、整除和次数关系，未形式化整个猜想。
- 加 --previous 串联第十至五十五卷。本轮另从第五十五卷重放含前卷的整条常规验证链，记录在 [previous.log](./local-fibres-20261227/previous.log)。 加长计算、历史上的大矩阵和全部外部输入没有全部重跑。
- 在本卷目录运行 python -B make_chapters.py，再用 XeLaTeX 编译 book.tex 两次。最终 PDF 为 183 页，逐项检查 G2894–3068 的编号并抽查封面、长公式、含数学符号的章名和卷末。未见缺字或公式越出行框。

## 第五十五卷 · 2026-12-27

仓库根运行 python -B research/laurent-moments-20261227/replay55.py，启用断言并设置匹配 Mathlib 的 LEAN_PATH。环境为 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1。

- [合并重放](./laurent-moments-20261227/replay.log)通过，比较 [九程序结果](./laurent-moments-20261227/verify.log) 及 [形式化日志](./laurent-moments-20261227/lean.log)。[54 条 Lean 定理](./laurent-moments-20261227/LaurentMoments.lean)覆盖受迫尾项、有限群位移、块大小不等式、形式层微分与留数恒等式、逐端公因数和平方整除等。只用标准逻辑基础。覆盖空间、解析极限、有限群分类与一般形式延拓的全部步骤仍需手证。
- [381024 组两项测试](./laurent-moments-20261227/edges.log)、[置换及提升](./laurent-moments-20261227/monodromy.log)、[154 个柱面样本](./laurent-moments-20261227/cylinder.log)与 [单根侧伴随](./laurent-moments-20261227/companion.log) 检查原函数、群阶和亏格。[两根双次数](./laurent-moments-20261227/double.log)、[三根分裂](./laurent-moments-20261227/splitting.log)、[342490 次块大小检验](./laurent-moments-20261227/blocks.log) 检查交数、分裂位置和同块条件。
- [五组 51 层](./laurent-moments-20261227/jets.log)独立解原始线性系统。[4228 个角度系统](./laurent-moments-20261227/terminal.log)在商前解同余，商后跟踪 887862 个点。相应程序均为有限检验。本轮先单独核对第五十四卷常规重放，与既存输出一致。前卷串联的新一轮重放另行计时，不计入本卷已通过项目。 --previous 调用上卷的串联入口，--independent 和 --tenmillion 保留第五十四卷的附加计算。--extended 保留第五十三卷选项。
- [中文论文](./laurent-moments-20261227/book.pdf)为 169 页，由 make_chapters.py 和 XeLaTeX 生成，SOURCE_DATE_EPOCH=1798329600。全部 162 章核查文本，检查封面、系数表、两处修正下标、整除公式及卷末页面。未见缺字、未定义引用或溢出。

## 第五十四卷 · 2026-12-27

仓库根运行 `python -B research/synchronized-blocks-20261227/replay54.py`。启用断言，设置匹配 Mathlib 的 LEAN_PATH。本轮为 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1。

- [合并重放](./synchronized-blocks-20261227/replay.log) 比较 [九个程序](./synchronized-blocks-20261227/verify.log) 和 [Lean 的逐条输出](./synchronized-blocks-20261227/lean.log)。见 [70 项定理源码](./synchronized-blocks-20261227/SynchronizedBlocks.lean)。公理依赖限于标准逻辑基础。G2697、G2707、G2730 分述范围。未将分析、分类定理与整点论证冒充为形式化证明。
- [循环位移](./synchronized-blocks-20261227/sync.log)、[相位与 Smith 标准形](./synchronized-blocks-20261227/phase.log)、[联合群](./synchronized-blocks-20261227/joint.log) 和 [396 个有理模型](./synchronized-blocks-20261227/integer.log)、[600 个多项式代换模型](./synchronized-blocks-20261227/families.log) 对照理论中的阶、截距、极点和分裂数据。模型不能用于反驳原题。
- [循环矩阵与素数见证](./synchronized-blocks-20261227/pairs.log) 核验 17726 对小参数与 74639453 对较大参数。[端点及抽查](./synchronized-blocks-20261227/inequalities.log) 用有理数。`--independent` 追加 [逐对标量复核](./synchronized-blocks-20261227/independent.log) 和 [六处分歧核查](./synchronized-blocks-20261227/auditpairs.log)，两项均运行完毕，见 G2707。
- [整数消元](./synchronized-blocks-20261227/higher.log) 默认 K≤1000000，`--tenmillion` 对应 [千万区间](./synchronized-blocks-20261227/higherbig.log) 的 242670 个指标和 350596 种分组。两次均另按整数逐一筛分以核对覆盖。[分圆坐标](./synchronized-blocks-20261227/directbits.log) 在 210 个实际零一集合上直接取余验证 2050 个乘积。
- 第十至第五十三卷的常规串联已完整通过，输出与 [previous.log](./synchronized-blocks-20261227/previous.log) 逐字相符。 `--previous` 调用上卷的串联入口，`--extended` 保留上卷的剪切选项。旧卷可选的长计算没有一概重跑。
- [中文论文](./synchronized-blocks-20261227/book.pdf) 为 167 页，由 make_chapters.py 和 XeLaTeX 生成，SOURCE_DATE_EPOCH=1798329600。已修复末页复算命令的行宽，重编无缺字、越界与未决引用，逐页核对 160 章并抽查封面、G2638、G2694、G2724 和末页。[扩展合并重放](./synchronized-blocks-20261227/extendedcheck.log) 已通过。

## 第五十三卷 · 2026-12-27

在仓库根运行 `python -B research/affine-sections-20261227/replay53.py`。启用断言与配套 Mathlib 的 LEAN_PATH。使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5 和 Lean 4.37.1。结果按完整文本比较。

- [八项常规计算](./affine-sections-20261227/verify.log) 与 [Lean 输出](./affine-sections-20261227/lean.log) 已复算。[Lean 源码](./affine-sections-20261227/AffineSections.lean) 的 67 项定理逐条打印依赖，只有标准逻辑基础。具体覆盖范围见 [G2571](./affine-sections-20261227/formal53.md)。没有将整篇论证标成形式化证明。
- [常规剪切](./affine-sections-20261227/shear.log) 的 r 为 1 至 40。[扩展剪切](./affine-sections-20261227/extended.log) 的 r 为 41 至 128，用 `--extended`，[合并重放](./affine-sections-20261227/extendedcheck.log) 已逐字通过。两个符号总计 256 组、商代数维数合计 98560，层数合计 16512。[独立六列消元](./affine-sections-20261227/direct.log) 另用有理数和不同的分裂素数。force、plane、budget、local 各自核对强制层、两图消元、交长和局部临界模型。
- [分圆矩阵](./affine-sections-20261227/fourier.log) 对 107803 个素数对验证有理满秩，87 对另做有理行列式。[置换](./affine-sections-20261227/permutation.log) 检查 392542 项子集计数、10529 项分块上界、128 项直接枚举与 13689 个乘积置换。
- [历史串联](./affine-sections-20261227/history.log) 对应前卷 replay52.py 加 `--previous`，本轮已跑完至第五十二卷的常规串联。当前卷的 [重放入口](./affine-sections-20261227/replay53.py) 以 `--previous` 调用它。旧卷可选长计算未一概重跑。
- [中文论文](./affine-sections-20261227/book.pdf) 用 make_chapters.py 和 XeLaTeX 生成，SOURCE_DATE_EPOCH=1798329600。共 135 页，逐页检出 G2443a 至 G2571a。初版 G2540 乘积下标两个中文字缺字已修复，重编无缺字和越界，抽查封面、表格、算术、修订页、G2562 和末页。

## 第五十二卷 · 2026-12-27

在仓库根运行 `python -B research/far-orbits-20261227/replay52.py`，保留断言，设置配套 Mathlib 的 LEAN_PATH。使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5 和 Lean 4.37.1。检查以逐字比较为准。

- [重放](./far-orbits-20261227/replay.log)、[计算摘要](./far-orbits-20261227/verify.log)、[Lean 日志](./far-orbits-20261227/lean.log)。[FarOrbits.lean](./far-orbits-20261227/FarOrbits.lean) 含 64 条定理，63 条依赖 propext、Classical.choice、Quot.sound 的子集，一条无公理依赖。覆盖所选路径的整数归纳、导数不整除、差商消元、交换子支撑、标号唯一性和部分亏格算术。未形式化完整几何论证和外部分类结果。
- [两图](./far-orbits-20261227/affine.log) 检验 86245 个整数元组和 352 个逆级数扰动。[倒数](./far-orbits-20261227/reciprocal.log) 检查 402 类单位根余数。[有限段](./far-orbits-20261227/finite.log) 核对 r 从 1 至 32767 的两种符号，共 65534 个互素约化。大参数另用 G2336–2338。
- [三阶展开](./far-orbits-20261227/jets.log) 在素域上把 552 个逆解代回原式，检验六组输入各 40 个重复取点行列式。[分裂树](./far-orbits-20261227/path.log) 覆盖 454 个算术模型。[置换](./far-orbits-20261227/index.log) 检验 14400 个交换子、1197 个点对指数及有限群例。没有把这些模型当作多项式反例。
- 已实跑前卷常规重放，另启动 `--previous` 历史串联，未将未完成的长重放计作通过。[论文](./far-orbits-20261227/book.pdf) 由 make_chapters.py 和 XeLaTeX 编译，SOURCE_DATE_EPOCH=1798329600。共 132 页，逐页检出 G2317a 至 G2442a，未见缺字或越界，抽查封面、公式、外部输入和末页。

## 第五十一卷 · 2026-12-27

在仓库根运行 python -B research/mixed-traces-20261227/replay51.py，保持断言启用。使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 与配套 Mathlib，设置 LEAN_PATH。

- [重放日志](./mixed-traces-20261227/replay.log) 逐字核对[计算日志摘要](./mixed-traces-20261227/verify.log)和[公理依赖](./mixed-traces-20261227/lean.log)。[形式文件](./mixed-traces-20261227/MixedTraces.lean) 的 53 条定理包括 integral_indecomposable、rotation_obstruction、fixed_direction。仅有标准依赖 propext、Classical.choice、Quot.sound 的子集，未引入证明占位或自设公理。
- [素数与矩](./mixed-traces-20261227/cycles.log) 验算 93 个素数。[迹配对](./mixed-traces-20261227/fiber.log) 在四个首式纤维上核对 378 条低权及顶权等式。[旋转](./mixed-traces-20261227/rotation.log) 含 59 个精确结式和 28236 个有限差分。
- [分裂点](./mixed-traces-20261227/node.log) 检查 140 个有理模型及 114532 个相位轨道。[路径](./mixed-traces-20261227/paths.log) 含 1366 个单轴整数输入、297 个多轴输入。[置换](./mixed-traces-20261227/groups.log) 含 48 个分层构造，直接比较群阶、分块与旋转。测试数据未声称来自 Keller 反例。
- [前序记录](./mixed-traces-20261227/previous.log) 按存档链构造，已另实跑前卷常规重放，未重跑全部历史长实验。[论文](./mixed-traces-20261227/book.pdf) 由 make_chapters.py 和 XeLaTeX 编译，SOURCE_DATE_EPOCH=1798329600。逐页检出 G2217a–2316a，无缺字或越界，抽查封面、目录、公式和复算页。

## 第五十卷 · 2026-12-27

确保 lean 可执行，LEAN_PATH 含相应 Mathlib 与依赖。在仓库根运行 python -B research/boundary-orders-20261226/replay50.py，保留断言。Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5 和 Lean 4.37.1 配套 Mathlib。

- [重放](./boundary-orders-20261226/replay.log)逐字核对[六组计算](./boundary-orders-20261226/verify.log)及[依赖输出](./boundary-orders-20261226/lean.log)。[Lean 文件](./boundary-orders-20261226/BoundaryOrders.lean)含 51 条声明，覆盖若干次数、分裂、极阶、奇偶、赋值界、首一除法插值等步骤。未把整卷几何论证形式化。
- [单轴](./boundary-orders-20261226/branches.log)查 5544 组图及 29250 个提升置换。[多轴](./boundary-orders-20261226/height.log)检查 126 个接触矩阵、7632 组有理模型与目标、1763688 个普通解及 204893 个周期。
- [根](./boundary-orders-20261226/roots.log)含两个严格圆盘、1900 对倒数方程与 66 组素数幂分解。[换图与对合](./boundary-orders-20261226/bridge.log)含 126 个对数导数、二重及三重公共根等。[精确计算](./boundary-orders-20261226/exact.log)含 720 个首一余式、25344 个圆盘和、24 个有理系数和 4410 组参数。[另一消元](./boundary-orders-20261226/independent.log)核对 d=1 的符号结式及小 N。有限算例不证明一般实现。
- 本轮已重放第四十九卷常规验证。[前序记录](./boundary-orders-20261226/previous.log)包含此前保存的摘要，未声称重跑全部历史长计算。
- [中文论文](./boundary-orders-20261226/book.pdf) 由 make_chapters.py 与 XeLaTeX 编译，SOURCE_DATE_EPOCH=1798329600。106 页，逐页检出 G2117a–G2216a，日志无缺字或溢出，抽查封面、目录、公式、结论及重放页。

## 第四十九卷 · 2026-12-26

仓库根运行 python -B research/axis-defect-20261226/replay49.py，保留断言。Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及配套 Mathlib。

- [完整重放](./axis-defect-20261226/replay.log)核对[七项计算](./axis-defect-20261226/verify.log)及 [55 条 Lean 声明](./axis-defect-20261226/lean.log)。[形式化文件](./axis-defect-20261226/AxisDefect.lean)含任意个互异指数的二项式列独立性、七重系数、分歧与交数等式、清分母后提升满秩、G2107 矩阵在特征零的核和二阶权的整除。依赖仅见 Lean 标准基础。没有把整卷手证和外部定理形式化。
- [厚轴](./axis-defect-20261226/thick.log)用有理数和二次扩域，[分组](./axis-defect-20261226/groups.log)用闭纤维与分次矩阵两法，[直纹面](./axis-defect-20261226/ruling.log)查 10021 组互素数值系统，[根树](./axis-defect-20261226/tree.log)查 827 个输入且导入上卷 cycles48.py 对照周期。均不证明一般实现。
- [根群](./axis-defect-20261226/frobenius.log)查 50 个 g 的 146 对参数与素数、因子重乘和逐因子不可约性、四组余式行列式。[分块表](./axis-defect-20261226/sixblocks.log)查 63750 组大小与 164625 个次模性方格。[二阶权与整数引理](./axis-defect-20261226/power.log)查 24 个小素因子证书、507668 个矩阵元素及 470474 个删除类。
- 已重跑上一卷常规验证。[前序记录](./axis-defect-20261226/previous.log)串接第四十八卷留存的历史摘要，未声称重跑全部早期可选长算例。
- [中文论文](./axis-defect-20261226/book.pdf) 用 make_chapters.py 和 XeLaTeX 编译，SOURCE_DATE_EPOCH=1797951600。100 页，95 章首节全部检出，无缺字或溢出，抽看封面、目录、等式、证书及复算页。

## 第四十八卷 · 2026-12-26

在仓库根运行 python -B research/slice-differences-20261226/replay48.py，保留断言。Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及相配 Mathlib。

- [完整重放](./slice-differences-20261226/replay.log)比对[12 个计算程序](./slice-differences-20261226/verify.log)和 [52 条 Lean 声明](./slice-differences-20261226/lean.log)。[形式化文件](./slice-differences-20261226/SliceDifferences.lean)涉及剩余类排序、整数与有理数界、差商行列式、层计数、算子核和二值比例。一条不依赖任何公理，其余只报告标准基础依赖。未将全卷手证或外部定理全部形式化。
- [顺查](./slice-differences-20261226/half.log)和[逆查](./slice-differences-20261226/reverse.log)逐对摘要一致，涉及 55641558 个单位。[分母界](./slice-differences-20261226/isolate.log)用有理乘积和整数交叉相乘。另查[1920 对代表](./slice-differences-20261226/ranks.log)与[九组证书](./slice-differences-20261226/certificate.log)。
- [曲线格](./slice-differences-20261226/curve.log)、[延后型首式](./slice-differences-20261226/delayed.log)、[周期](./slice-differences-20261226/cycles.log)、[无标号树](./slice-differences-20261226/unlabeled.log)和[纤维组合](./slice-differences-20261226/mixed.log)仅检验所列模型。局部实现不保证存在全局 Keller 对。
- 本轮已重跑第四十七卷常规验证。[前序摘要](./slice-differences-20261226/previous.log)结合第四十七卷留存的历史摘要，未重跑全部历史可选长算例。
- 用 make_chapters.py 生成正文，再用 XeLaTeX 编译，SOURCE_DATE_EPOCH=1797951600。[中文论文](./slice-differences-20261226/book.pdf) 95 页，90 章均检出，最终日志无缺字和溢出，抽看封面、目录、长公式、分歧表、证书与复算页。

## 第四十七卷 · 2026-12-26

在仓库根运行 python -B research/terminal-pairs-20261223/replay47.py。Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及相配 Mathlib，开启断言。

- [重放记录](./terminal-pairs-20261223/replay.log)比对 [11 个程序](./terminal-pairs-20261223/verify.log)与 [57 条 Lean 声明](./terminal-pairs-20261223/lean.log)。[形式化源码](./terminal-pairs-20261223/TerminalPairs.lean)仅涉及局部代数、整数界、投影及二阶权等。没有证明占位或自添公理，整卷手证未全部形式化。
- [开区间覆盖](./terminal-pairs-20261223/cover.log)以整数交叉相乘。[逐高度](./terminal-pairs-20261223/pole.log)与[独立低阶及高精度递推](./terminal-pairs-20261223/leading.log)核对 G1889–1902。有限范围与渐近证明分别记录。
- [二阶变分](./terminal-pairs-20261223/curve47.py)直接解微分方程并对照卷积。[辅助素数](./terminal-pairs-20261223/isolate.log)验证 27462 个余项。有限算例只用于列出的命题。
- 重跑第四十六卷常规验证。[历史串联摘要](./terminal-pairs-20261223/previous.log)按上卷所存前序记录和本轮复算结果生成，未重跑全部历史可选长算例。
- 从各节 Markdown 用 make_chapters.py 生成正文。XeLaTeX 编译，SOURCE_DATE_EPOCH=1797951600。[中文论文](./terminal-pairs-20261223/book.pdf) 95 页，检查目录、章节、缺字、溢出与抽样排版。

## 第四十六卷 · 2026-12-23

运行 python -B research/critical-axis-20261223/replay46.py。使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及相配的 Mathlib，开启断言。

- [重放记录](./critical-axis-20261223/replay.log)逐字核对 [14 项计算](./critical-axis-20261223/verify.log)与 [47 条 Lean 声明](./critical-axis-20261223/lean.log)。形式化范围见 [G1841](./critical-axis-20261223/evidence46.md)，无占位或未证公理。一般特化论证和素数分布未全部形式化。
- [正向筛](./critical-axis-20261223/separate46.py)和[反向筛](./critical-axis-20261223/opposite46.py)分别从高度和余因子出发。有限计算仅覆盖 6≤c≤1000000。[分圆行列式](./critical-axis-20261223/reduction46.py)与[整数插值](./critical-axis-20261223/determinant46.py)独立核对 G1838。
- 重放第四十五卷常规验证。[历史串联摘要](./critical-axis-20261223/previous.log)按上卷所存前序记录及本轮复算结果生成，未重跑历史可选长算例。
- 从 Markdown 用 make_chapters.py 生成正文，XeLaTeX 编译，SOURCE_DATE_EPOCH=1797951600。[论文](./critical-axis-20261223/book.pdf)共 92 页，核对章节、缺字、溢出与抽样页。

## 第四十五卷 · 2026-12-22

在仓库根运行 python -B research/odd-moments-20261222/replay45.py。开启断言，使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及匹配的 Mathlib。

- [重放摘要](./odd-moments-20261222/replay.log)逐字核对 [10 项计算](./odd-moments-20261222/verify.log)和 [47 条 Lean 辅助声明](./odd-moments-20261222/lean.log)。[验证范围](./odd-moments-20261222/replayguide45.md)列明未形式化部分，未使用证明占位或未证公理。
- [独立核对](./odd-moments-20261222/independent45.py)用清分母法复查两个 Laurent 恒等式。[单位递推](./odd-moments-20261222/units45.py)另测非单项式曲线。有限截断与解析收敛论证分开。
- 另行重放第四十四卷常规命令。[历史串联摘要](./odd-moments-20261222/previous.log)结合前卷保存的输入摘要和本次实跑结果。未重跑全部历史可选长算例。
- 由 make_chapters.py 生成正文，使用 XeLaTeX，SOURCE_DATE_EPOCH=1797951600。PDF 共 78 页，检查 G1682–1754 章节、缺字与溢出及抽样页面。

## 第四十四卷 · 2026-12-22

在仓库根运行 python -B research/linear-center-20261222/replay44.py。开启断言，使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及匹配的 Mathlib。

- [重放摘要](./linear-center-20261222/replay.log)逐字核对 [16 项计算](./linear-center-20261222/verify.log)和 [45 条 Lean 辅助声明](./linear-center-20261222/lean.log)。[验证范围](./linear-center-20261222/replayguide44.md)列明未形式化部分，未使用证明占位或未证公理。
- [九次域第一种表示](./linear-center-20261222/jets44.py)在特征零消元后用三个素位检验子式。[第二种表示](./linear-center-20261222/exact44.py)改变生成元，直接对有理多项式取余。两者分别取得秩 11、13、12、26。
- 另行重放第四十三卷常规命令。[历史串联摘要](./linear-center-20261222/previous.log)结合前卷保存的输入摘要和本次实跑结果。未重跑全部历史可选长算例。
- 由 make_chapters.py 生成正文，使用 XeLaTeX，SOURCE_DATE_EPOCH=1797951600。PDF 共 82 页，检查 G1605–1681 章节、缺字与溢出及抽样页面。

## 第四十三卷 · 2026-12-22

在仓库根运行 python -B research/remainders-20261222/replay43.py。保留断言，使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 和匹配的 Mathlib。

- [重放摘要](./remainders-20261222/replay.log)来自逐字比较[九项计算](./remainders-20261222/verify.log)和 [49 条 Lean 声明](./remainders-20261222/lean.log)。仅对[列出的辅助步骤](./remainders-20261222/replayguide43.md)形式化。无证明占位或未证公理。
- [八十三](./remainders-20261222/frontier.log)、[偏次数](./remainders-20261222/partial.log)、[八十九](./remainders-20261222/higher.log)分别用前卷两套实现核对。两套实现共享数学假设。[八次与三次](./remainders-20261222/direct.log)使用另一种方式直接微分复查指定末支。
- 单独重放了第四十二卷常规命令。[历史串联摘要](./remainders-20261222/previous.log)结合了前卷历史输入摘要和本次实跑结果。未重跑全部可选长算例。
- 运行本卷 make_chapters.py，使用 XeLaTeX 编译目录及正文，SOURCE_DATE_EPOCH=1797951600。PDF 共 77 页，检查 G1533–1604 章节号及抽样页面。

## 第四十二卷 · 2026-12-22

在仓库根运行 python -B research/traces-20261222/replay42.py。保留断言，使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 和匹配的 Mathlib。

- [重放摘要](./traces-20261222/replay.log)来自实际重跑并逐字比较[十个程序](./traces-20261222/verify.log)与 [48 条 Lean 声明](./traces-20261222/lean.log)的输出。未加入证明占位或自设公理。形式化仅及[指定的辅助步骤](./traces-20261222/replayguide42.md)。
- [独立实现](./traces-20261222/crosscheck42.py)不用前卷程序，重新生成三比二、其余奇数、偏次数和两种总次数表，核对 12、25、3、6、1 行。计算一致不能替代对前提的审查。
- 历史递归曾在第十四卷发生 Windows 进程异常，单卷重试通过。后续长串联中断后改作[分段运行](./traces-20261222/history42.py)。第十至四十一卷的常规内容已实跑并核对[相邻输入和输出](./traces-20261222/history.log)。可选长算例没有全部重跑。可按区间复现，例如 python -B research/traces-20261222/history42.py 11-20 21-41。
- 在本卷目录生成章节，用 XeLaTeX 编译两遍。SOURCE_DATE_EPOCH=1797951600，重复生成的 PDF 对象号一致。90 页，章节号与 Markdown 一致。

## 第四十一卷 · 2026-12-22

在仓库根运行 python -B research/heights-20261222/replay41.py，须保留断言。Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 和匹配 Mathlib。

- [本卷重放](./heights-20261222/replay.log)逐字核对[十个程序](./heights-20261222/verify.log)和 [90 条 Lean 声明](./heights-20261222/lean.log)。[证据范围](./heights-20261222/checks41.md)列出各项用途。形式化部分限于辅助引理。
- [入端差](./heights-20261222/edges.log)、[正向](./heights-20261222/height.log)、[反推](./heights-20261222/second.log)、[扩大范围](./heights-20261222/next.log)与[有理矩阵](./heights-20261222/shape.log)、[单中心](./heights-20261222/upper.log)支持高度排除。[正性](./heights-20261222/positive.log)限 4 至 28。[偏次数](./heights-20261222/limit.log)、[初筛](./heights-20261222/total.log)、[总次数](./heights-20261222/reach.log)共用反推函数。
- --previous 串联前卷。首次运行在第十四卷 graded14.py 遇到 Windows 退出码 3221226505，原因未明。单独复跑第十四卷通过。[前卷预期输出](./heights-20261222/previous.log)按已存摘要构造，新一次全串联的结果尚待独立比对。历史长算例另见 --help。

## 第四十卷 · 2026-12-22

仓库根运行 python -B research/action-20261222/replay40.py。保持断言开启。Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 与匹配 Mathlib。

- [重放记录](./action-20261222/replay.log)逐字比较[八个程序](./action-20261222/verify.log)和 [60 条 Lean 声明](./action-20261222/lean.log)。[G1332](./action-20261222/checks40.md) 给出证据范围。形式化未覆盖整个几何及赋值论证。
- [三次](./action-20261222/cubic.log)、[径向](./action-20261222/radial.log)、[四次](./action-20261222/fourth.log)、[五次](./action-20261222/fifth.log)包括符号计算和有限样本。[二进系数](./action-20261222/valuation.log)与[对称式](./action-20261222/odd.log)复核四点证明。[分裂素数](./action-20261222/moments.log)和[有理数](./action-20261222/direct.log)用于两点的有限排除。
- 加 --previous 串联前卷常规重放。第一次在第二十卷 blocks20.py --test 出现 Windows 退出码 3221226505。单独复跑与 blocktest.log 逐字一致，未查明退出原因。第十至第三十九卷的常规串联重放已通过。见[前卷输出](./action-20261222/previous.log)。慢算例另列于 --help。

## 第三十九卷 · 2026-12-22

在仓库根运行 python -B research/critical-20261221/replay39.py。Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 和匹配 Mathlib。保持断言开启。

- [常规重放](./critical-20261221/replay.log)逐字比较[九个程序](./critical-20261221/verify.log)和 [50 条 Lean 声明](./critical-20261221/lean.log)。[G1252](./critical-20261221/checks39.md) 说明符号证明与有限样本的边界。几何归约、形式级数环换序与解析部分并未全部形式化。
- [双端](./critical-20261221/binary.log)、[两阶修正](./critical-20261221/jets.log)、[截面](./critical-20261221/section.log)、[第四项](./critical-20261221/rational.log)、[第五项](./critical-20261221/fifth.log)、[微分方程](./critical-20261221/ode.log)、[范数及余式](./critical-20261221/cubic.log)、[两轨道系数](./critical-20261221/transverse.log)用于多底值推导。[水平范数](./critical-20261221/surface.log)为 27 个 Laurent 样本。
- 第十至第三十八卷已实际串联运行并通过，输出见[前卷记录](./critical-20261221/previous.log)。第三十九卷另行重放通过。加 --previous 可从本卷重跑全链。可选慢算例见 --help。

## 第三十八卷 · 2026-12-21

在仓库根运行 python -B research/moments-20261221/replay38.py。Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 和匹配 Mathlib。保持断言开启。

- [常规重放](./moments-20261221/replay.log)逐字比较[八个程序](./moments-20261221/verify.log)和 [46 条 Lean 声明](./moments-20261221/lean.log)。范围见 [G1158](./moments-20261221/audit38.md)。形式化仅覆盖所列代数、数值与不等式子引理。
- [显式模型](./moments-20261221/small.log)、[首项](./moments-20261221/cosine.log)、[临界点](./moments-20261221/critical.log)、[极阶](./moments-20261221/large.log)、[着色树](./moments-20261221/colored.log)、[有根树](./moments-20261221/count.log)是有限交叉核查。[结式插值](./moments-20261221/cover.log)另依赖 G1133 的 154 次上界。[反演](./moments-20261221/twos.log)的 35 例只检验投影公式。
- --previous 串联第十至三十七卷常规重放，核对[上游摘要](./moments-20261221/previous.log)。另已从第十卷串联至第三十六卷，并独立通过第三十七、三十八卷常规重放。可选慢算例见 --help。

## 第三十七卷 · 2026-12-21

在仓库根运行 python -B research/germs-20261221/replay37.py。版本为 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 和匹配 Mathlib。保持断言开启。

- [常规重放](./germs-20261221/replay.log)逐字比较[六个程序的记录](./germs-20261221/verify.log)和 [43 条 Lean 声明](./germs-20261221/lean.log)。[G1081](./germs-20261221/audit37.md) 列明手证与形式化的边界。未将整个曲线论证形式化。
- [局部模型](./germs-20261221/models.log)、[主部换图](./germs-20261221/residues.log)及[矩微分](./germs-20261221/matrix.log)在有理数上核算。[加权消元](./germs-20261221/weighted.log)检验九个局部长度，[总次数](./germs-20261221/fibers.log)和[标准基](./germs-20261221/standard.log)复核前五个。G1082 给出停止条件，G1073–1075 才是参数证明。
- --previous 串联第十至三十六卷常规重放，核对[上游摘要](./germs-20261221/previous.log)。已另运行上卷 replay36.py --direct --eliminate --isolate，三项额外慢算例和常规输出均通过。也可对 replay37.py 使用这三项。更早的可选项见 --help。

## 第三十六卷 · 2026-12-21

在仓库根运行 python -B research/lines-20261221/replay36.py --isolate。使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 与匹配 Mathlib。保持断言开启。

- [默认十五项](./lines-20261221/verify.log)和 [41 条 Lean 声明](./lines-20261221/lean.log)见[常规重放](./lines-20261221/replay.log)。[G1002](./lines-20261221/audit36.md) 列出计算与手证边界。Lean 证明差分传播等子引理，未形式化全部矩阵和几何输入。
- G945–946 的[差分](./lines-20261221/weight.log)用 --direct 与[三十五阶多项式行列式](./lines-20261221/direct.log)互核。G974 的[差分](./lines-20261221/forwardcurve.log)用 --eliminate 与[五十五列直接消元](./lines-20261221/curved.log)互核。大例耗时较长。剩余五列另由[截断代入](./lines-20261221/jets.log)处理。
- G997 需要 --isolate 核对[行消元](./lines-20261221/isolate.log)。[生成](./lines-20261221/ends.log)与[独立重建](./lines-20261221/cross.log)在有理函数域上比较。另运行 python -B research/lines-20261221/isolate36.py --roots，增加对所有整行约分因子的整数求根复核。根界法与直接整数求根均无异常整数。--previous 串联此前常规重放，见[记录](./lines-20261221/previous.log)。G922 另选 --quartic，其第八阶重算已逐字节核对。

## 第三十五卷 · 2026-12-21

仓库根运行 python -B research/single-20261221/replay35.py。环境为 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 与匹配 Mathlib。见[八项摘要](./single-20261221/verify.log)、[常规重放](./single-20261221/replay.log)、[上游记录](./single-20261221/previous.log)。

- [G922](./single-20261221/quarticlarge.log) 另选 --quartic，目标权 60 共 39822 列。程序按权递推同余关系，矩阵留在有限域内。常规复算会运行[多元多项式重建](./single-20261221/audit.log)与小例直接矩阵核对。--previous 可串联第 10 至 34 卷常规重放，--eight、--seven、--matrix、--large 是上游单独的大例。
- [G910 模检验](./single-20261221/cubic.log) 只取 c=3 至 42，b=0 另用 G914。[G917 递推](./single-20261221/triangle.log) 有限检查至 r=151。G915–921 无上界的证明另用实根交错和赋值。整数条件、换图、二次式及配对的核对范围见 [G924](./single-20261221/formal35.md)。
- [Single.lean](./single-20261221/Single.lean) 的 [28 条声明](./single-20261221/lean.log) 只有标准公理依赖。含对角系数、极点计数、线性算子降次、三点算术中的部分引理。未形式化全部曲面或数域推理。中文 ctexbook 双遍 XeLaTeX，69 章 74 页，无超宽、缺字及未定义引用，抽查第 1、2、18、56、61、65、68、69、74 页。

## 第三十四卷 · 2026-12-21

在仓库根运行 python -B research/six-20261221/replay34.py。环境为 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及匹配的 Mathlib。[常规复跑](./six-20261221/replay.log) 与[七项日志摘要](./six-20261221/verify.log)逐字一致。上游三份日志摘要见 [previous.log](./six-20261221/previous.log)。

- [七行](./six-20261221/branch.log) 保留 G800 的手证前提。[符号恒等式](./six-20261221/chart.log) 核对换元、奇次雅可比、低次递推及 n=2 的有理数域消元。n=2 至 7 取两组素数作[直接秩](./six-20261221/solve.log)和[逐权秩](./six-20261221/graded.log)。r=1 至 6 逐个[有理因子](./six-20261221/triple.log)算目标权。156 组微分代入和 96 组插值只用于检查实现。
- 另加 --eight 可复算 [G851](./six-20261221/gradedlarge.log) 的 16451 列，另加 --seven 可复算 [G855](./six-20261221/triplelarge.log) 的 8200 列。两个大例均用提交版程序重跑并逐权对照，均仅用一种秩算法。--previous、--matrix、--large 对应上游各卷的不同范围。
- [Six.lean](./six-20261221/Six.lean) 的 [29 条声明](./six-20261221/lean.log) 无占位、无新增公理。覆盖常数朗斯基行列式、二元平方分解、奇次方程的次数矛盾及若干系数恒等式。没有将全套几何、开根和秩计算形式化。
- 中文 ctexbook 双遍 XeLaTeX 生成 65 页，61 章，无超宽、缺字或未定义引用。抽查第 1、3、7、15、26、31、37、43、47、50、57、60、65 页。

## 第三十三卷 · 2026-12-21

仓库根运行 python -B research/rotation-20261221/replay33.py。Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及匹配的 Mathlib。第三十二、三十三卷各自常规重放与日志逐字相符。已从上卷的三份日志重建 [previous.log](./rotation-20261221/previous.log)。本卷未重跑整链 --previous、--matrix、--large。

- [轨道](./rotation-20261221/orbit.log) 检查 11556 组 G776 数值关系、34775 组终点数据及三个小次数。较大 B 的表仅查 hχ=1、一个非终点。[坐标](./rotation-20261221/maps.log) 核对两张图、任意一阶导数下的消元及 384 个权上限。
- [分支乘积](./rotation-20261221/branch.log) 样本删去指数三后，子图次数 22 超过上界 21。另检验 77760 组端点界及 253251 组真因子下降。[二进](./rotation-20261221/dyadic.log) 枚举 16383 个二元域人工样本，22 个通过指定端点。一般论证见 G793、G795。
- [Rotation.lean](./rotation-20261221/Rotation.lean) 的 [35 条声明](./rotation-20261221/lean.log) 分别打印公理依赖，无新增公理。some_drop 证明有限因子的次数比较，critical_odd 证明给定余式方程后的互素消元。未整体形式化曲面归约、局部开根或非阿基米德估计。[常规回放](./rotation-20261221/replay.log) 检查了程序与 Lean 的逐项输出。
- 中文 ctexbook 双遍 XeLaTeX 生成 57 页，53 章，无超宽、缺字、未定义引用。已抽查第 1、3、12、19、27、33、36、39、44、50、57 页。

## 第三十二卷 · 2026-12-21

仓库根运行 python -B research/trees-20261221/replay32.py。使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及同版本 Mathlib 的 LEAN_PATH。[常规重放](./trees-20261221/replay.log)逐字相符。上游 [previous.log](./trees-20261221/previous.log) 已按第三十一卷递归顺序重建并核对 [Matched 31](./split-20261221/chain.log) 摘要。本卷未另跑整链 --previous、--matrix 或 --large。

- [判别式](./trees-20261221/face.log) 检查 24 个幂差恒等式、100 组消元、21210 个整数权样本。[解消链](./trees-20261221/fiber.log) 从 101 条链和 158328 组原始输入中检验 3032 个满足程序前置条件的行列式模型。
- [整数树](./trees-20261221/tree.log) 的两批正定样本分别为 179264 和 17383 个，另取 165228 组完整剩余类。[亏格与分离](./trees-20261221/genus.log) 检查 25392 组亏格恒等式、局部次数二、两个中心的有理解、12080 个极阶估计与 110176 组两步比较。样本包含人工数列，均不证明几何实现。
- [BranchTrees.lean](./trees-20261221/BranchTrees.lean) 的 46 条声明逐条打印公理依赖，无新增公理。Marked 的两条生成规则下，marked_deficit 证明 (729) 的界和整除式。另有判别式次数比较、乘积取等、亏格整理、分离阶与严格界的代数步骤。未整体形式化解析或曲面论证。
- 中文 ctexbook 双遍 XeLaTeX 生成 65 页，无超宽、缺字和未定义引用。已抽查第 1、3、11、20、34、40、53、60、62、64、65 页。

## 第三十一卷 · 2026-12-21

在仓库根运行 python -B research/split-20261221/replay31.py。使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及匹配 Mathlib 的 LEAN_PATH。重跑[四项程序](./split-20261221/verify.log)和 [Lean 声明](./split-20261221/lean.log)，与[常规日志](./split-20261221/replay.log)逐字相同。

- [轮廓](./split-20261221/profiles.log) 包含 1944 组奇偶性、3456 项角点、17 项二项式导数、40 项平方差和 24 项雅可比因子检验。[旋转](./split-20261221/orbits.log) 为 2450 个等号及 11830 个严格样本，另用结式直接复算 24 项范数。
- [三种提升](./split-20261221/lifts31.py) 对 q=3 到 10 的 24 个辅助模型消元。[端点](./split-20261221/periods.log) 检查 64 个多项式原函数，半整数端点另取奇数 1 至 13。均未提供真实 Keller 反例。
- [SplitOrbit.lean](./split-20261221/SplitOrbit.lean) 的 39 条声明逐条打印公理依赖，限于标准基础。含有限和、整性消分母、外积因子和次数矛盾。未整体形式化曲面、赋值和解析开根。
- 中文 ctexbook 双遍 XeLaTeX 生成 40 页，无超宽、缺字及未定义引用。已抽查第 1、4、8、17、25、30、33、37、39 页。
- 整体递归重放未成功。改用 [chain31.py](./split-20261221/chain31.py) 将第十至三十一卷按层拆开。第十一卷含第十卷，另补 pairs14.py 与 direct15.py，逐项核对各程序和 Lean 输出后，按各卷的打印顺序核对递归日志。第十九与二十卷初跑分别在 fixed19.py、fixed20.py 异常退出，Windows 状态 3221226505。第二十卷独立整段重跑通过。第十九卷重跑通过前六项，在 quintic19.py 所用 fixed19.py 第 289 行 FLINT 的矩阵秩运算异常退出，状态 3。再用 [leaf31.py](./split-20261221/leaf31.py) --one-thread 单项运行第十九卷的十个程序和 Lean，仅把 quintic 的 FLINT 线程数从四降为一，不改数学输入、断言和期望日志。按 verify.py 次序重组，核对 verify.log、lean.log 和下一卷 previous.log，见[逐项记录](./split-20261221/leaf.log)。
- 第二十八卷常规结果相符，递归输出与第二十九卷归档首行不同。原 [29](./split-20261221/archived29.log)、[30](./split-20261221/archived30.log)、[31](./split-20261221/archived31.log) 保留。[独立检查](./split-20261221/archive31.py) 核实仅摘要行变化，[摘要对照](./split-20261221/archive.log)。修正后重跑 28–31 段。[分段汇总](./split-20261221/chain.log) 顺次收录首轮 11–18、单项核对 19、重跑 20、首轮 21–27、重跑 28–31 的成功输出，每个段落的数字是该段末卷。没有在此轮再次运行 --matrix 或 --large。

## 第三十卷 · 2026-12-21

在仓库根运行 python -B research/discriminant-20261220/replay30.py。环境为 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 及匹配的 Mathlib，按原配置设置 LEAN_PATH。重算[四项日志](./discriminant-20261220/verify.log)和[Lean 输出](./discriminant-20261220/lean.log)，与[常规重放](./discriminant-20261220/replay.log)一致。

- [常数一证书](./discriminant-20261220/ideals30.py)在整数多项式上重新展开后模三验证，另检验 M=9,81 的余式。[坐标串](./discriminant-20261220/words30.py)检查七组往返与三个独立行列式。
- [接触行枚举](./discriminant-20261220/fibers.log)核对 2≤a≤6 的 540213 组含多重分量的数据。[平方和与矩阵](./discriminant-20261220/norms.log)含一般有理式、8604 次分摊、39050 次范数与 200 次矩阵检验。枚举范围外的推导见各章书面证明。
- [Lean](./discriminant-20261220/Discriminant.lean) 的 44 条声明只涉及标准基础依赖，含任意有限指标集的平方和、整数差下界、奇重约束下的恒定性与负交叉矩阵的唯一关系。不覆盖整个几何归约。
- 本轮重放第二十九卷常规记录，利用其 previous.log 及重放结果生成[递归预期输出](./discriminant-20261220/previous.log)。此前记录的第十至二十八卷核查保留，未把分段重放算作重新执行全部大矩阵。
- 中文 ctexbook 经双遍 XeLaTeX 生成 45 页。已处理三处公式超宽与数学书签警告，无缺字或超宽报告。抽查第 1、4、18、19、25、40–42、44 页。

## 第二十九卷 · 2026-12-20

在仓库根以 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5 及 Lean 4.37.1 和匹配 Mathlib，运行 python -B research/reconstruction-20261220/replay29.py。设置 LEAN_PATH 并在同一工具链上调用 lean。

- [七个程序](./reconstruction-20261220/verify.py)逐项重算[日志摘要](./reconstruction-20261220/verify.log)。包括[误差](./reconstruction-20261220/reverse.log)、[线性求解器](./reconstruction-20261220/linear.log)、[特征二](./reconstruction-20261220/valuation.log)、[特征三](./reconstruction-20261220/three.log)、[单位理想](./reconstruction-20261220/faces.log)、[根差公式](./reconstruction-20261220/fibers.log)及[多根换图](./reconstruction-20261220/multiple.log)。有限枚举及代换测试未证明一般猜想。
- [Lean 源码](./reconstruction-20261220/Reconstruction.lean)核验 [56 条声明](./reconstruction-20261220/lean.log)，依赖仅涉及标准基础。包含 G590 的多项式推理及关键恒等式，不覆盖全部估值论、几何分类或计算程序。核对两类日志见[常规重放](./reconstruction-20261220/replay.log)。
- 补完前卷记录。第十至二十七卷递归常规重放已完成，结果与第二十八卷的 previous.log 相符。再单独复核第二十八卷常规重放，由这两步写入[预期输出](./reconstruction-20261220/previous.log)。大矩阵选项与常规记录分开。
- 中文 ctexbook 经双遍 XeLaTeX 生成 50 页。缩短首个公式间距后无超宽或缺字报告。抽查第 1、4、32、43、47、49 页。

## 第二十八卷 · 2026-12-20

在仓库根使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 与匹配的 Mathlib，保持断言开启并配置 LEAN_PATH。

~~~sh
python -B research/vertical-20261220/replay28.py
python -B research/vertical-20261220/replay28.py --matrix
python -B research/vertical-20261220/replay28.py --previous
python -B research/vertical-20261220/replay28.py --large
~~~

- [常规重放](./vertical-20261220/replay.log)及[六项比较](./vertical-20261220/verify.log)通过。见[局部轴](./vertical-20261220/axes.log)、[三次方程](./vertical-20261220/checks.log)、[加权秩](./vertical-20261220/rank.log)、[逐权传递](./vertical-20261220/border.log)、[单变量重算](./vertical-20261220/audit.log)与[一般极阶及五次方程](./vertical-20261220/quintic.log)。
- [大矩阵](./vertical-20261220/ranklarge.log)与[逐权核对](./vertical-20261220/borderlarge.log)在权 47 分别给 6344 列满秩及商空间维数上界零。两法共用生成元。大算例遇到过可用内存不足，失败运行不计入证明。本轮最终运行 replay28.py --matrix 时，四份日志均按字节规范化后匹配，见[合并核对](./vertical-20261220/matrix.log)。
- [Lean 源码](./vertical-20261220/Vertical.lean)的 [46 条声明](./vertical-20261220/lean.log)通过，依赖检查只列标准基础。未形式化全部几何推导、程序正确性或完整猜想。中文 ctexbook 双遍 XeLaTeX 生成 40 页，修复一处长公式与一个缺字后抽看第 1、4、24、38、39 页。
- 从上卷提交的常规重放输出和历史日志摘要生成[递归预期值](./vertical-20261220/previous.log)，本卷另核对上卷常规重放。重跑第十至第二十七卷耗时较长，一次遇到内存错误，另一次未留下可用输出。新一次递归结果在后续研究记录中单列，不在这里计入已通过项。 可选的第二十卷大矩阵本轮未重算。

## 第二十七卷 · 2026-12-20

在仓库根使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5，以及 Lean 4.37.1 和匹配的 Mathlib。保持断言开启，配置 LEAN_PATH。

~~~sh
python -B research/relations-20261220/replay27.py
python -B research/relations-20261220/replay27.py --previous
python -B research/relations-20261220/replay27.py --large
~~~

- 本卷[常规重放](./relations-20261220/replay.log)及[逐项核对](./relations-20261220/verify.log)通过。[算术](./relations-20261220/arithmetic.log)、[截断系数](./relations-20261220/coefficients.log)、[终式模型](./relations-20261220/models.log)、[分歧](./relations-20261220/critical.log)及[正规图](./relations-20261220/normal.log)详见 G543。有限样本只核对指定恒等式和次数计算。
- [Lean 源码](./relations-20261220/Relations.lean)的 [59 条声明](./relations-20261220/lean.log)通过。涉及代数、次数、循环同余和自交样例。尚未形式化复解析提升、几何分歧与整闭包的完整论证。
- 本轮实跑第二十六卷 replay26.py --previous，[递归结果](./relations-20261220/previous.log)覆盖第十至第二十六卷常规记录。未重算可选的大矩阵。中文 ctexbook 双遍 XeLaTeX 成功，42 页，抽看封面与正规化章节。

## 第二十六卷 · 2026-12-20

根目录使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 与匹配 Mathlib。保持断言开启并配置 LEAN_PATH。

~~~sh
python -B research/remainders-20261220/replay26.py
python -B research/remainders-20261220/replay26.py --previous
python -B research/remainders-20261220/replay26.py --large
~~~

- 本卷[常规重放](./remainders-20261220/replay.log)和[六项核对](./remainders-20261220/verify.log)通过。[首一链](./remainders-20261220/basis.log)、[梯形链](./remainders-20261220/triangle.log)、[独立矩阵](./remainders-20261220/recursion.log)、[角点与投影](./remainders-20261220/corner.log)、[分组测试](./remainders-20261220/packets.log)、[横向求导](./remainders-20261220/transverse.log)均有实测记录。取阶程序曾误用变量，已显式传入局部参数并全量复查。
- [59 条 Lean 声明](./remainders-20261220/Remainders.lean)及[依赖日志](./remainders-20261220/lean.log)均通过，未引入新公理。主要核对留数、三角系统、分裂宽度、横向微分及参数不等式。几何与整个域论论证仍按正文审查。
- replay25.py --previous 递归核对第十至第二十五卷常规项已实跑，[previous.log](./remainders-20261220/previous.log) 是其实测输出。另启的 replay26.py --previous 仍待单独记录。未重算第二十卷大矩阵，保留[此前实测](./contact-20261220/large.log)。
- 以 make_chapters.py 生成各章，XeLaTeX 两遍编译共 51 页，检查缺字和超宽并抽看 PDF 第 1、13、34、45 页。

## 第二十五卷 · 2026-12-20

根目录使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 与匹配 Mathlib。保持断言开启并配置 LEAN_PATH。

~~~sh
python -B research/widths-20261220/replay25.py
python -B research/widths-20261220/module25.py --inverse
python -B research/widths-20261220/replay25.py --previous
python -B research/widths-20261220/replay25.py --large
~~~

- 本卷[常规重放](./widths-20261220/replay.log)通过，[六项摘要](./widths-20261220/verify.log)逐字比对。[置换](./widths-20261220/holes.log)、[陪集](./widths-20261220/cosets.log)、[七列构造](./widths-20261220/family.log)、[余项与右逆](./widths-20261220/module.log)、[一次矩阵](./widths-20261220/pencil.log)和[固定递推](./widths-20261220/steps.log)均有源码。--inverse 已实跑，另以逆矩阵消元比对克拉默法则，输出相同。
- [Widths.lean](./widths-20261220/Widths.lean) 的 [78 条声明](./widths-20261220/lean.log)已查依赖。只用 Lean 标准基础，无新增公理。含整数分裂界、循环关系、稀疏行列式、余项算术、子式消失和递推的若干步骤，未形式化全部手证。
- 上卷记录中尚在运行的 replay23.py --previous 已完成，其输出与[上卷 previous.log](./layers-20261220/previous.log)逐字一致。replay24.py 常规项也已实跑。本卷 [previous.log](./widths-20261220/previous.log) 由上述实测文件的摘要及上一卷常规重放输出组成。另启的整链重放尚未计入。本轮未重复第二十卷大矩阵，保留[此前实测](./contact-20261220/large.log)。
- 中文书用 make_chapters.py 生成分章，再用 XeLaTeX 编译两遍，共 56 页。已检查缺字和超宽，抽看封面及第 24、36、52 个 PDF 页面。

## 第二十四卷 · 2026-12-20

根目录使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 和匹配 Mathlib。配置 LEAN_PATH，保持 Python 断言开启。

~~~sh
python -B research/layers-20261220/replay24.py
python -B research/layers-20261220/replay24.py --previous
python -B research/layers-20261220/replay24.py --large
~~~

- [常规重放](./layers-20261220/replay.log)与[五项摘要](./layers-20261220/verify.log)已实跑。包括[分层和 704 项投影](./layers-20261220/layers.log)、[51855 处节点](./layers-20261220/cycles.log)、[小次数极轴](./layers-20261220/small.log)、[42861 组参数](./layers-20261220/indices.log)、[局部芽和沿轴校正](./layers-20261220/germs.log)。代码及范围见[卷末](./layers-20261220/end24.md)。
- [Layers.lean](./layers-20261220/Layers.lean) 的 [60 条输出](./layers-20261220/lean.log) 无新增公理。包括 G455 取等的归纳步骤、G457 两种唯一性、G458 多项式微分方程排除整幂及 G459 的整数障碍。分析、几何和全局拼合未全部形式化。
- [前卷日志](./layers-20261220/previous.log) 按第二十三卷 previous.log 的 SHA-256 和本轮实跑 replay23.py 的两项摘要构成。旧卷分段核对范围见下方第二十三卷。另启的递归复算在本条记录写入时尚未结束，不计作已通过。第二十卷大矩阵沿用[以往实测](./contact-20261220/large.log)，本轮未重复。

## 第二十三卷 · 2026-12-20

仓库根使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 和配套 Mathlib。保留断言，配置 LEAN_PATH。

~~~sh
python -B research/packets-20261220/replay23.py
python -B research/packets-20261220/replay23.py --previous
python -B research/packets-20261220/replay23.py --large
~~~

- [常规重放通过](./packets-20261220/replay.log)。[五项程序及摘要](./packets-20261220/verify.log) 含[截断及八行](./packets-20261220/envelope.log)、[另法与换底](./packets-20261220/independent.log)、[柱面](./packets-20261220/cylinder.log)、[按宽度交叉检查](./packets-20261220/fractions.log)、[反向样本](./packets-20261220/samples.log)。50760 次分裂检查只在所列范围核对两份实现。
- [Packets.lean](./packets-20261220/Packets.lean) 的 [52 条依赖输出](./packets-20261220/lean.log) 只涉及标准依赖的子集。覆盖折线余项、分层互素、部分投影及不等式、低重数转移和抽象链。尚未形式化全部几何、微分方程和枚举。
- [旧卷日志](./packets-20261220/previous.log) 分段核对。上一轮实跑 replay21.py --previous 的输出与第二十二卷 previous.log 逐字一致，本轮实跑 replay22.py 常规命令并核对两个摘要。两段按 replay22.py --previous 的输出格式合成，未另做一次完整递归。第二十卷大矩阵沿用[以往实测](./contact-20261220/large.log)。

## 第二十二卷 · 2026-12-20

仓库根使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 和相配 Mathlib。保留断言，配置 LEAN_PATH。

~~~sh
python -B research/ramification-20261220/replay22.py
python -B research/ramification-20261220/replay22.py --previous
python -B research/ramification-20261220/replay22.py --large
~~~

- [六项程序](./ramification-20261220/verify.log) 含 [15 条恒等式与局部样本](./ramification-20261220/checks.log)、[8834 组初筛](./ramification-20261220/one.log)、[十个范围界及两类输入](./ramification-20261220/two.log)、[终点递推](./ramification-20261220/polygon.log)、[放宽条件的递推](./ramification-20261220/checkpath.log)与[逐起点交叉检查](./ramification-20261220/cross.log)。35 个起点共 99 行，分别有 42 和 61 对，均无命中。两份程序的数学前提部分相同。
- [Ramification.lean](./ramification-20261220/Ramification.lean) 的 [58 条依赖输出](./ramification-20261220/lean.log) 只用标准依赖的子集。包括 G397b 的多项式归纳和 G408–409 的十个范围界。未形式化全部推导或枚举。[本卷常规复算](./ramification-20261220/replay.log) 已通过。
- 本轮实际从上卷入口运行 replay21.py --previous，递归重放第十至二十一卷常规输出通过。见[实测日志](./ramification-20261220/previous.log)。 第二十卷大矩阵为独立可选项，本卷沿用前次已核验的 [large.log](./contact-20261220/large.log)。

## 第二十一卷 · 2026-12-20

仓库根使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 和相配 Mathlib。保留断言，配置 LEAN_PATH。三个命令依次为常规、历史和前卷大矩阵，可分别运行。

~~~sh
python -B research/orbits-20261220/replay21.py
python -B research/orbits-20261220/replay21.py --previous
python -B research/orbits-20261220/replay21.py --large
~~~

- [五项程序](./orbits-20261220/verify.log) 核对 [charts](./orbits-20261220/charts.log)、[local](./orbits-20261220/local.log)、[permutation](./orbits-20261220/permutation.log)、[supports](./orbits-20261220/supports.log)、[weight](./orbits-20261220/weight.log)。包括二元域维数 2–5 的仿射检验、3 至 7 根的精确交长样本和 1,790,516 对有序匹配。末项还给出 G379a。
- [Orbits.lean](./orbits-20261220/Orbits.lean) 的 [48 条依赖输出](./orbits-20261220/lean.log) 只使用内核标准依赖的子集。形式化包括差商、次数比较、首差积分、支撑计数和指标算式等步骤，未覆盖所有几何前提。
- [本卷常规重放](./orbits-20261220/replay.log) 已通过。第十至二十卷的历史项在重试中由[逐卷程序](./orbits-20261220/segments21.py)完整跑通。使用 python -B research/orbits-20261220/segments21.py，在十一卷递归重放十卷，其后逐卷实际运行并逐一比对上卷记录，另跑 pairs14.py 及 direct15.py。见[逐项记录](./orbits-20261220/segments.log)和[合成历史核对输出](./orbits-20261220/previous.log)。本轮历史结果按上述分段合成，未计为整条递归命令一次通过。第二十卷第八项[大矩阵输出](./contact-20261220/large.log)曾另行复算匹配，SHA-256 为 fe4d1464cd9507a9e4b39a27c724573a7eb0683b526428342a35271165dd6a53。

## 第二十卷 · 2026-12-20

在仓库根使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、NumPy 2.3.5、Lean 4.37.1 与匹配的 Mathlib。配置 LEAN_PATH，保留断言。完整命令如下。

~~~sh
python -B research/contact-20261220/replay20.py --previous --large
~~~

- 本卷[常规重放](./contact-20261220/replay.log)已通过。[八项程序](./contact-20261220/verify.py)逐字比较各日志，记录[逐项摘要](./contact-20261220/verify.log)。另查 [symmetry20.py](./contact-20261220/symmetry20.py) 的[构造样本](./contact-20261220/symmetry.log)和 [Lean 实测输出](./contact-20261220/lean.log)。[前卷递归入口](./contact-20261220/previous.log)已单独通过，向前覆盖第十至十九卷的常规重放。
- [layers](./contact-20261220/layers20.py) 与 [matrix](./contact-20261220/matrix20.py) 对首项与线性结式分别核验。[fixed](./contact-20261220/fixed20.py) 直接比较行列式并排除前七个整数。--large 另用 [blocks](./contact-20261220/blocks20.py) 复算 $r=8$，两个素域的首矩阵均为 $41069\times38684$，秩均为 $38684$。见[实测日志](./contact-20261220/large.log)与 [G315c](./contact-20261220/finite20.md)。分块实测工作集约 3.6 GiB，普通双精度点积仅用于界内整数乘加，秩在有限域计算。另对 80 个矩阵、两种宽度与 FLINT 比较，复现 $r=6$ 的全部结果。
- [geometry](./contact-20261220/geometry20.py)、[ends](./contact-20261220/ends20.py)、[audit](./contact-20261220/audit20.py)、[transfer](./contact-20261220/transfer20.py) 分别核对局部式及交长、无穷端、逆图和三次商恒等式。样本和符号恒等式不代替几何证明。
- [Contacts.lean](./contact-20261220/Contacts.lean) 实测 79 项声明均列印依赖，仅出现标准逻辑、商类型依赖及无依赖。覆盖 G328 的单位根结论、G340 四行整除、G341 代数恒等式、G344 多项式 Hamilton 迭代次数界及部分早期计算。未形式化整体曲面归约。
- 在本卷目录运行 python -B make_chapters.py 后用 XeLaTeX 三次编译 book.tex。成书 72 页，已核对关键公式、目录和末页，无越界、缺字或未定义引用。

## 第十九卷 · 2026-12-19

在仓库根使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、Lean 4.37.1 和匹配的 Mathlib。配置 LEAN_PATH，保持断言开启。完整命令如下。

~~~sh
python -B research/square-20261219/replay19.py --previous --large
~~~

- [复算入口](./square-20261219/replay19.py) 对十份常规程序的[输出摘要](./square-20261219/verify.log)和 [Lean 输出](./square-20261219/lean.log)逐字比较。--previous 调用[第十至十八卷的既有入口](./square-20261219/previous.log)。--large 单独复算[最大矩阵](./square-20261219/large19.py)，预留约 11 GiB 以上可用内存。各项原始输出与程序同目录。本卷各项输出已经单独取得，合并复算的完成状态另以实际日志为准。
- [cubic](./square-20261219/cubic19.py) 按次数界在 $658\times76$ 个点精确重构，另查两行。[determinant](./square-20261219/determinant19.py) 以不同方阵复核第二行的本原式，另算第一行。[late](./square-20261219/late19.py) 和 [delta](./square-20261219/delta19.py) 检验后段系数及参数唯一性。
- [fixed](./square-20261219/fixed19.py) 和 [large](./square-20261219/large.log) 处理平方系统的十个整数参数。I 行 $r=7$ 的首矩阵在两个素数下均得 24001 行、22122 列、秩 22122，后续三步依次消去其余变量。[surface](./square-20261219/surface19.py) 检查双中心换元和标量式。[quintic](./square-20261219/quintic19.py) 处理十五重根的七个参数，并直接比较原行列式。特征零依据见 G274c–d。
- [projection](./square-20261219/projection19.py) 检验部分接触、局部式及有限表。[terminal](./square-20261219/terminal19.py) 核对分裂表、偶部、留数、坐标外积和丙行展开。[contact](./square-20261219/contact19.py) 检查 7152 项树与次数数据、12 个局部投影及 5448 项最优值。样本不承担一般归纳证明。
- [Squares.lean](./square-20261219/Squares.lean) 的 58 项声明均打印公理依赖，限于标准逻辑与商类型所需依赖，详见实测输出。覆盖线性化、秩传递、局部式、若干非零主元、插值容量、偶部和代换等片段。未覆盖整个几何归约。
- 在本卷目录运行 python -B make_chapters.py 后用 XeLaTeX 连续编译 book.tex。实测 96 页，核对目录、主表、逆换元、取等和文献页，最终日志无越界、未定义引用或缺字。

## 第十八卷 · 2026-12-19

在仓库根使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、Lean 4.37.1 和匹配的 Mathlib，将依赖加入 LEAN_PATH。保留 Python 断言。

~~~sh
python -B research/rulings-20261219/replay18.py --previous
~~~

- [入口](./rulings-20261219/replay18.py) 逐字比较[五个程序的输出摘要](./rulings-20261219/verify.log)、[形式化依赖](./rulings-20261219/lean.log)和[上卷输出](./rulings-20261219/previous.log)，实测见 [replay.log](./rulings-20261219/replay.log)。递归范围是第十至十八卷各入口登记的检查。
- [separation](./rulings-20261219/separation18.py) 复核估值插值及循环例子。[norm](./rulings-20261219/norm18.py) 核对范数及首个变系数。[edges](./rulings-20261219/edges18.py) 从两种消元次序和两种枚举方向交叉核对。[approx](./rulings-20261219/approx18.py) 取 115 个 Laurent 代入样本并符号核对二次方程。[square](./rulings-20261219/square18.py) 符号核对坐标代换及两组各十一项行列式系数。样本没有假定为 Keller 映射。
- [Lean](./rulings-20261219/Rulings.lean) 46 个子命题，查看每项实际依赖。不能据此声称全体几何证明已经形式化。
- 在本卷目录运行 python -B make_chapters.py 后连续两次运行 xelatex -interaction=nonstopmode -halt-on-error book.tex。实测 [PDF](./rulings-20261219/book.pdf) 61 页，已抽查封面、目录、次数表及系统页。
- 第十八卷 PDF 的 SHA-256 为 `5d8e0136ec834d710e33c4dc76b00b55c991ca8ef40c31646ad869ef98d96baa`，对应已保存文件。

## 第十七卷 · 2026-12-19

使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、Lean 4.37.1 与对应 Mathlib，保留断言。配置 LEAN_PATH 和 Mathlib 依赖路径。从仓库根执行以下命令。

~~~sh
python -B research/tails-20261219/replay17.py --previous
~~~

- [入口](tails-20261219/replay17.py) 比较[十八个独立进程输出的散列](tails-20261219/verify.log)、[Lean 文本](tails-20261219/lean.log)和[上卷输出](tails-20261219/previous.log)。完整运行的结果见 [replay.log](tails-20261219/replay.log)。上卷入口只覆盖其登记检查，未重跑历卷全部试探。
- [交图重算](tails-20261219/cross17.py) 检查行列式和见证。[第二套腿与整数矩阵](tails-20261219/inverse17.py) 核对 7029 组。[按伴随等式反解](tails-20261219/energy17.py) 核对 1125 组和 12 组。两份 .rows 表均按 ASCII 与 LF 保存，默认只读，完整程序重建后逐字节核对。
- [Tails.lean](tails-20261219/Tails.lean) 的 20 个子命题经内核检查。依赖仅为 Lean 标准的 propext、Classical.choice、Quot.sound 的子集。程序和形式化均未证明所有几何输入。
- 论文由本卷目录的 make_chapters.py 从中文 Markdown 生成章节，随后 XeLaTeX 对 book.tex 连续编译两次。保留源文件和 PDF，生成的 part 数字章节已忽略。 PDF 共 56 页，SHA-256 为 5ec607a981c1dffde5c6c436254a113421d0136f62a3ed2bb374a4bbb7b8cae4。

## 第十六卷 · 2026-12-19

从仓库根运行。已用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、Lean 4.37.1 与对应 Mathlib。保留断言，令 LEAN_PATH 包含 Mathlib 和其依赖构建路径，使用 SymPy 的 python 系数后端。入口统一行尾后逐字比较。

~~~sh
python -B research/pencils-20261219/replay16.py --previous
~~~

- [复算入口](pencils-20261219/replay16.py) 核对[本卷十七个程序](pencils-20261219/verify.log)、[Lean 输出](pencils-20261219/lean.log)、[十至十五卷](pencils-20261219/previous.log)和第十五卷六次数域[直接重算](forks-20261215/direct.log)，见[输出散列](pencils-20261219/replay.log)。未重建历卷所有可选大型试算。
- [第 9 行](pencils-20261219/linear16.py) 在有理复数域上对三个行列式作单位理想检验，另有[模 73 直接微分](pencils-20261219/sixpairs16.py)。[第 13 行](pencils-20261219/jets16.py) 在模 181 的二十种有序标记上查满列秩，另以[模 97 的多元环](pencils-20261219/secondcheck16.py)核查秩五、六。提升依赖先证的次数及好约化，未将模素数无解当作特征零无解。
- [第 29 行](pencils-20261219/other16.py) 共用中心的行列式另用 [Hermite 插值](pencils-20261219/hermite16.py)重算，秩四相异中心修正后以[精确计算](pencils-20261219/b4sixteen.py)核验。第 34 行重数计数及判别式算术见[程序](pencils-20261219/last16.py)。
- [Pencils.lean](pencils-20261219/Pencils.lean) 核对十三条独立代数和算术命题，含四阶条件的恒等式及修正后的中心系数。依赖为 propext、Classical.choice、Quot.sound 的子集。未形式化完整几何归约。重建论文在本卷目录运行 python -B make_chapters.py，再连续两次以 XeLaTeX 编译 book.tex。
- [最终论文](pencils-20261219/book.pdf) 共 57 页，XeLaTeX 两遍编译并渲染抽查。Q217 是另附的几何草案，未纳入程序扣除。

## 第十五卷 · 2026-12-16

从仓库根运行。沿用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、Lean 4.37.0-rc2 和匹配的 Mathlib。保留断言并将 Mathlib 及依赖的构建路径加入 LEAN_PATH。第二条与 [direct.log](forks-20261215/direct.log) 比对，两条均使用 SymPy 的 python 系数后端。

~~~sh
python -B research/forks-20261215/replay15.py --previous
python -B research/forks-20261215/direct15.py
~~~

- [重放入口](forks-20261215/replay15.py) 逐字核对[十八个程序](forks-20261215/verify.log)、[十一项声明](forks-20261215/lean.log)、[父卷](forks-20261215/previous.log)及第十四卷差商程序的输出，统一行尾。见[实测的四个 SHA-256](forks-20261215/replay.log)。前卷常规入口沿用，未重建旧卷中未登记的可选大型计算。
- [G204](forks-20261215/first15.md) 的秩四差商得结式公因式 $h^6$，秩三临界值两式有整数 Bézout 证书。另一双片桥长一的配置分别用三阶、五阶或七阶展开。[G206](forks-20261215/conic15.py) 的七个有理方程生成单位理想。[G207g](forks-20261215/field15.py) 在六次域直接核对两次增广秩。[G207k](forks-20261215/quarter15.py) 的模秩提升另以[直接特征零计算](forks-20261215/direct15.py) 重核，$18\times15$ 和 $24\times21$ 两矩阵列秩为 15 和 21。
- [G205](forks-20261215/initial15.py) 的两次三十一次矩阵验证使用不同素数。Q205 各程序仅核对代数式及所列赋值界，不能代替一般性的推导。[余表核对](forks-20261215/count15.py) 把几何排除作为输入。
- [Forks.lean](forks-20261215/Forks.lean) 验证 G203h 的算术、G204b 的链跳跃、G204f 的整数恒等式与无共同根、G206d 的三次重根与平方零截断、G207c 的斜率算术以及 G207i 的中点及阶界。公理依赖均为 propext、Classical.choice、Quot.sound 的子集。未形式化几何归约和全部符号消元。
- 在本卷目录先执行 python -B make_chapters.py，再以 xelatex -no-shell-escape -halt-on-error book.tex 编译两次。SOURCE_DATE_EPOCH 为 1797433200，FORCE_SOURCE_DATE 为 1。[中文 ctexbook](forks-20261215/book.tex) 生成的 [PDF](forks-20261215/book.pdf) 共 61 页，SHA-256 为 5df0e15fdeb62430abafeb54e3249b124ffeb4ab69023f976d57373cae3c8e53。修正初编时的超宽及缺字，终编无相关警告，已抽查渲染页。

## 第十四卷 · 2026-12-15

从仓库根运行以下两条命令。环境为 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0、Lean 4.37.0-rc2 及对应 Mathlib，沿用第十至十三卷的 LEAN_PATH 和依赖。保留 Python 断言。脚本设置 SymPy 的系数后端为 python，矩阵可直接调用 flint。

~~~sh
python -B research/triples-20261215/replay14.py --previous
python -B research/triples-20261215/pairs14.py
~~~

- [重放入口](triples-20261215/replay14.py) 覆盖[本卷九个程序](triples-20261215/verify.log)、[八条 Lean 声明](triples-20261215/lean.log)及[父卷](triples-20261215/previous.log)，统一行尾后逐字比较。[实际输出](triples-20261215/replay.log) 含三个 SHA-256。第十至十四卷常规入口总计六十一个程序及四十七条声明。未重建未列入常规入口的可选大型矩阵。第二条命令单独比对 [Q201d 输出](triples-20261215/pairs.log)。
- [Lean 文件](triples-20261215/Triple.lean) 只证配方与界传递、新极阶、抽象尾树代价、自交取整、局部次数差、分叉贡献和总界的代数步骤。尾树的归纳关系显式写出叶、链和分叉的前提。依赖为 propext、Classical.choice、Quot.sound。曲面几何和解析条件均未由 Lean 形式化。
- 第 16 行重算 80、1965 个带标记中心历史。第 23 行重验有理矩阵秩。第 37 行有两条独立的轴向量约束。G196d 的 228 个矩阵及 G196i 的指定三十一次矩阵均满列秩。这些秩只在列出的次数、方程及支集前提下有排除力。[余表程序](triples-20261215/count14.py) 接受手证删除作为输入，逐条核对并保留全部三条双片。
- [中文论文源码](triples-20261215/book.tex) 先在本卷目录执行 python -B make_chapters.py，再以 XeLaTeX 禁用 shell escape 编译两次。此轮 SOURCE_DATE_EPOCH 为 1797283800，FORCE_SOURCE_DATE 为 1。[PDF](triples-20261215/book.pdf) 共 49 页，SHA-256 为 5e30282614c498010e707d3fde25baea4eb5249bd6de6bb8dcae93d55317a49c。最终编译无缺字和超宽报告，已抽查渲染页。

## 第十三卷 · 2026-12-15

在仓库根目录使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0，保留第十至十二卷的依赖，Lean 4.37.0-rc2 及可由 LEAN_PATH 导入的匹配 Mathlib。启用断言，执行

~~~sh
python -B research/nodes-20261215/replay13.py --previous
python -B research/nodes-20261215/residual13.py
~~~

- [常规入口](nodes-20261215/replay13.py) 将 SymPy 系数后端指定为 python，矩阵程序另直接导入 flint。比较统一行尾后的完整标准输出。[本卷十七项](nodes-20261215/verify.log)、[Lean](nodes-20261215/lean.log)、[旧卷重放](nodes-20261215/previous.log) 与[实际哈希](nodes-20261215/replay.log) 均已提交。第十至十三卷共五十二个常规计算入口与三十九条 Lean 声明，未重建旧卷的可选大型矩阵。第二条命令单独核验待审 Q192 的数值部分，见[输出](nodes-20261215/residual13.log)。
- [Nodes.lean](nodes-20261215/Nodes.lean) 七条声明分别覆盖秩界、亏格矛盾、桥修正、格配对、两种三次或六次轴消元中的代数步骤及折点单根。公理输出只出现 propext、Classical.choice、Quot.sound。未形式化几何归约及一般猜想。
- [二十三次行组合](nodes-20261215/odd23.rows) SHA-256 为 47d093c64bd017f7f4067ebb70793beeb3499fc141847dc85b4c75c659282801。生成算法见 [trace13.py](nodes-20261215/trace13.py)，常规核验由 [odd13.py](nodes-20261215/odd13.py) 独立重建消元式，检查 23173761 个乘积项。二十七次两根各检验十个小矩阵。
- 在 research/nodes-20261215 内运行下列命令生成[中文论文](nodes-20261215/book.pdf)。本次用 Fandol 字体，54 页，复查编译日志、目录、正文公式、末表的渲染。所交付 PDF 的 SHA-256 为 6e801b156fe8561679d5371d42b3dac106c7d695278cff4f691b0ff569c8bc32，重新编译的元数据可变。

~~~sh
python -B make_chapters.py
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
~~~

几何输入和首式降阶仍需独立核对。[计数脚本](nodes-20261215/count13.py) 对比完整极阶和行号，不证明各条排除。

## 第十二卷 · 2026-12-15

使用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、Lean 4.37.0-rc2 及匹配的 Mathlib。启用断言，确保 lean 可导入 Mathlib，保留前卷依赖。仓库根目录执行

~~~sh
python -B research/contact-20261215/replay12.py --previous
~~~

[入口](contact-20261215/replay12.py) 使用纯 Python 的 SymPy 系数后端。它重跑本卷十三个程序及十一条 Lean 声明，逐字比对统一行尾后的标准输出。--previous 另调第十一卷的常规复核，包含第十卷，未重建其可选的大矩阵。三卷共 35 个常规计算入口、32 条 Lean 声明。见[本轮重跑](contact-20261215/replay.log)、[前两卷](contact-20261215/previous.log)、[程序明细](contact-20261215/verify.log)和[公理输出](contact-20261215/lean.log)。本卷 Lean 仅涉及 [Ends.lean](contact-20261215/Ends.lean) 中若干代数非零性、整数不等式和矛盾。逐条输出仅含 propext、Classical.choice、Quot.sound。没有将几何、赋值或猜想全篇形式化。

| 来源 | 精确检查 | 限制 |
|---|---|---|
| review12、ends12 | 差商、迹、行列式、端点缩放与半群缺口 | 输入局部环与收缩模型 |
| multiple12、plane12、term12 | 满秩格、二重平面、四次数域前六项与端点 | 未替代临界位置的唯一性证明 |
| quartic12、slope12 | 顶层、两个线性系统与消元，非平面两树的重数 | 任意长路径见手证 |
| free12、rescue12 | 赋值层多项式与不等式恒等式 | 折点归纳、临界层选择依赖正文 |
| laurent12、last12 | 齐次结式及第 121 行临界中心前九阶 | 仅限所述极阶与图 |
| table12、fan12 | 重新调用 G139b，核对自交、收缩、扇形和两次计数 | 删除条件来自几何手证。先 16 行 44 条，再 13 行 41 条 |

在 [本卷目录](contact-20261215) 中由 make_chapters.py 将 26 个中文章节生成临时 TeX 片段，再两次运行 XeLaTeX。复建环境设置 SOURCE_DATE_EPOCH=1797278400、FORCE_SOURCE_DATE=1。已检查日志及关键页渲染，未见缺字或越界提示。[最终 PDF](contact-20261215/book.pdf) 共 67 页，672366 字节，SHA-256 为 `2084399a1ce5138fda0797aecaa9fb62ebf24825ce85f3e84445a0f8ba18048e`。跨机器重编译可能因字体或发行版产生不同摘要。两份 Q 草稿位于单独的 Markdown 中，未作为论文结论。

~~~sh
cd research/contact-20261215
python -B make_chapters.py
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
~~~

## 第十一卷 · 2026-12-15

在仓库根目录启用断言。环境为 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0，Lean 4.37.0-rc2 及其匹配 Mathlib。Lean 需能直接导入 Mathlib。最短的模 41 复核只需要 Python 标准库。

~~~sh
python -B research/abel-20261215/verify_rows11.py
python -B research/abel-20261215/replay11.py --previous
python -B research/abel-20261215/estimate11.py
~~~

[比对脚本](abel-20261215/replay11.py)设置 SYMPY_GROUND_TYPES=python，依次重跑本卷及上卷的常规 Python 和 Lean 入口，对统一行尾后的完整文本逐字比较。见[四个摘要](abel-20261215/replay.log)、[上卷重跑](abel-20261215/previous.log)、[本卷六程序](abel-20261215/verify.log)及[十个声明](abel-20261215/lean.log)。两卷共 22 个常规程序和 21 项 Lean 声明。另加 --direct 可重做下列较大秩计算。单项可分别运行以下命令，PowerShell 下先把 SYMPY_GROUND_TYPES 设为 python。

~~~sh
python -B research/abel-20261215/verify.py
lean research/abel-20261215/Abel.lean
python -B research/abel-20261215/direct11.py
~~~

- [Abel.lean](abel-20261215/Abel.lean) 逐项列出公理依赖，仅出现 propext、Classical.choice、Quot.sound 或其子集。覆盖行列式分解、代数消元、恢复、原点系数、主元和逆图恒等式。未形式化全部局部环、几何或覆盖论证。
- [direct.log](abel-20261215/direct.log) 对 $n=8$ 独立以模 1151 的首项根 455 运算。权 50 的秩 16576，按纯幂置零后权 48 的秩 65。大矩阵单独运行并保存结果。A71 的模 37 证书另见[第十卷的复算日志](seven-20261215/previous.log)。
- [verify_rows11.py](abel-20261215/verify_rows11.py) 以倒序递推重新求方程和原行倍数，分别累加 4541、146182、9172715 个单项式乘积，得到 $b_7^{14},b_8^{22},b_9^{38}$，无须消元程序、矩阵转储或本机动态库。行次序、字母及伸缩见 [G154](abel-20261215/power11.md)。
- [phase11.py](abel-20261215/phase11.py) 复核 44 对有序互素参数及混合六种次数的计数。[adic11.py](abel-20261215/adic11.py) 复核赋值证明中的代数恒等式。[end11.py](abel-20261215/end11.py)、[dual11.py](abel-20261215/dual11.py) 分别核对临界系数及独立三阶行列式、立方和轴上二次系数。[polar11.py](abel-20261215/polar11.py) 核对首层有理数表、四次转三次、判别式、基阶和负二图。几何输入及 G159j 的对偶化层推理仍为手证。
- [estimate11.py](abel-20261215/estimate11.py) 和[结果](abel-20261215/estimate.log)单列。带符号级数只选试算权，不能用作实际秩。

**可选重建行组合。** 已在支持 AVX-512 VNNI 的 x86-64 环境以 Zig 0.14.1 和 NumPy 2.3.5 运行下列流程。请在工作副本使用，生成器会重新写入三份同名系数文件。中间消元层默认位于临时目录。若自行设置 JC_TAPE，使用空目录。无需保存中间层即可独立复核。[生成日志](abel-20261215/trace.log)记录回代和最终摘要。分块字节内积的每段内维至多 1024，$40+1024\cdot40^2$ 小于有符号 32 位界，模运算后再进下一段。任何生成错误最终都由原行求和直接检出。

~~~sh
zig cc -O3 -march=znver5 -shared research/abel-20261215/mod41.c -o mod41.dll
python -B research/abel-20261215/native11.py ./mod41.dll
python -B research/abel-20261215/trace11.py ./mod41.dll 7 8 9
python -B research/abel-20261215/verify_rows11.py
~~~

**论文。** 在 [本卷目录](abel-20261215) 运行 python -B make_chapters.py，再运行两次 xelatex -no-shell-escape -halt-on-error book.tex。本次以 Fandol 和 SOURCE_DATE_EPOCH=1797276000、FORCE_SOURCE_DATE=1 编译。[PDF](abel-20261215/book.pdf) 共 67 页，SHA-256 为 2fbc28213a62eb31943a7aaa5f97f5560adf2bb50d44904b069531e7e93d260c。抽看封面、目录、长公式、表格、共轭差与复核页，末次无溢出或缺字报告。

## 第十卷 · 2026-12-15

[上卷重跑输出](seven-20261215/previous.log)包含第九卷二十个常规程序、最大行组合和六个 Lean 声明的比对。最后一组 $s=9$ 的行组合有 737079 行，使用 280777 行，共重算 204339100 个单项式乘积，得到指定的七十五次幂。

第十卷采用 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、python-flint 0.9.0，从仓库根目录执行，启用断言。SymPy 的底层整数选 Python，模矩阵单独由 FLINT 计算。下列为兼容 sh 的复算命令。在 PowerShell 下先将环境变量 SYMPY_GROUND_TYPES 设为 python 后运行相同的 Python 命令。

~~~sh
SYMPY_GROUND_TYPES=python python -B research/seven-20261215/verify.py
lean research/seven-20261215/Jets.lean
~~~

[十六个程序的日志](seven-20261215/verify.log)与 [Lean 日志](seven-20261215/lean.log)已保存。Lean 4.37.0-rc2 配匹配的 Mathlib，需在可导入 Mathlib 的环境中执行。逐声明核对，十一项仅报告 propext、Classical.choice 和 Quot.sound。它们覆盖代数消去及不等式，未形式化整个几何证明。

- G133–136 用五次域、无穷桥、负定矩阵、三次曲线、插值、局部平方、结式与独立参数图。G139 用整数表并核对两种方向。B6 记录相位枚举与种子证书。有限样本只解释相应参数。
- [abelcheck10.py](seven-20261215/abelcheck10.py) 直接核验四条系数式、消元差、文献式及二进换元。形式解精确算至十二次，递推见 G152。局部两初值算得 $2,-2$。
- [b2root10.py](seven-20261215/b2root10.py) 用有理运算分别得两个非零整数结式，模七为三、六。[ranks10.py](seven-20261215/ranks10.py) 以素数 1151 验证两个首项根、所有主元、各权齐次矩阵满列秩以及每个变量的纯幂覆盖。最大矩阵 5014 行 4022 列，两个分支秩均为 4022。提升依据和具体次数见 [G151b](seven-20261215/ranks10.md)。
- 其余几何、形式级数及全局延拓仍依赖手证，核查依据见[依赖表](PROOF_DEPENDENCIES.md)。文献核对不假设其最小反例分类已经复审。

在 [卷目录](seven-20261215) 用 TeX Live 2026、ctexbook、Fandol 编译。先执行下列章节生成器，生成的片段由版本库中的 Markdown 复原。此轮设置 SOURCE_DATE_EPOCH=1797272100 和 FORCE_SOURCE_DATE=1。

~~~sh
python -B make_chapters.py
xelatex -no-shell-escape -halt-on-error book.tex
xelatex -no-shell-escape -halt-on-error book.tex
~~~

[论文](seven-20261215/book.pdf)共八十页，已抽查目录、公式、初值、矩阵表和末页。该版 SHA-256 为 436f8e48cfc550b306a5708aa528703836e7243c0764030b777ea00342806281。

## 第九卷 · 2026-12-15

从仓库根目录运行，保持断言启用。本轮使用 Python 3.12.16、SymPy 1.14.0、NumPy 2.3.5 和 Lean 4.37.0-rc2，使用匹配的 Mathlib。第八卷十五个常规程序已重跑，见[原始日志](fibers-20261215/previous.log)，第八卷的十九项 Lean 输出亦已比对。

~~~sh
python -B research/fibers-20261215/verify.py
python -B research/fibers-20261215/verify_rows9.py 9
lean research/fibers-20261215/Witness.lean
~~~

第三条命令需在已能导入 Mathlib 的环境中执行。亦可在相应项目用 lake env lean 和该文件绝对路径。本次各命令完成。

- [常规入口](fibers-20261215/verify.py) 按次序运行二十个脚本，[日志](fibers-20261215/verify.log) 包括旧十三行的恢复、37→20 的整数筛选、三叉图修正后的六个构型、良约化的非零子式、七片六组数值、实种子及三组小行组合。bridge9.py 的中间输出还没有施加后续几何条件。remaining9.py 只重取对应过滤后的数字。negative9.py 在临时副本清零第 2 字节（从零编号）的一个非零系数，验证器按预期拒绝。
- **大例另跑。** [独立程序](fibers-20261215/verify_rows9.py) 只用标准库与文本行系数。$s=6,7,8,9$ 对应权 $44,54,64,75$，非零行数 $57,681,9456,280777$。最大例有 $737079$ 个系数，逐项合并 $204339100$ 次乘积后仅余系数一的 $b_9^{75}$。见[小例](fibers-20261215/small.log)及[完整大例](fibers-20261215/large.log)末尾。power9.rows 的 SHA-256 为 cf763c7c4ac14fd202bc8d0fec276e4ce3a24aef54ec69694bd4ca9b28eb30b0。
- 生成器 [trace9.py](fibers-20261215/trace9.py) 沿用[前卷整数库](boundary-20261215/fast8.c)，本次用 Zig cc、优化 O3、znver5 和共享库选项编译。在兼容该指令集的机器上向脚本传入动态库路径和参数 6 7 8 9，会重新生成系数文件。大例保存的临时分层记录约 26.3 GB，可设置 JC_TAPE 为有足够空间的新目录。独立验证不需要这些临时文件。消元返回的约束秩 43844 和核维数五仅属生成器记录。
- [Witness.lean](fibers-20261215/Witness.lean) 的六项检查为域中行组合的代入、Clifford 算术、双投影预算、模四范数、单轴不等式及九片集中。逐项输出的依赖只有 propext、Classical.choice 和 Quot.sound，见 [Lean 日志](fibers-20261215/lean.log)。没有形式化整套几何、数域提升或七十余万行系数。
- B6 的 [find9.c](fibers-20261215/find9.c) 只生成候选，不参与认证。even9.py 读取 even9.txt，整数检验 14、17、6 个实种子及其 84、85、84 个不同相位系数。many9.py 另核对十二次的 88 个实中心及 704 个系数。隐函数、覆盖及路径论证仍须手工复核。

**中文稿。** 在 research/fibers-20261215 运行以下命令生成各章和 PDF。需要 XeLaTeX、ctex 与 Fandol 字体。两遍编译通过，无缺字和超宽行警告，抽查标题、行表、消元、总结及末页。交付的 101 页 [PDF](fibers-20261215/book.pdf) 的 SHA-256 为 dbdb4787333712a03d1f774b57c913a850f6c7a9c72ba9496b2175db9c7d5127。重编的元数据可能因环境而异。

~~~sh
python -B make_chapters.py
xelatex -no-shell-escape -halt-on-error book.tex
xelatex -no-shell-escape -halt-on-error book.tex
~~~

本轮还检查 Git 对象、分支父链、基线 KIT 摘要、相对链接和空白差异。没有将未改动的历史压缩包重复提交。

## 第八卷 · 2026-12-15

从仓库根目录执行，保留断言。环境为 Python 3.12.16、SymPy 1.14.0、NumPy 2.3.5、Lean 4.37.0-rc2 和配套预编译 Mathlib。上轮 [九个常规程序](boundary-20261215/previous.log)、Weights.lean 和 pivot7.py 参数一至七已重跑。第七卷参数八大消元本轮未重跑。

~~~sh
python -B research/boundary-20261215/verify.py
lean research/boundary-20261215/Bounds.lean
~~~

| 文件 | 实验及其边界 |
|---|---|
| [verify.log](boundary-20261215/verify.log) | 15 个脚本。audit8 不用 Smith，复核 15 行及 17 个轨道。cable8 直接检查前四个参数的整数关系，斜率式另检至 200。transfer8 复核微分和转移式。bend8 核对指定表的区间及组合计数。 |
| 同一日志中的几何计算 | six8、two8 复算端部和二重覆盖。model8 核对临界方程及有理数域单位理想。next8 核对 13 行。weighted8、ninth8、fourth8、bridge8 检查交数、根差、雅可比、留数及双片解消图。均不能独立验证曲面模型或排除范围。 |
| [Bounds.lean](boundary-20261215/Bounds.lean)、[lean.log](boundary-20261215/lean.log) | 19 项声明，依赖输出仅 propext、Classical.choice、Quot.sound。末三项是 G116 中链系数不等式和两条分歧时的整数矛盾。没有形式化全部解析估计、曲面理论或一般猜想。 |
| [power.log](boundary-20261215/power.log) 及常规日志 | residual8 与 reciprocal8 的递推在 $l=10,s=9$ 比对 23170 个非零项。power8 使用有界分段内积，要求完整 binary32 乘加，不可混用降低精度的矩阵乘法。$s=6,7,8$ 的目标幂为 11、18、32，零度为 13、7、2。 |

### 独立整数运算与参数九

另用 Zig 0.14.1 的 C 编译器，在支持 AVX512F、BW、VNNI 的 Windows 主机执行。原生库和大矩阵是运行产物。以下命令使用与本轮相同的处理器目标，需要匹配指令集。大例单列，建议预留至少 48 GB 可用内存。

~~~sh
zig cc -O3 -march=znver5 -shared research/boundary-20261215/fast8.c -o fast8.dll
python -B research/boundary-20261215/lift8.py fast8.dll test 6 7 8
python -B research/boundary-20261215/lift8.py fast8.dll 9
~~~

[小例及内核验证](boundary-20261215/native.log)与第一算法的零度和目标幂一致。两种消元共用方程，方程另由倒置递推验证。[大例](boundary-20261215/nine.log)为权 75 的 $737079\times577227$ 矩阵，保留约束 $74591\times43849$，秩 43844，核维数五，首坐标恒零。此处秩指保留约束矩阵，原矩阵秩为 577222。仅对最大例完成一次整数消元。尚缺可脱离该消元器复验的行组合，详见 [A67–68](boundary-20261215/lift8.md)。

### 论文

在 research/boundary-20261215 目录运行以下命令。使用带 Fandol 字体、ctexbook 和 XeLaTeX 的 TeX 环境。此轮构建设置 SOURCE_DATE_EPOCH=1797264300 和 FORCE_SOURCE_DATE=1。不同 TeX 发行版生成的 PDF 字节可能不同。

~~~sh
python -B make_chapters.py
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
~~~

[PDF](boundary-20261215/book.pdf) 共 101 页，含 34 章。第二遍日志未见缺字、越栏或警告。抽查目录、表格、七链限制、结论和复算页。此版 SHA-256 为 4f445e04c7f4e53910524abfad33cf828d11a1a9423318133989d9a91ad87138。

## 第七卷复算 · 2026-12-14 启动

在仓库根运行，保留 Python 断言。此次使用 Python 3.12.16、SymPy 1.14.0、NumPy 2.3.5、OpenBLAS 全精度双精度乘加和 mpmath 1.3.0。已将[第六卷九项](recurrence-20261214/previous.log)及该卷两份 Lean 输出与上轮记录对照。

```sh
python -B research/recurrence-20261214/verify.py
python -B research/recurrence-20261214/pivot7.py
DETAIL=1 python -B research/recurrence-20261214/pivot7.py 8
lean research/recurrence-20261214/Weights.lean
```

PowerShell 下第三条先设 `$env:DETAIL='1'`，再运行 `python -B research/recurrence-20261214/pivot7.py 8`。这一步内存开销大，单列执行，建议使用有数十 GB 可用内存的机器。前两条复算无需先生成矩阵或手工输入任何旧表。

| 记录 | 实际覆盖 |
|---|---|
| [verify.log](recurrence-20261214/verify.log) | 九个脚本。direct7 直接微分核对八个参数的正次余式，六个小矩阵对照完整消元。abel7、strict7 核对符号恒等式及有限整数界，含模 37 的次数六。 |
| 同上，几何部分 | checkgeo7、braid7、link7 和 checklink7 重建 18 行、15 行合法递降、5 行传递、17 个轨道。两个方向各自恢复经线和边矩阵，共用 SymPy 的 Smith 标准形。checkbend7 和 checkbend_extra7 验证指定曲线的区间与避让，不验证全局拓扑。 |
| [pivot.log](recurrence-20261214/pivot.log) | 参数一至七，参数二分别跑两个有理分支。参数六、七的矩阵权为 52、60，列数 13338、51755，所选满阶子式模 311 为 69、22。 |
| [eight.log](recurrence-20261214/eight.log) | 参数八逐权到 62，133089 行、108456 列，子式为 106。权十七关系的轴系数为 143，未直接消失的变量权为六。日志中的 -1 表示使用混合单项式。 |
| [Weights.lean](recurrence-20261214/Weights.lean) 及 [lean.log](recurrence-20261214/lean.log) | Lean 4.37.0-rc2，使用配套预编译 Mathlib 和其依赖，十六项声明均通过，打印的依赖限于 propext、Classical.choice、Quot.sound。含混合单项式、若干系数与次数运算和交型推导最后的算术。未形式化几何归约、辫、秩计算或一般猜想。 |

A47 的矩阵内积使用可精确表示的小整数，程序逐次检查内维与素数平方的乘积小于二的 53 次方。运行环境必须使用完整 binary64 普通乘加。参数六至八独立比对的是全部余式系数，只有参数一至五用第二套程序消元整个矩阵。索引摘要用于核对选行选列的次序。

```sh
cd research/recurrence-20261214
python -B make_chapters.py
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
```

[第七卷 PDF](recurrence-20261214/book.pdf) 由十四章 Markdown 与 [ctexbook 主文件](recurrence-20261214/book.tex) 生成。TeX Live 2026、Fandol、构建时间参数 SOURCE_DATE_EPOCH=1797260400、FORCE_SOURCE_DATE=1。43 页，第二遍无缺字或越界警告。已提取文本并渲染逐页图像，抽查封面、目录、公式、矩阵和末章。存档 SHA-256 为 `10799be7d6ea854a1398b1bafca1d9d4748ef174c22973bea28cfeca006718b8`。

## 第六卷复算

在 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0 下，从仓库根运行，不关闭断言。第五卷的七项另已重跑，见 [previous.log](levels-20261214/previous.log)。第六卷九个脚本全部通过，见 [verify.log](levels-20261214/verify.log)。

```sh
python -B research/levels-20261214/verify.py
lean research/levels-20261214/Families.lean
lean research/levels-20261214/Ends.lean
```

- [audit6.py](levels-20261214/audit6.py) 测 720 个置换模型、240 个形式根簇和 54,726 项整除。[families6.py](levels-20261214/families6.py) 核对四个次数的参数图及雅可比，另有 173,603 项互素检验和 29,232 组数字条件。均未判定几何可实现性。
- [lower6.py](levels-20261214/lower6.py) 计 2,848 次转移、59,940 组终端参数和 529 组自同构对照。[section6.py](levels-20261214/section6.py) 核验两张图及除子次数。[jets6.py](levels-20261214/jets6.py) 验证显式基的四个元素、两条逆公式及行列式全部系数，并对照 906,000 行的维数。
- [eliminate6.py](levels-20261214/eliminate6.py) 在有理数域或二次数域中消元，再在素数 1009 下对齐次系数矩阵作精确行消元。$j=1,\ldots,5$ 用权 $6,20,21,27,33$，列满秩分别为 $2,20,63,277,1060$。第二个参数的两个有理根分别计算，另外四个参数每个取一共轭代表。结论依赖 [A43–44](levels-20261214/rank6.md) 的权、非零斜率与子式提升。
- [four6.py](levels-20261214/four6.py)、[more6.py](levels-20261214/more6.py)、[block6.py](levels-20261214/block6.py) 使用前卷脚本，近似值只用于寻找区间或逆矩阵。四伴随总数 $\binom{139}4=14891626$。最后一条直弧的 278 段连续追踪通过，但另一支阻挡证书也通过。不得把程序退出成功理解成这条路径可用。
- Lean 4.37.0-rc2，沿用前卷的 Mathlib 预编译环境。[Families](levels-20261214/lean.log) 九项与 [Ends](levels-20261214/ends.log) 六项的依赖打印均只含 propext、Classical.choice、Quot.sound。它们验证局部算术和行列式，不含 Puiseux 归约、有限覆盖、拓扑、数域消元或整个猜想的形式证明。

论文在 research/levels-20261214 内运行以下命令。已检查 XeLaTeX 输出无缺字及越界警告，用 Poppler 渲染 47 页，抽看封面、目录、秩表及卷末。提交版 [book.pdf](levels-20261214/book.pdf) 的 SHA-256 为 `853d5cd783cd0aec839f9237b5d0a6e706f119d39bc48eafed32f59651474ace`。

```sh
python -B make_chapters.py
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
```

## 第五卷复算

Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0。仓库根目录分别运行以下命令，均已检查退出状态。须开启 Python 断言。Lean 沿用第四卷预编译 Mathlib 设置。

```sh
python -B research/bounds-20261214/verify.py
lean research/bounds-20261214/Bounds.lean
```

[复算入口](bounds-20261214/verify.py)及[七个脚本输出](bounds-20261214/verify.log)。程序核对指定身份式、曲线样本及区间条件。没有将有限试验用于推出一般性。旧压缩工程的 5115 项重建采用第四卷的记录，未重新生成原始资料。

| 程序 | 实际核验 |
|---|---|
| [proofchecks5](bounds-20261214/proofchecks5.py) | 两个双覆盖和 24 组曲线结式，9926 个末级整数间隙、10786 组末端参数，二次型改变量，四阶消去和 48 组加权散度。 |
| [self5](bounds-20261214/self5.py) | 960 个中心模型、5412 组 Riemann–Hurwitz 算术、15016 个交换置换和六对曲线。交数依次为 20、28、10、28、20、28。未验证解消或拓扑。 |
| [audit5](bounds-20261214/audit5.py) | 外和及末阶、严格二次规范例、二阶作用的 $3a^5/2$ 障碍、无作用见证的 $-27/112$ 和 $-27/2$。 |
| [top5](bounds-20261214/top5.py) | 叶权递推与端点极限、4380 个有理不等式、五组多项式规范对。未检验所有反向树。 |
| [gap5](bounds-20261214/gap5.py) | 9 个复合自同构各取三条切片，5 个最大公因数例各取两条切片，另对 A27 的角方程和首项做符号化简。 |
| [triple5](bounds-20261214/triple5.py) | 重算 B6-5 的 154 段。B6-6 复路 259 段，正实路 $1+53+1$ 段，外路 $1+148+131$ 段。 |
| [seven5](bounds-20261214/seven5.py) | B6-7 的 64 和 $1+217$ 段，B6-8 的 201、12、$9+1$、$1+244$ 段。三伴随分类数 $333549+280+104160=\binom{139}3$，前项由上一程序给出。此为按轨道和选择规则计数，没有逐一构造 437989 个覆盖。 |

**Lean 4.37.0-rc2**，Mathlib f1d23bf8abfec4356d6244d4312d37a6d53bc89a。[源文件](bounds-20261214/Bounds.lean)及[输出](bounds-20261214/lean.log)。normalJet 检查有限截断的阶数，lastGap 检查两个不等整数的乘积，terminal、matched、self 检查 G31–32 的数值推论，largeIntersection、oneTied 检查 G39 的两种乘积估计。七项只引用 propext、Classical.choice 和 Quot.sound。Lean 中的几何不等式均为显式假设，解析、拓扑与曲面证明没有整体形式化。

**中文论文。** 在 research/bounds-20261214 中运行 `python -B make_chapters.py` 后两次运行 `xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex`。沿用 TeX Live 2026 和 Fandol，未见溢出版心或缺字警告。已用 pdftotext、pdftoppm 检查 [47 页 PDF](bounds-20261214/book.pdf)，抽查第 1、2、13、37、47 页。SHA-256 为 a125484fbb9107f16b7accbfcf8e5b0e24015bfe9c3c0d5b42cb145509e3f55b。

## 第四卷复算

本轮 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0。沿用前卷依赖，须开启断言。以下命令在仓库根运行。已执行并检查退出状态。

```sh
python -B baseline/verify_project.py --rebuild-braids
python -B research/slices-20261214/verify.py
python -B research/seven-20261214/verify.py
lean research/seven-20261214/Rigidity.lean
lean research/seven-20261214/Blocks.lean
```

[历史重建](seven-20261214/rebuild.log)重新匹配 5,115 段全部字段。Windows 初次嵌套解包遇到 WinError 267，缩短当前进程临时目录并重跑成功。无改动原稿。[第三卷六项](seven-20261214/previous.log)及[第四卷十二项](seven-20261214/verify.log)均通过。

| 程序 | 核验范围 |
|---|---|
| [seven](seven-20261214/seven.py) | 核对两个七阶局部模型的完整雅可比。对照 C13 必要筛的 38,960 个输入有 533 个通过。 |
| [tree_audit4](seven-20261214/tree_audit4.py)、[high4](seven-20261214/high4.py)、[four4](seven-20261214/four4.py) | 八片两例的第二坐标分别有 873 和 854 个单项式，完整雅可比按有理数复核。三层等号样本第十二项的极点阶为 35。四层最小模型验证三个权、七列行列式、差分和常数解微分。 |
| [obstruction4](seven-20261214/obstruction4.py)、[binary4](seven-20261214/binary4.py) | 素数障碍五行与第五层增量。横向指数 12、24、48 三例的检验基秩为 3、7、15，检查尺度、两项留数比。 |
| [passport4](seven-20261214/passport4.py) | A16 对照 C14–C16 的 17,970 组中 418 组通过，对照 C17 的 38,960 组中 533 组通过，与 seven.py 的七阶网格重复，不累加计数。4,992 个单特征对指定作用输入与 C18 相符，其中 245 个通过。另验五个全深度次数及 1224 片例的跳标号解。 |
| [eight4](seven-20261214/eight4.py) | 横向指数七的 77,000 组中 368 组通过，八的 52,500 组中 172 组通过，并核对六组指定作用正反例。与 A16 共享部分数学推导，并非独立存在证明。 |
| [immersed4](seven-20261214/immersed4.py)、[g22check4](seven-20261214/g22check4.py) | 四标号平均式 25 个对角、85 个不交尺寸，五边形的误用反例。494 个分块计数、369,556 对交换子及 22,968 个对角项代换。未验证交数几何。 |
| [pair4](seven-20261214/pair4.py)、[pair31](seven-20261214/pair31.py) | 两类共轭对的有限域分解及相位，复盘包围。先验 17 段、326 段、32 个符号、12 和 5 段四相位条件，再验三十一次轨道 154 段。群作用推论、极阶和经线同痕另见手证。 |

**Lean。** 使用 Lean 4.37.0-rc2 与 Mathlib f1d23bf8abfec4356d6244d4312d37a6d53bc89a，沿用下文的 LEAN_PATH 方法。[Rigidity.lean](seven-20261214/Rigidity.lean) 的 lowMultiple、kernel、passportBound、zeroCluster 验证 C18 微分核中的多项式唯一性、次数界和 C17 的零子簇算术。[Blocks.lean](seven-20261214/Blocks.lean) 的 flip、opposite、movesHalf 证明传递族同时保持两个不同二分时，将一个二分送到另一个至少移动一半片。见[输出一](seven-20261214/lean.log)、[输出二](seven-20261214/blocks.log)。七项只引用 propext、Classical.choice、Quot.sound 的子集。尚未形式化解析、曲面交数或拓扑拼合。

**排版。** [第四卷](seven-20261214/book.pdf) 87 页、32 章及文献索引。进入 research/seven-20261214 后，运行 `python -B make_chapters.py`，再两次运行 `xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex`。使用前卷本地 TeX Live 2026 及 Fandol 格式。已用 pdftotext 检查分页，用 pdftoppm 渲染全书并抽查封面、目录、积分、表格、扭转、等号章与索引。最终无溢出版心或缺字警告。存档 PDF 的 SHA-256 为 79960dee340eabc48da565b92bfadebe1ee92dbbb484cd6de0f4090636acfd05。

## 第三卷复算

与第二卷相同的 Python 3.12.16、SymPy 1.14.0、mpmath 1.3.0、NumPy 2.3.5 环境。从仓库根运行，不能使用 -O。

```sh
python -m pip install -r requirements.txt mpmath==1.3.0
python -B baseline/verify_project.py --rebuild-braids
python -B research/contact-20261214/verify.py
python -B research/slices-20261214/verify.py
python -B research/slices-20261214/crosscheck.py
lean research/slices-20261214/Arithmetic.lean
```

前三组核验均退出 0。[原卷及嵌套证书](slices-20261214/rebuild.log)完成 5,115 段逐字段重建，[第二卷](slices-20261214/previous.log)再次通过，[第三卷](slices-20261214/verify.log)有六项。

| 库内脚本 | 实际复核范围 |
|---|---|
| [jets.py](slices-20261214/jets.py) | 在有理数域生成 C8 方程及逆元条件，Gröbner 基检查八个普通、两个等变小例。没有对大输入的时空保证。 |
| [models.py](slices-20261214/models.py) | 按四次式取余后精确检验整个 $(6;10,13)$ 多项式对的雅可比及单位常项。另有 24 个单根样本、C9b 的 15 个标记根、C11 有理微分方程算例与 C12 的反例。复核 C15 的一般四次系数、判别式与两族各 15 个样本。 |
| [sieve.py](slices-20261214/sieve.py) | G7 对 $2\le e\le8$ 的筛选结果与手证一致，$e=8$ 仅余 $(m,c)=(1,13)$。复核 G8 的两个约数列表。较晚的标号由 C13 排除，筛的通过本身不证明存在。 |
| [review12.py](slices-20261214/review12.py) | 从前卷 88 个种子出发，浮点数只提议有理点和矩阵，验收为整数或有理数。复核中心、梯度和二阶导数、压缩界与系数间隙。Cauchy 估计、相位去重及几何推导另由手证。 |
| [adjacent.py](slices-20261214/adjacent.py) | 调用前卷两个程序，核验旋转相位结式的十一个严格同号系数、从 $7/20$ 开始的正实高度及计数。未认证经线同痕。 |
| [global.py](slices-20261214/global.py) | 四个有限芽的结式、交数、Milnor 数、共轭差阶及最低权。有限算例不承担 G1–G8 的一般论证。 |

另运行 [crosscheck.py](slices-20261214/crosscheck.py)，[输出](slices-20261214/crosscheck.log)记录 $2\le r\le12,1\le m\le6,2\le e\le6$ 和程序指定的一、二特征对输入，共 17,970 组。分类判为可行的 418 组均未被必要条件筛误杀。对 $(6;9,11)$ 和 $(6;9,13)$ 的 $e=6,m=1$ 结果不同。此为一致性测试，未声称对所有通过筛的组合构造了芽。

**形式化范围。** Lean 4.37.0-rc2 配合 Mathlib 提交 f1d23bf8abfec4356d6244d4312d37a6d53bc89a。沿用下文 LEAN_PATH 设置。[源文件](slices-20261214/Arithmetic.lean)与[内核输出](slices-20261214/lean.log)记录 childStep、strictDrop、lastSplit、reverseStep 四个命题。验证从给定阶等式推出子簇增量、标号严格下降、逐根两侧不等式和不变簇反推分母及界。只报告 propext、Classical.choice、Quot.sound 三项标准依赖。没有形式化 C11 的 Laurent 重排、解析输入、极点计数和全局拼合。

**论文。** 在 research/slices-20261214 运行以下命令，沿用第二卷的 TeX Live 2026、Fandol 和临时重建的格式。

```sh
python -B make_chapters.py
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
```

[成稿](slices-20261214/book.pdf) 37 页，十章及引用索引，SHA-256 为 324db452cee1dec06bfedb6d9c86cc3eaaa8d2e51d00e9892232db5f818fd3de。已用 pdftotext 核对分页、pdftoppm 渲染并抽查目录、公式、表格与索引。最终无越界盒或缺字报告。目录中的 part0.tex 至 part9.tex 由 Markdown 生成。

## 可复算入口

以下命令以仓库根目录为起点。Python 3.12.16，SymPy 1.14.0，NumPy 2.3.5，mpmath 1.3.0。启用断言，未用 -O。SageMath、Singular、GAP 在本轮命令路径中未找到，未作为证据。

```sh
python -m pip install -r requirements.txt mpmath==1.3.0
python -B baseline/verify_project.py --rebuild-braids
python -B research/contact-20261214/verify.py
python -B research/contact-20261214/inventory.py
```

- [原卷和五层前卷日志](contact-20261214/rebuild.log) 对应第一条复算，退出码 0。24 个本卷摘要匹配，K98 模 757、K83 模 227 不可约性和代表射线复算通过，逐层重建 5,115 段标记辫，所有字段一致。脚本还检查了前卷校验清单。日志不能认证拓扑输送。
- [新增计算日志](contact-20261214/verify.log) 对应第二条复算，退出码 0。audit.py 复算高度和有理模型。verify_m2.py 检查 88 个不同的实中心、复多圆盘上的收缩、非零第十三项及第十一项的统一扰动界。general.py 验证结点模型及 492 个部分分式样本。realize.py 精确构造 C7 首例的全多项式恒等式。companions_extra.py 也运行 companions.py，覆盖域范数、实高、旋转射线和第八、九阶符号。
- [原树清单](contact-20261214/inventory.log) 的生成另向 inventory.py 传入临时文本目录，需 pdftotext 和历史提交 1252503。无参数时仅输出 Git 清单统计及 ZIP 树摘要、检查全部内部 CRC。公开副本的 KIT-SHA256SUMS 记录原版，修改研究记录后可用 git show 从基准提交取原字节核对。未重写旧摘要。
- 双精度 [search_real.py](contact-20261214/search_real.py) 只用于发现实起点。搜索输出可能随平台而变，证书使用固定 [seeds.txt](contact-20261214/seeds.txt)。mpmath 仅提议中心和逆矩阵，验收测试 全用整数向外舍入。程序没有枚举全部复解。

## Lean

Lean 4.37.0-rc2，Mathlib 提交 `f1d23bf8abfec4356d6244d4312d37a6d53bc89a`。本轮用预编译库，将 Mathlib 与其依赖的构建目录加入 LEAN_PATH 后执行。也可在相同版本且已构建的 Mathlib 项目中用 lake env lean 后接源文件的绝对路径。

```sh
lean research/contact-20261214/Audit.lean
lean research/contact-20261214/Certificate.lean
```

[Lean 输出](contact-20261214/lean.log) 中两个文件均成功。Audit 只需 Std，证明根重符号和自然数分母增长。Certificate 用 Mathlib，证明在完备赋范加法群中，给定单射、中心位移及 Lipschitz 界后，闭球中方程有唯一根。五条定理的 #print axioms 只列 propext、Classical.choice、Quot.sound。无跳过证明或自设公理。区间程序的正确性、导数界到 Lipschitz 界的桥接、复几何、拓扑和主猜想都没有由 Lean 验证。

## 中文续卷

```sh
cd research/contact-20261214
python -B make_chapters.py
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
```

[中文续卷](contact-20261214/book.pdf) 使用 ctexbook、Fandol 字体和 TeX Live 2026。make_chapters.py 从分章 Markdown 生成局部 TeX 文件，另直接输入 degree12.tex。此机旧格式与更新后的宏包版本不一致，首次编译中止。在临时目录用下列命令按现有宏包重建专用格式，将该目录放在 TEXFORMATS 搜索路径前端后编译成功，未改动系统安装。

```sh
xetex -ini -etex -no-shell-escape -jobname=xelatex -progname=xelatex -interaction=nonstopmode -halt-on-error xelatex.ini
```

核对了 PDF 文本和渲染页，修正目录标题与长公式换行。环境和字体版本变化会影响 PDF 字节。原卷和本轮数学复算均不依赖本地历史目录。

## 复核边界

查阅 Chau 定理 1 的次数和源坐标假设，Orevkov 引理 2.1 的链端点及引理 5.2 的局部次数相等前提，Favre–Ruggiero §5.1 的循环商描述，链接见[依赖表](PROOF_DEPENDENCIES.md)。保留这些外部依赖。没有重算 Guccione 等人的分类，没有逐篇复证历史 PDF，也没有把局部分支模型识别为真实 Keller 反例。
