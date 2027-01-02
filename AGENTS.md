# 二维雅可比猜想研究

## 第一百一十四卷后的研究入口

在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。读 [下一步](research/NEXT_TASK.md) 并核实最新头，保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不重置、不清理、不合并，不操作旧盘或其他项目。

- 先审 [G7736](research/resonance-20270102/nogap114.md) 的特征条件和 [G7804](research/resonance-20270102/residuesfree114.md) 的零次、临界层。[G7805](research/resonance-20270102/futuremethodopen114.md) 的函数坐标不保证多项式性。把 [G7791](research/resonance-20270102/partialjac114.md)、[G7795](research/resonance-20270102/secondtarget114.md) 用于整性传递时先核对完整雅可比方程、所选图的支撑和限制。
- [G7782](research/resonance-20270102/targetcondition114.md) 只排除 [G7748](research/resonance-20270102/caseform114.md) 的三图输入。[G7784](research/resonance-20270102/conditionk3114.md) 依赖 [G7408](research/mixed-primitives-20270102/mixedinput110.md)、[G7437](research/mixed-primitives-20270102/mixedresult110.md) 的几何条件。检查 [G7758](research/resonance-20270102/directorder114.md)、[G7773](research/resonance-20270102/recompute114.md)、[G7777](research/resonance-20270102/repetitions114.md)、[G7779](research/resonance-20270102/locallift114.md) 的程序接口及提升。自由量未必整，严禁直接约化未知的复解。
- 本卷默认重放用 `python -B research/resonance-20270102/replay114.py`。分段历史范围见 [验证](research/VERIFICATION.md)。继续保存证明、反例检验、源码、日志、中文论文及九份记录，在同一独立分支和 PR 交付，严守局部与一般命题的边界。

## 第一百一十三卷后的研究入口

在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。先核对本地与远端头及 [下一步](research/NEXT_TASK.md)。不重置、不清理、不合并，不访问旧盘或其他项目。

- 审查 [G7697](research/six-layers-20270102/impossible113.md) 时从 [G7667](research/six-layers-20270102/nextlow113.md) 的代数输入逐条开始。[G7700](research/six-layers-20270102/geometryresult113.md) 依赖 [G7408](research/mixed-primitives-20270102/mixedinput110.md)、[G7437](research/mixed-primitives-20270102/mixedresult110.md) 的几何假设，短边九并未全部排除。数表、两条坐标计算及局部形式证明的接口见 [G7711](research/six-layers-20270102/listcheck113.md)。
- 一般正参数从 [G7712](research/six-layers-20270102/generaljac113.md)、[G7719](research/six-layers-20270102/kernelbasis113.md)、[G7722](research/six-layers-20270102/omitfirst113.md) 开始。首式用 [G7628](research/edge-reduction-20270102/compressed112.md) 的次数与 [G7637](research/edge-reduction-20270102/modulochoose112.md) 的子集和条件。系数矩阵可以在整系数环中提升，真实自由量未必整。禁止把一个剩余域点、数值猜测或缺失的证明步骤当作全体结论。
- 本卷默认重放入口为 `python -B research/six-layers-20270102/replay113.py`。分段历史范围见 [验证](research/VERIFICATION.md)。每轮继续保存推导、精确源码、日志、中文论文和九份记录，在原独立分支及 PR 交付。

## 第一百一十二卷后的研究入口

在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，先核对本地提交、远端与 [下一步](research/NEXT_TASK.md)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不重置、不清理、不合并，不访问旧盘和其他项目。

- 从 [G7587](research/edge-reduction-20270102/algebraicexit112.md) 的一元良约化、[G7593](research/edge-reduction-20270102/identitytable112.md) 的八元多项式恒等式、[G7605](research/edge-reduction-20270102/singlefour112.md) 的特征零排除和 [G7606](research/edge-reduction-20270102/conditionalfour112.md) 的几何输入分别复查。运行 `python -B research/edge-reduction-20270102/products112.py` 可用标准库核乘。任意幂右端的无条件版本有 [G7582](research/edge-reduction-20270102/totaldegree112.md) 的反例。
- [G7627](research/edge-reduction-20270102/conditionals112.md) 只判定零参数的两次修正。[G7635](research/edge-reduction-20270102/freescale112.md) 对正参数计数。下一组 $(11,7)$ 以 [G7644](research/edge-reduction-20270102/weightend112.md) 的商环和 [G7647](research/edge-reduction-20270102/nextscope112.md) 的原权分次为起点。禁止把零参数的二阶行列式直接用于正参数。
- 继续审查多分量、其他混合根集和一般方法。每轮保存精确证书、原始日志、形式依赖和中文论文，维护九份记录。区分手写证明、局部形式化与有限计算。

## 第一百一十一卷后的核查顺序

在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。核对远端、本地、未提交改动和 [下一步](research/NEXT_TASK.md)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不重置、不清理、不合并，不访问旧盘或其他项目。

- 先审 [G7525](research/quadratic-edge-20270102/firstblock111.md) 的独立两环命题。按 [G7497](research/quadratic-edge-20270102/certificate111.md) 核乘四个整数恒等式，用 [G7517](research/quadratic-edge-20270102/consistency111.md) 的平方冲突与 [G7538](research/quadratic-edge-20270102/minors111.md) 的七列独立分别检查。再审 [G7526](research/quadratic-edge-20270102/specialexclude111.md) 从普通矩形到两环输入的每项几何前提。最小参数的排除限于短边九、至少两个不同首根、所有高重根在模数三局部取等且 $(u,v)=(3,2)$。
- 对一高一低且 $a_0=0$，核 [G7558](research/quadratic-edge-20270102/homogeneous111.md) 的截断、[G7559](research/quadratic-edge-20270102/capsecond111.md) 的两次展开和 [G7566](research/quadratic-edge-20270102/conditionalgeneral111.md) 的必要条件。下一组参数的有限域计算须覆盖代数闭包且证明非退化解可以约化。另行研究正参数、其他根集、多分量和一般路线。
- 保留源文件、证书表、Lean 依赖、逐卷重放和中文论文。更新九份记录。分开记录默认重放、分段重放和原生递归重放。检查前卷路径可执行 `python -B research/quadratic-edge-20270102/bridge111.py --check-only`。

## 第一百一十卷后的研究入口

按最新指示在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。核对本地与远端版本、未提交改动和 [下一步](research/NEXT_TASK.md)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不重置、不清理、不合并，不访问旧盘及其他项目。

- 从 [G7408](research/mixed-primitives-20270102/mixedinput110.md) 的假设读 [G7437](research/mixed-primitives-20270102/mixedresult110.md)。只有在至少两个不同纵首根、全部高重根满足指定局部等号且 $B=9$ 时，本卷才把可能性压到一高一低。保留 [G7404](research/root-jets-20270102/costbound109.md) 及本卷的共同几何前提。
- 从 [G7487](research/mixed-primitives-20270102/conjectureexit110.md) 接着检查三张图。对每个候选式先验 [G7473](research/mixed-primitives-20270102/thirdjac110.md) 的完整行列式，再用 [G7478](research/mixed-primitives-20270102/cubicroots110.md)、[G7481](research/mixed-primitives-20270102/recoverx110.md) 和 [G7482](research/mixed-primitives-20270102/smallweight110.md) 检查能否回到原平面。未经实际复核的符号解不能当作反例。
- 保留原始计算表、Lean 源码及依赖、默认重放与中文论文。分开记录局部形式定理、完整整数恒等式、样本验证与待复核的几何推理。继续研究混合根集、多分量和一般证明，维护九份记录。

## 第一百零九卷后的核查顺序

保持在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，先核对本地和远端提交、未提交内容及 [下一轮起点](research/NEXT_TASK.md)。保留早先的 `research/contracted-lines-20261229/PAUSE.md`，不擅自合并、不重置或清理、不访问旧盘和其他项目。

- [G7404](research/root-jets-20270102/costbound109.md) 的整族排除限于普通矩形中至少有两个不同纵首根、没有低重根且所有高重根在模数三局部取等。核对 [G7303](research/local-quotients-20270102/modulusthree108.md)、[G7329](research/root-jets-20270102/othermean109.md)、[G7330](research/root-jets-20270102/inversechange109.md)、[G7349](research/root-jets-20270102/inversevalues109.md) 的几何与原函数输入后，再查 [G7377](research/root-jets-20270102/totalderivative109.md) 的次数上界及三个边界。
- [G7363](research/root-jets-20270102/integeridentity109.md) 的整系数恒等式、[G7386](research/root-jets-20270102/formalspan109.md) 的两个多项式命题和 [G7393](research/root-jets-20270102/testfortynine109.md) 的乘子表承担不同步骤。保留全部表格、源码、原始输出和中文 ctexbook。报告时分别说明手写几何证明、Lean 的结论、精确多项式计算和参数抽查。
- 从 [G7407](research/root-jets-20270102/finale109.md) 开始重新处理低重根的极点，另查 [G7405](research/root-jets-20270102/consistency109.md) 非取等的局部贡献和一般方法。继续维护九份研究文档。没有一般性证明或真实反例之前，保持猜想未解决的状态。

## 第一百零八卷后的核查顺序

在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留旧有未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。先核对远端、本地提交及 [下一轮起点](research/NEXT_TASK.md)，不清理、重置、合并或改动旧盘及其他项目。

- 用 [G7248](research/local-quotients-20270102/localunit108.md) 区分 $g_0$、$b_c$ 和 $g=g_0b_c$。[G7259](research/local-quotients-20270102/threedivision108.md)、[G7263](research/local-quotients-20270102/terminalfive108.md) 中的三、四单位排除有各自的前提，原短边四仍须查 [G257](research/rulings-20261219/four18.md)。从 [G7276](research/local-quotients-20270102/divisibilityexit108.md) 至 [G7285](research/local-quotients-20270102/highthree108.md) 审查逐底值严格不等式、两根时的插值和留数。
- 从 [G7294](research/local-quotients-20270102/sumdrops108.md) 的独立带符号求和对照 [G7240](research/balanced-disks-20270101/regional107.md)，再用 [G7297](research/local-quotients-20270102/descendingpath108.md) 和 [G7299](research/local-quotients-20270102/unramifiedchild108.md) 的等号条件。[G7303](research/local-quotients-20270102/modulusthree108.md) 的模数三参数族依赖取等。[G7314](research/local-quotients-20270102/highratio108.md) 的四个短边还要求无低重根且全部高重根同类。
- 接续 [G7327](research/local-quotients-20270102/momentchecks108.md)。复核正中心宽度和原线提升，检查同一横坐标作用对两种固定目标的影响。保持中文 ctexbook、九份记录和原始日志。区分手写几何推导、局部 Lean 定理、精确矩阵证书和有限抽样。猜想未解决。

## 第一百零七卷后的核查顺序

只在本项目 G 盘 `work/checkout` 及 `research/20261229-contracted-lines` 继续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。先核对本地与远端提交、[下一轮起点](research/NEXT_TASK.md) 和未提交内容。保留原有 `research/contracted-lines-20261229/PAUSE.md`，不合并、不重置、不清理、不改动其他项目或旧盘。

- 从 [G7168](research/balanced-disks-20270101/allzero107.md) 读取新盘和 $g_0$ 的归一方式。[G7172](research/balanced-disks-20270101/normalizeddefect107.md)、[G7174](research/balanced-disks-20270101/parityend107.md)、[G7217](research/balanced-disks-20270101/graphformula107.md) 分别用格、符号与树核对 $\delta=\Delta/g_0$。[G7183](research/balanced-disks-20270101/firstlevel107.md) 只对新盘有界代数给出第一层判据。原盘上满纵次元素需要另查 [G7191](research/balanced-disks-20270101/cokernel107.md)、[G7201](research/balanced-disks-20270101/genusone107.md)。
- 审查 [G7194](research/balanced-disks-20270101/formalpower107.md) 的完整余式、[G7196](research/balanced-disks-20270101/splitnew107.md) 的共轭分拆、[G7211](research/balanced-disks-20270101/verticaldegree107.md) 的竖直交数、[G7238](research/balanced-disks-20270101/localcanonical107.md) 的横截面吹起和 [G7240](research/balanced-disks-20270101/regional107.md) 的逐方向等式。[G7237](research/balanced-disks-20270101/smalllast107.md) 仅排除三个质量单位且分歧差至多一的情形。所有方向上的约去因子不能任意合并。
- 以 [G7247](research/balanced-disks-20270101/lastchecks107.md) 的四单位局部问题和 [G7246](research/balanced-disks-20270101/gluingclass107.md) 的粘合类为下一步。继续中文 ctexbook、九份索引、计算源码和原始日志。有限模型、Lean 局部定理与手写几何证明分别列明，未完整复核前不得宣布解决。

## 第一百零六卷后的核查顺序

只在 G 盘本项目 `work/checkout` 的 `research/20261229-contracted-lines` 继续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，先核对本地与远端头、[下一轮起点](research/NEXT_TASK.md) 以及已有未提交内容。保留原有 `research/contracted-lines-20261229/PAUSE.md` 和全部历史。不要合并、清理、重置、移动、接触旧盘或其他项目。

- [G7136](research/graded-sections-20270101/zerodifference106.md) 在 $z_O=g_0,\ D>0$ 的情形用辅助平面比较水平直线。[G7148](research/graded-sections-20270101/straightweights106.md) 起去掉这两个条件，仍需 [G7061](research/paired-branches-20270101/indexdefects105.md) 的 $\Delta=0$。[G7151](research/graded-sections-20270101/universalpencil106.md) 只对消去低项后得到的特选元素证明一般纤维有理。
- 独立检查 [G7149](research/graded-sections-20270101/straightlift106.md) 的降序、[G7150](research/graded-sections-20270101/shrunken106.md) 的 $f=\gcd(N,Z)$、[G7157](research/graded-sections-20270101/uniquehorizontal106.md) 的赋值唯一性、[G7159](research/graded-sections-20270101/thirdpath106.md) 的共轭距离和 [G7164](research/graded-sections-20270101/everyroot106.md) 的原线交数。曲面分解和几何整性继续按手证记录。
- 新一轮应把 [G7167](research/graded-sections-20270101/nextdivisor106.md) 的缩小圆盘用于不取等的分歧差。更新中文 ctexbook、九份索引、精确计算和 Lean 公理记录。有限样本和局部形式化均不能代替完整证明。

## 第一百零五卷后的研究约定

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支继续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。先核对远端头与本地、[下一轮起点](research/NEXT_TASK.md)、原有改动及未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。保持历史，勿清理、重置、合并、移动或访问旧盘与其他项目。重放按实际完成的区间记录。

- [G7031](research/paired-branches-20270101/thirdconclusion105.md) 的 $B\ge2e+5$ 要求一般直线确有指定仿射对称。[G7032](research/paired-branches-20270101/diskspace105.md) 以后回到普通矩形，允许任意多个正极组与零组。
- 分开复核 [G7043](research/paired-branches-20270101/globallattice105.md) 的局部格指标、[G7053](research/paired-branches-20270101/extension105.md) 的几何一般纤维延拓、[G7061](research/paired-branches-20270101/indexdefects105.md) 的三个维数差。注意各处 $s$ 的分母和短轨道点。严格选根有 [G7048](research/paired-branches-20270101/strictselection105.md)、[G7069](research/paired-branches-20270101/exchangeequality105.md) 两条路径，另有 [G7072](research/paired-branches-20270101/localquantitative105.md) 的权重证明。
- [G7086](research/paired-branches-20270101/rationalpencil105.md) 的有理一般纤维结论使用分歧取等和逐轨参数条件。不要把辅助元素当成源坐标，或把局部最优根表当成全局反例。持续维护中文论文、精确脚本、Lean 公理审计和失败记录。

## 第一百零四卷后的研究约定

继续在 G 盘本项目 `work/checkout` 的 `research/20261229-contracted-lines` 分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，先核本地与远端提交、保留的未跟踪 `research/contracted-lines-20261229/PAUSE.md` 和 [下一轮起点](research/NEXT_TASK.md)。保留全部历史和原改动，不要清理、重置、合并、移动或操作旧盘和其他项目。分段日志按实际完成的区间登记，完整递归必须另有成功退出与真实输出。

- 复核 [G6943](research/conjugate-differences-20270101/finitecriterion104.md) 时分清右因子存在、次数整除和次数相等。外部表示定理的依赖见 [G6931](research/conjugate-differences-20270101/periodicspace104.md)。
- [G6979](research/conjugate-differences-20270101/triplerange104.md) 约束普通矩形的亏格，尚不能在相同范围直接界定每根的极阶。[G6994](research/conjugate-differences-20270101/rotationplusfour104.md) 的短边结论须先核对一般直线上的仿射对称。
- [G7006](research/conjugate-differences-20270101/largefour104.md) 的三次换底和 [G7007](research/conjugate-differences-20270101/splitfour104.md) 的二次换底须按实际体积宽度、根组半径与特征分别计算。在 $e=3$ 时重查高重根。保持中文 ctexbook、精确脚本、Lean 公理审计及失败记录。

## 第一百零三卷后的研究约定

在本项目 G 盘的 `work/checkout` 和 `research/20261229-contracted-lines` 分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，先核对远端头、本地工作树与 [下一步](research/NEXT_TASK.md)。保留 `research/contracted-lines-20261229/PAUSE.md` 的未跟踪状态、已有改动和全部历史。禁止清理、重置、合并、变动旧盘与其他项目。历史递归重放须先核对已有进程，实际日志不能由期望文本代替。

- 将 [G6906](research/simple-directions-20270101/firstgone103.md) 的旋转下界与 [G6910](research/simple-directions-20270101/leadingtrace103.md) 的相对迹引理分别审查。后者无需旋转，仍用到整个平面上无临界点及有理函数域的多项式生成元。
- 保留 [G6872](research/simple-directions-20270101/noninteger103.md) 的修正及 [G6889](research/simple-directions-20270101/tiedremainder103.md) 的独立并列处理。每个严格不等号都须另查等号，取根相位与全局自同构分开记录。
- 继续用中文 ctexbook、独立精确脚本、Lean 定理和公理输出、实际重放与九个入口交付。几何论证与有限测试分列，不能用证明占位或引入未经证明的公理。

## 第一百零二卷后的续研约定

仅用本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留已有工作、Git 历史和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不清理、不重置、不合并、不触碰旧盘和归档、不改变其他项目。先核对本地和远端最新头，核实已有历史验证进程后再决定是否运行。

先检查 [G6833](research/rotating-centers-20270101/negativewidth102.md) 至 [G6837](research/rotating-centers-20270101/twobound102.md) 的有符号微分方程、末组整除与清分母。再按 [G6847](research/rotating-centers-20270101/nextrotation102.md) 分开 [G6842](research/rotating-centers-20270101/nextfamilies102.md) 四种首面。目标坐标只有在一般直线上存在有限仿射对称时才可使用本卷的旋转下界。给每个辅助判据写明严格不等式、失败样本和全局适用前提。继续保存中文 ctexbook、数学推导、可复算源码和日志，区分手证、局部形式化和待复核结论。

## 第一百零一卷后的续研约定

沿本项目 G 盘 `work/checkout` 与 `research/20261229-contracted-lines` 分支继续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留现有改动、全部历史及未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不合并、不清理、不触碰旧盘和归档，不动其他项目。若头已更新，先核对两端较新成果。

按 [G6691](research/quadratic-bases-20261231/bracketorder101.md) 统一用 $df\wedge dz=\delta_z f\,\omega$，在 $\omega=dv\wedge dz$ 下才有 $\delta_z=\partial_v$。先核对 [G6743](research/quadratic-bases-20261231/coefficientroute101.md) 至 [G6745](research/quadratic-bases-20261231/integralshortcut101.md) 的直接证明，再按 [G6767](research/quadratic-bases-20261231/nextcritical101.md) 区分特殊旋转、两个不同临界点和一般情形。只在原底验证过的群上界才能用于原扩张。继续维护中文 ctexbook、推导、精确复算与形式化范围。已有历史递归进程时不重复启动。

## 第一百卷后的续研约定

只在 G 盘本项目 `work/checkout` 和 `research/20261229-contracted-lines` 分支继续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 和其他改动。禁止重置、清理、触碰旧盘或其他项目，不合并。先核对远端最新头和研究入口，若发现更新，保留各方成果。

从 [G6686](research/vertical-centers-20261231/intrinsicproblem100.md) 进入二次底函数问题。区分非平面无分歧开集、其中的一张平面图以及整个有限正规化。每次使用短边下界都写出中间域存在性。先独立回查 [G6663](research/vertical-centers-20261231/etaleopen100.md) 至 [G6667](research/vertical-centers-20261231/gapbetween100.md)。继续中文 ctexbook、逐步推导、复算和局部形式化，保存失败记录。历史递归按实际退出码登记，已有活动进程时不要重复启动。

## 第九十九卷后的续研约定

在本项目 G 盘 `work/checkout`、`research/20261229-contracted-lines` 分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。不合并，不重置或清理，不动未跟踪的 `research/contracted-lines-20261229/PAUSE.md`、旧盘、归档或其他项目。若工作头已更新，保留并核实较新成果。

1. 核对本地与远端头、[进度](research/PROGRESS.md)、[验证](research/VERIFICATION.md)与[下一步](research/NEXT_TASK.md)，第九十九卷至 [G6607](research/double-origin-20261231/checkblocks99.md)。从 G6608 或更新断点继续。
2. 在仓库根执行 `python -B research/double-origin-20261231/replay99.py`。区分本卷重放、分段核验、带 `--previous` 的原递归。先查既有第 10 至 98 卷进程及退出状态，避免重复启动。不得用期望记录代替实跑。
3. 独立复核 [G6531](research/double-origin-20261231/poletransport99.md)、[G6546](research/double-origin-20261231/conicsecond99.md)、[G6567](research/double-origin-20261231/poleequiv99.md)、[G6578](research/double-origin-20261231/constant99.md)、[G6597](research/double-origin-20261231/evenonly99.md)、[G6606](research/double-origin-20261231/blocklattice99.md)。保留无分歧补轴、多分量及全分歧一般路线。逐轮保存数学推导、精确源码和日志、中文 ctexbook 及九份入口。分开标明手证、局部形式化、有限核验和未决命题，禁止证明占位与未证公理。

## 第九十八卷后的续研约定

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支上继续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。不合并，不重置或清理，不覆盖他人改动。不动未跟踪的 `research/contracted-lines-20261229/PAUSE.md`、旧盘、只读归档和其他项目。

1. 核实本地与远端最新提交、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)和[下一步](research/NEXT_TASK.md)。当前卷至 [G6527](research/conjugate-intersections-20261231/openend98.md)。从 G6528 或更新已复核处继续。
2. 在仓库根运行 `python -B research/conjugate-intersections-20261231/replay98.py`。已有第 10 至 94 卷整链成功日志，以及 `python -B research/conjugate-intersections-20261231/segments98.py` 对第 95 至 97 卷的分段验证。第 10 至 97 卷重新递归时中断，不能记作整链成功。检查实际运行状态后再决定是否追加 `--previous`。
3. 复核 [G6454](research/conjugate-intersections-20261231/centers98.md)、[G6462](research/conjugate-intersections-20261231/fourfields98.md)、[G6472](research/conjugate-intersections-20261231/cyclic98.md)、[G6486](research/conjugate-intersections-20261231/finiteiff98.md)、[G6504](research/conjugate-intersections-20261231/wholeplane98.md) 和 [G6518](research/conjugate-intersections-20261231/ringcondition98.md)。保留共轭与多伴随分量、无分歧补轴、全部补轴真分歧三种讨论。每轮保存数学推导、中文 ctexbook、精确源码、日志和九份入口。严格区分局部形式化、有限计算、手证及未证猜想，禁止证明占位与未经证明的公理。

## 第九十七卷后的续研约定

在本项目 G 盘 `work/checkout` 和 `research/20261229-contracted-lines` 分支继续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 和用户改动。不重置、不清理、不合并，不操作旧盘、只读归档和其他项目。

1. 先核对分支头、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)及[下一步](research/NEXT_TASK.md)。本卷至 [G6447](research/companion-contacts-20261231/limits97.md)，从 G6448 或更新已核实处接续。
2. 在仓库根用 `python -B research/companion-contacts-20261231/replay97.py` 复算本卷。附加 `--previous` 另行递归。第 10 至 91 卷已完成。第 10 至 94 卷于 2026 年 12 月 31 日 UTC 18 时 19 分启动，检查状态后再运行，避免重复。
3. 审查 [G6379](research/companion-contacts-20261231/varyinglift97.md)、[G6385](research/companion-contacts-20261231/verticalhyperplane97.md)、[G6400](research/companion-contacts-20261231/localdegree97.md)、[G6410](research/companion-contacts-20261231/degreeinequality97.md)、[G6426](research/companion-contacts-20261231/strictminimal97.md)、[G6439](research/companion-contacts-20261231/cuspweight97.md)。同时处理伴随分量及一般共轭，不依赖真中间域的存在。保存数学过程、中文 ctexbook、精确源码和日志、失败与后续任务。严格区分手证、有限核验、形式化和待证命题，不使用证明占位和未证公理。

## 第九十六卷后的续研约定

在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支继续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 和用户改动。不重置、不清理、不合并，不操作旧盘、只读归档或其他项目。

1. 对照分支头、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)、[下一步](research/NEXT_TASK.md)。本卷至 [G6367](research/conjugate-traces-20261231/differentialmodel96.md)，从 G6368 或更新已复核处接续。
2. 在仓库根执行 `python -B research/conjugate-traces-20261231/replay96.py` 重放本卷。`--previous` 另行递归。第 10 至 91 卷已通过。第 10 至 94 卷在 2026 年 12 月 31 日 UTC 18 时 19 分启动，先核对状态，避免重复运行。
3. 重查 [G6302](research/conjugate-traces-20261231/residuefactor96.md)、[G6330](research/conjugate-traces-20261231/ordinaryend96.md)、[G6338](research/conjugate-traces-20261231/noverticalline96.md)、[G6353](research/conjugate-traces-20261231/actualzeros96.md)、[G6364](research/conjugate-traces-20261231/highcharge96.md)，同时研究多条匹配分量和不依赖中间域存在的一般理论。维护中文 ctexbook、全部推导、计算源码和日志、失败记录与待查问题。有限检验和局部形式化按实际范围记载，禁止以证明占位、未证公理代替证明。

## 第九十五卷后的续研约定

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留原有未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 和用户改动。不重置、不清理、不合并，不接触旧盘、只读归档和其他项目。

1. 对照分支头、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)、[下一步](research/NEXT_TASK.md)。本卷至 [G6287](research/omitted-exponents-20261231/entrynext95.md)，从 G6288 或以后新核实处续做。
2. 在仓库根用 `python -B research/omitted-exponents-20261231/replay95.py` 验当卷。加 `--previous` 的递归链另行登记。第 10 至 91 卷已通过，第 10 至 94 卷于 2026 年 12 月 31 日 UTC 18 时 19 分启动，先查现状，避免重复运行。
3. 独立复核 [G6227](research/omitted-exponents-20261231/cutformula95.md)、[G6257](research/omitted-exponents-20261231/markedimage95.md)、[G6272](research/omitted-exponents-20261231/projectedlength95.md)、[G6282](research/omitted-exponents-20261231/polynomialfield95.md)，继续研究多条真像、分母增长和一般共轭。维护推导、中文 ctexbook、精确源码、重放日志、错误和待查问题。不得以局部形式化或有限枚举代替完整证明，不用占位、未证公理。

## 第九十四卷后的续研约定

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保护原有未跟踪 `research/contracted-lines-20261229/PAUSE.md` 及用户改动，不重置、清理、合并，不操作旧盘、归档和其他项目。

1. 先核对本地与分支头、[状态](research/STATUS.md)、[下一步](research/NEXT_TASK.md)、[验证](research/VERIFICATION.md)。本卷至 [G6207](research/residual-sheets-20261231/endpoints94.md)，从 G6208 或更新已核实处继续。
2. 根目录执行 `python -B research/residual-sheets-20261231/replay94.py` 可复核当卷输出。`--previous` 另含历史递归重放。第 10 至 91 卷已通过，第 10 至 94 卷于 2026 年 12 月 31 日 UTC 18 时 19 分启动，先查结果及是否仍在运行，避免重复启动。
3. 独立核实 [G6174](research/residual-sheets-20261231/selectedgroups94.md)、[G6179](research/residual-sheets-20261231/squaregroup94.md)、[G6182](research/residual-sheets-20261231/removeaffine94.md)、[G6199](research/residual-sheets-20261231/periodtypes94.md)。研究下层舍去原层末真像时的上方分裂，并保留末真像仍在的情形。维护手证依赖、中文 ctexbook 源码、可复算程序、日志和失败记录。严格区分必要条件、有限检验、局部形式化与一般结论。禁止用占位或未证公理充当证明。

## 第九十三卷后的续研约定

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。原有未跟踪 `research/contracted-lines-20261229/PAUSE.md` 和其他改动均保留。不得重置、清理、合并或操作旧盘、只读档案及其他项目。

1. 核对分支头、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)与[下一步](research/NEXT_TASK.md)。本卷至 [G6127](research/corner-valuations-20261231/twosigns93.md)，从 G6128 或更新的已核实位置继续。
2. 从根目录运行 `python -B research/corner-valuations-20261231/replay93.py`。加 `--previous` 会递归重跑。先检查第 10 至 91 卷的在途进程或退出记录，避免启动重复任务。
3. 独立查验 [G6094](research/corner-valuations-20261231/noright93.md) 的非实道路、[G6108](research/corner-valuations-20261231/positiveproof93.md) 的符号及 [G6124](research/corner-valuations-20261231/vertexproof93.md) 的逐段交数。继续追踪 [G6126](research/corner-valuations-20261231/cubictail93.md) 的高次伴随分量，并从 [G6060](research/corner-valuations-20261231/cornerbasis93.md) 的全体目标多项式研究一般限制。同步中文 ctexbook、证明依赖、可复算代码和失败记录。区分手证、局部形式核验与猜想，禁止占位证明和未经证明的公理。

## 第九十二卷后的续研约定

仅在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 及用户改动，全程不重置、不清理、不合并，不碰旧盘、归档或其他项目。

1. 核对分支头、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)及[下一步](research/NEXT_TASK.md)。本卷至 [G6047](research/critical-products-20261231/scope92.md)。从 G6048 或更新的已核实位置开始。
2. 本卷从根目录重放 `python -B research/critical-products-20261231/replay92.py`。只有加 `--previous` 才启动历史递归。先检查第 10 至 91 卷的在途运行、退出码或新存档，勿重复启动。
3. 复核 [G6006](research/critical-products-20261231/quadraticresult92.md) 的近似根输入及临界理想、[G6025](research/critical-products-20261231/noformalpoly92.md) 的次数门槛与 [G6043](research/critical-products-20261231/cosetbalance92.md) 的陪集计数。继续研究 [G6046](research/critical-products-20261231/allfirstnegative92.md) 的负次系数和多轴组，探究不取等时的一般限制。保存 ctexbook、精确源码、验证与失败记录，区分手证、局部形式核验和开放问题。不得以占位或未经证明的公理代替证明。

## 第九十一卷后的续研约定

仅在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 和所有已有改动。禁止重置、清理、合并或访问旧盘、迁移档案及其他项目。

1. 先核对分支头、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)和[下一步](research/NEXT_TASK.md)。本卷至 [G5967](research/triangle-families-20261231/scope91.md)。第九十二卷从 G5968 起，若有更新则以最新可复核成果为准。
2. 根目录运行 `python -B research/triangle-families-20261231/replay91.py`。需要 Python、SymPy、python-flint、Lean 和 Mathlib。加 `--previous` 才递归运行从前的卷。第 10 至 88 卷历史递归已有实跑记录。先核对已有进程和退出码，避免重复。
3. 复核 [G5944](research/triangle-families-20261231/windcorrection91.md) 的共轭运输、[G5951](research/triangle-families-20261231/mixedself91.md) 的标记交数及 [G5954](research/triangle-families-20261231/liftneighbors91.md) 的片投影。按 [G5964](research/triangle-families-20261231/tiltweight91.md) 的两个首项，从商环本身研究非常系数及退化情形。保存 ctexbook、推导、源码、验证输出和失败记录，逐项标清手证与形式验证边界。禁止占位、未证公理和无条件宣称获证。

## 第九十卷后的续研约定

仅在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 及用户全部改动。不重置、不清理、不合并，不操作旧盘、迁移档案或其他项目。

1. 先核对 HEAD、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)、[下一步](research/NEXT_TASK.md)。已至 [G5887](research/cubic-minors-20261231/scope90.md)。第九十一卷起号 G5888，若已有更新则从较新可复核提交继续。
2. 根目录运行 `python -B research/cubic-minors-20261231/replay90.py`，加 `--previous` 才运行之前的递归链。先查历史任务的退出码、进程和日志，避免重复启动。第八十九卷及含它的递归需要 python-flint。
3. 回到 [G5843](research/cubic-minors-20261231/embeddedbase90.md) 的非线性底参数，独立检查 [G5852](research/cubic-minors-20261231/fivevectors90.md) 至 [G5859](research/cubic-minors-20261231/sixindependent90.md) 的同一五列空间及两次变化。复算 [G5884](research/cubic-minors-20261231/smallcliques90.md) 的三角形，研究多分量的拓扑限制和更高约简次数。保存中文 ctexbook、源文件、核验输出、失败路线和后续断点。区别手证、精确计算和 Lean 的覆盖面。严禁占位、未证公理或以局部结论代替一般证明。

## 第八十九卷后的续研约定

仅在本项目 G 盘 `work/checkout`、`research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留用户未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 和全部已有改动。不清理、不重置、不合并，不操作旧盘或其他项目。

1. 从 [状态](research/STATUS.md)、[验证](research/VERIFICATION.md) 和 [下一步](research/NEXT_TASK.md) 核对本地 HEAD 与远端。已写至 [G5807](research/trace-interpolation-20261231/scope89.md)，下一编号 G5808。若已有更新，在最新可验证处继续。
2. 根目录执行 `python -B research/trace-interpolation-20261231/replay89.py`。本卷显式使用 python-flint。加 `--previous` 才递归重放第 10 至 88 卷。先查历史链进程、退出码和日志，避免重复启动。单独保留预期摘要与实跑输出。
3. 独立复核 [G5758](research/trace-interpolation-20261231/polarlagrange89.md) 的共轭插值、[G5787](research/trace-interpolation-20261231/universalpull89.md) 的投影、[G5796](research/trace-interpolation-20261231/fixedsections89.md) 的整条截面。一般路线从 [G5726](research/outer-parity-20261231/generaltrace88.md) 的奇偶次数推广和 [G5806](research/trace-interpolation-20261231/mixedgap89.md) 的小交数限制接续。保留全部推导、源码、验证输出与失败记录，更新中文 ctexbook 论文。已证局部结论、计算检验、待复核手证和一般猜想必须分开。

## 第八十八卷后的续研约定

只在本项目 G 盘的 `work/checkout`、`research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留历史、用户未提交改动及未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不重置、不清理、不合并，不操作旧盘、迁移档案或其他项目。

1. 接续前核对本地与远端、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)、[下一步](research/NEXT_TASK.md)。本卷止于 [G5727](research/outer-parity-20261231/scope88.md)，下一编号 G5728。若已有后续成果，从更新且可核实的断点继续。
2. 在仓库根运行 `python -B research/outer-parity-20261231/replay88.py`。加 `--previous` 先重放第 10 至 87 卷。先查历史任务的进程、退出码和逐项比对，不重复启动。预期摘要与实跑日志分列。
3. 独立重建 [G5652](research/outer-parity-20261231/newcoordinates88.md) 至 [G5680](research/outer-parity-20261231/evenresult88.md) 的误差界。三次投影审查 [G5696](research/outer-parity-20261231/branchlength88.md) 的局部长度与 [G5705](research/outer-parity-20261231/squareloss88.md) 的迹余项，沿 [G5717](research/outer-parity-20261231/highercompanion88.md) 研究高倍数取等，按 [G5725](research/outer-parity-20261231/layercost88.md) 保留其他穿孔，并测试 [G5726](research/outer-parity-20261231/generaltrace88.md) 的一般判据。保存全部推导、失败记录、ctexbook、复算源码和输出。不得以模型内手证、有限检验或局部 Lean 定理代替猜想的完整证明。

## 第八十七卷后的续研约定

仅在本项目 G 盘已核验的 `work/checkout`、`research/20261229-contracted-lines` 和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 接续。保留原有本地历史、未提交内容和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不重置、不清理、不合并，不操作旧盘、迁移档案或其他项目。

1. 先核对分支头、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)和[下一步](research/NEXT_TASK.md)。本卷至 G5647，下一编号 G5648。若已有更新，先核实实际断点。
2. 在仓库根运行 `python -B research/split-centers-20261231/replay87.py`。加 `--previous` 会运行第 10 至 86 卷的历史链。先查已有进程与输出，核实退出码及逐项比对，不把预期文件计作实跑。
3. 独立核验 [G5575](research/split-centers-20261231/wildlabel87.md)、[G5637](research/split-centers-20261231/rotinterpolation87.md)、[G5644](research/split-centers-20261231/determinant87.md) 的单位、插值及反解。沿 [G5647](research/split-centers-20261231/endquarter87.md) 保留 $a=1$ 和 $K=0$ 的例外。继续 [G5525](research/separated-heights-20261231/equalitybound86.md)、[G5546](research/separated-heights-20261231/allquadratics86.md) 的审查及三次投影、多个分歧值和高次普通分量的一般路线。逐轮保存中文论文、源码、日志和失败记录。不得把局部形式化、有限筛选或特定模型的手证当成猜想获证。

## 第八十六卷后的续研约定

项目只在 G 盘当前 `work/checkout`、分支 `research/20261229-contracted-lines` 和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 续研。不要重置、清理或合并。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 和全部历史。勿操作迁移参照、旧盘或其他项目。

1. 先读[状态](research/STATUS.md)、[任务](research/NEXT_TASK.md)、[验证](research/VERIFICATION.md)，核对本地提交、远端分支及未提交内容。第八十六卷至 G5567。下一编号 G5568，若有后续工作先核实再接续。
2. 本卷根目录命令为 `python -B research/separated-heights-20261231/replay86.py`。`--previous` 会串行执行第 10 至 85 卷默认链，先查有无运行中的实例。核实真实退出码与输出再记进度。
3. 并行保持独立复核、特殊模型和一般证明。回查 [G5546](research/separated-heights-20261231/allquadratics86.md) 的反向复合与参数本原性，沿 [G5567](research/separated-heights-20261231/opensplit86.md) 分开第一类和第二类中心，尝试三次投影下推。保留 LaTeX 中文论文、精确源码、依赖与失败记录。严禁由有限算例、局部形式化或未经独立复核的手证宣布猜想获解。

## 第八十五卷后的续研约定

本项目只在 G 盘原工作区 `work/checkout`、分支 `research/20261229-contracted-lines` 和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 续研。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`、其余改动及全部历史。避免触碰旧盘、迁移归档和其他项目，不合并。

1. 核实当前提交和[验证记录](research/VERIFICATION.md)，再读[下一轮任务](research/NEXT_TASK.md)。从 G5488 或后续已核实位置接续。历史重放先核对进程、退出码、逐项输出和摘要，不能把预期记录当作实测。
2. 在仓库根运行 `python -B research/extra-meridians-20261231/replay85.py`。加 `--previous` 会先跑第 10 至 84 卷默认链。[G5422](research/extra-meridians-20261231/periodreview85.md)、[G5454](research/extra-meridians-20261231/heightreview85.md)、[G5464](research/extra-meridians-20261231/thirdreview85.md)、[G5486](research/extra-meridians-20261231/prefixreview85.md)列明局部验证范围。不得用证明占位、未证公理和有限算例冒充完整证明。
3. 独立审查[G5433](research/extra-meridians-20261231/classification85.md)时保留前卷对消失圈和无穷端的假设。[G5468](research/extra-meridians-20261231/lonelypair85.md)还用共同坐标、普通爆破和边界独立性。[G5478](research/extra-meridians-20261231/cutoff85.md)对高重根需核准[G5474](research/extra-meridians-20261231/forwardprefix85.md)的切口和全部相位。继续多分量、一般路线和第八十三卷多中心问题，保留失败记录、可复算源码及中文论文。

## 第八十四卷后的续研约定

仅在本项目 G 盘的 `work/checkout` 和 `research/20261229-contracted-lines` 分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留现有历史、未提交改动及未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不要重置、清理、合并、访问旧盘或动用其他项目及归档。

1. 先查提交头、[验证记录](research/VERIFICATION.md)和[下一轮任务](research/NEXT_TASK.md)。从 G5408 或更新的已核实位置开始。历史重放先核对运行进程、输出和 SHA-256，避免重复启动。预期文本只能证明预期，实跑要有退出码和逐项比对。
2. 在仓库根用 `python -B research/translated-contacts-20261231/replay84.py` 复算本卷。加 `--previous` 会先跑第 10 至 83 卷默认链。[G5387](research/translated-contacts-20261231/residualcheck84.md)、[G5402](research/translated-contacts-20261231/checkgrid84.md)及[G5403](research/translated-contacts-20261231/checkcubic84.md)区分 Lean 检验与几何手证，严禁把程序通过当作猜想获证。
3. 审查[G5391](research/translated-contacts-20261231/connectedbranch84.md)之前先核对[G5353](research/translated-contacts-20261231/targetend84.md)、[G5372](research/translated-contacts-20261231/covertrace84.md)、[G5379](research/translated-contacts-20261231/flatgrowth84.md)与[G5386](research/translated-contacts-20261231/globalset84.md)。[G5401](research/translated-contacts-20261231/equalthm84.md)还要求一般水平集上传递、每个结点两支移动支撑互不相交。额外真分歧分量会在水平集上造成穿孔。继续第八十三卷 [G5301](research/branch-moments-20261231/onecenter83.md) 的多中心与一般路线，保留失败记录和各结论的依赖。

## 第八十三卷后的续研约定

仅在本项目 G 盘的 `work/checkout` 和 `research/20261229-contracted-lines` 分支使用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不重置、清理、擅自合并或动用其他项目、旧盘与迁移档案。

1. 核对提交头、[验证记录](research/VERIFICATION.md)和[下一轮起点](research/NEXT_TASK.md)，从 G5328 或较新的已核实断点接续。先检查运行中的历史链与上轮日志。仅有摘要匹配时不得记为全链实测。
2. 在仓库根启用断言，以 `python -B research/branch-moments-20261231/replay83.py` 重放本卷。加 `--previous` 会先从第 10 卷开始。遇到需重算的大范围有限域证书，先核对素数、分母与专化后次数，再区分最后证明需要哪些算例。
3. [G5301](research/branch-moments-20261231/onecenter83.md)要求真实偶次模型及单中心条件。复核时先查[G5287](research/branch-moments-20261231/tail83.md)至[G5294](research/branch-moments-20261231/cardinal83.md)的截断和重数。[G5310](research/branch-moments-20261231/crossdisc83.md)与[G5323](research/branch-moments-20261231/orderedpairs83.md)的局部及全局证明另用有限曲面模型，[G5325](research/branch-moments-20261231/globaldegree83.md)还要求删轴后是开平面。保持三条路线并行，不从有限计算、模型中的不可约性或仿射满射推出猜想。

## 第八十二卷后的续研约定

在本项目 G 盘 `work/checkout` 内仅使用 `research/20261229-contracted-lines` 和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，保留全部既有成果，不重置、清理、擅自合并，不操作旧盘及其他项目。

1. 核对本地和远端的最新提交，读[下一轮起点](research/NEXT_TASK.md)、[验证记录](research/VERIFICATION.md)和[G5247](research/quartic-descent-20261231/resmoments82.md)。从 G5248 或更新的已核实断点接续。历史重放先查现有进程与日志，避免重复启动。
2. 在仓库根启用断言，运行 `python -B research/quartic-descent-20261231/replay82.py`。带 `--previous` 时会从第 10 卷开始重算默认链。有限域检查要核对约化同态、分母、主元、平方根的全部分支和非零子式。可选测试另记。
3. [G5205](research/quartic-descent-20261231/input82.md)只给出特殊模型内的等价参数及反例充分条件。[G5244](research/quartic-descent-20261231/sevenend82.md)仅在首系数次数为四、八时给出下界。继续审查各处的隐含假设，另行推进多个匹配分量及一般证明路线。判别分量时分开处理整簇、部分选择和外侧循环。
4. 每轮保存推导、源码、逐项日志、中文 ctexbook、九个研究入口、失败方案与接续点。任何有限检验、模型排除或局部形式化都不能替代整体证明或真实反例的独立复核。

## 第八十一卷后的续研约定

仅在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 和其他既有成果。不得重置、清理、擅自合并、触碰旧盘或操作其他项目。

1. 先核对本地、远端分支头与[验证记录](research/VERIFICATION.md)，读[G5167](research/outer-cycles-20261230/nextreview81.md)和[下一轮起点](research/NEXT_TASK.md)。从 G5168 或其后最新核实处接续。已运行的默认历史重放先查状态，避免重复启动。
2. 在仓库根以启用断言的 Python 执行 `python -B research/outer-cycles-20261230/replay81.py`。加 `--previous` 才会先重放第 10–80 卷默认链。检查源码、逐项输出、摘要和 Lean 依赖。可选穷举另列。
3. 局部换底先固定群作用、特征标与长度。分量问题先核对中心个数、五重簇是否完整及外侧根的选择。小次数消元须追踪缩放和每一次除法的非零前提。不要把代数样本当作实际坐标。
4. 持续并行审查、研究多条匹配分量并探索无模型限制的一般路线。每轮保留九个入口、中文 ctexbook、推导、代码、验证日志和失败记录。不得把条件结果、有限检验或局部形式化作为一般证明。

## 第八十卷后的工作约定

在 G 盘本项目 `work/checkout` 和 `research/20261229-contracted-lines` 分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 和全部既有成果。不得擅自合并、重置、清理，勿触碰旧盘、其他项目与迁移核验目录。

1. 比对本地提交、远端和历史重放，读[G5087](research/ramification-traces-20261230/auditnext80.md)、[G5070](research/ramification-traces-20261230/evencensus80.md)及[当前任务](research/NEXT_TASK.md)。从 G5088 或其后最新已核实断点继续。
2. 在仓库根以启用断言的 Python 运行 `python -B research/ramification-traces-20261230/replay80.py`。加 `--previous` 才先跑第 10–79 卷默认历史链。逐项核对 Lean 依赖、输出和摘要。可选穷举另记。
3. 复核[G5025](research/ramification-traces-20261230/localformula80.md)、[G5033](research/ramification-traces-20261230/selfsign80.md)和[G5040](research/ramification-traces-20261230/towerdisc80.md)时写明秩、局部商及参数次数。复核[G5058](research/ramification-traces-20261230/manycoincidences80.md)和[G5085](research/ramification-traces-20261230/outerforced80.md)时区分一次与偶次模型，特别注意有界底点、重中心、取迹前的整组性和乘积误差。
4. 每轮保留独立审查、多个匹配分量及一般路线，保存中文 ctexbook、九个入口、推导、代码、验证和失败记录。不得用条件式、有限样本或局部形式化宣称解决猜想。

## 第七十九卷后的续研约定

只在 G 盘本项目的 `work/checkout` 和 `research/20261229-contracted-lines` 上工作，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留 `research/contracted-lines-20261229/PAUSE.md` 未跟踪状态和全部既有成果。禁止擅自合并、重置、清理或使用旧盘、其他项目及迁移核验目录。

1. 先核对当前本地、远端及重放记录，读[G5007](research/shift-relations-20261230/overview79.md)、[G5006](research/shift-relations-20261230/auditpoints79.md)和[当前任务](research/NEXT_TASK.md)。从 G5008 或其后最新已核实断点继续。
2. 在仓库根执行 `python -B research/shift-relations-20261230/replay79.py`，启用断言，另加 `--previous` 才串联第 10–78 卷的默认验证。逐条检查 Lean 公理，区分单卷、完整默认链及可选穷举的记录。
3. 对[G4949](research/shift-relations-20261230/induction79.md)的混合系数界、[G4961](research/shift-relations-20261230/exactlength79.md)的有限长度、[G4994](research/shift-relations-20261230/fartraces79.md)至[G5002](research/shift-relations-20261230/onecomponent79.md)的迹与重数做独立检查。一次与偶次首系数的次数参数不同。区分平面单值群、伴随曲线是否不可约、其正规化覆盖的单值群。
4. 保持审查、多个匹配分量和一般理论并行。每轮在仓库中保留中文 ctexbook、九个入口、推导、代码、验证与失败记录。禁止以计算样本、待复核的引理或无实例的充分条件代替一般证明。

## 第七十八卷后的研究约定

本项目只用 G 盘的 `work/checkout`，分支为 `research/20261229-contracted-lines`，通过 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 持续交付。保留原有未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。禁止擅自合并、重置、清理或触及旧盘、其他项目和迁移核验目录。

1. 续研时核对分支头、远端与已运行的重放，读[G4927](research/sparse-root-scales-20261230/nextgroups78.md)、[G4925](research/sparse-root-scales-20261230/sixsparse78.md)和[当前任务](research/NEXT_TASK.md)，从 G4928 或更新的已复核断点开始。保留过去推导及失败记录。
2. 在仓库根执行 `python -B research/sparse-root-scales-20261230/replay78.py`。加 `--previous` 才重放第 10–77 卷默认链。保持断言启用，核对 Lean 每个定理的公理输出，分开记录单卷、历史链与可选计算。
3. [G4913](research/sparse-root-scales-20261230/five78.md)仅是含至多五个非零项的标量输入的非有效有限性论证，须独立复核解析细节。检查[G4854](research/sparse-root-scales-20261230/abstractlimit78.md)的测试函数量词、[G4889](research/sparse-root-scales-20261230/polynomialinverse78.md)的统一估计、[G4896](research/sparse-root-scales-20261230/delayedlaplace78.md)的有限段积分和[G4912](research/sparse-root-scales-20261230/anglecontradiction78.md)的相位比较。形式验证只覆盖指定环节。
4. 继续独立审查、多匹配分量及一般问题。研究特例时保留原假设。未证明的引理与有限检验均不能充当一般性结论。每轮更新中文 ctexbook、九个入口、计算源码与实测。

## 第七十七卷后的研究约定

只在 G 盘本项目 `work/checkout` 的 `research/20261229-contracted-lines` 上工作。以 GitHub 为唯一持久化研究区，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。不合并，不重置，不清理，不改动其他项目、旧盘及迁移核验目录，保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。

1. 开始前检查本地与远端、PR 状态、已启动的重放进程，读[G4846](research/adjacent-coefficients-20261230/jointstatement77.md)、[G4847](research/adjacent-coefficients-20261230/nextdouble77.md)和[下一轮任务](research/NEXT_TASK.md)。从 G4848 或更新的已核实记录接续。
2. 在仓库根用 `python -B research/adjacent-coefficients-20261230/replay77.py` 复算本卷。配备 SymPy、python-flint、Lean 及配套 Mathlib。加 `--previous` 才重放前面第 10–76 卷默认链。区分预期、单卷实测、历史链实测和可选测试，逐条检查定理名与公理输出。
3. [G4768](research/adjacent-coefficients-20261230/criterion77.md)的条件蕴含已由[PlaneCriterion.lean](research/adjacent-coefficients-20261230/PlaneCriterion.lean)核验。未找到输入。一元关系的无解不能直接推出一般猜想。[G4846](research/adjacent-coefficients-20261230/jointstatement77.md)对相邻三项的论证仍须独立复核，优先检查两次极限与复系数对数凸性。不得把非有效有限性写成全部排除。
4. 独立审查、多匹配分量和一般路线同时保留。每轮提交推导、精确程序、实测、失败记录及中文 ctexbook，维护九个研究入口。禁止用未证公理、证明占位或有限计算冒充一般证明。

## 第七十六卷后的研究约定

固定在 G 盘本项目 `work/checkout` 的 `research/20261229-contracted-lines` 继续。GitHub 是唯一持久化研究区。沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，保持开放，保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 及已有历史。不重置、不清理、不操作旧盘、其他项目与迁移核验目录。

1. 先核对本地和远端提交、PR 状态、已有重放进程和[验证记录](research/VERIFICATION.md)。读[G4763](research/odd-obstructions-20261230/supportresult76.md)至[G4767](research/odd-obstructions-20261230/nextadjacent76.md)和[下一轮任务](research/NEXT_TASK.md)，从 G4768 继续。
2. 仓库根执行 `python -B research/odd-obstructions-20261230/replay76.py` 复算本卷，需要 SymPy、python-flint、Lean 及配套 Mathlib。加 `--previous` 才先重放第 10–75 卷默认链。分开记录预期、单卷实测、历史实测和可选长测。检查打印的每个 Lean 定理全名与源码一一对应，勿遗漏带撇号的名字。
3. [G4763](research/odd-obstructions-20261230/supportresult76.md)只约束[G4688](research/odd-obstructions-20261230/odelift76.md)的一元必要方程。回到曲面时必须沿用[G4767](research/odd-obstructions-20261230/nextadjacent76.md)的前提。[G4748](research/odd-obstructions-20261230/intervalproof76.md)的区间包含、[G4753](research/odd-obstructions-20261230/twovars76.md)的有限域消去及上游几何推导均须独立复核。不能将相邻三项或更多项遗漏。
4. 保持独立审查、分量几何与一般路线并进。保存推导、精确程序、验证日志、更正、失败记录和中文 ctexbook 论文，更新九份研究入口。不得用证明占位、未证公理、有限检验或未经完整复核的推导宣布解决猜想。

## 第七十五卷后的研究约定

只在 G 盘本项目 `work/checkout` 的 `research/20261229-contracted-lines` 分支工作。GitHub 为唯一持久化研究区。沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并，不重置，保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不操作旧盘、迁移核验目录与其他项目。

1. 先核对本地提交、远端、PR、已有重放进程和[验证记录](research/VERIFICATION.md)。读[G4685](research/residual-poles-20261230/oddpart75.md)至[G4687](research/residual-poles-20261230/nextproblem75.md)及[下一轮任务](research/NEXT_TASK.md)，从 G4688 继续。保存历史检查点和未提交改动。
2. 根目录运行 `python -B research/residual-poles-20261230/replay75.py` 复算单卷，环境需 SymPy、python-flint、Lean 和配套 Mathlib。另加 `--previous` 会先重放第 10–74 卷默认链。区分可选长测、预期输出、单卷实测、历史实测。
3. [G4621](research/residual-poles-20261230/firstresult75.md)只处理同时例外中的第一族。[G4638](research/residual-poles-20261230/graphresult75.md)、[G4651](research/residual-poles-20261230/seventhbound75.md)、[G4687](research/residual-poles-20261230/nextproblem75.md)分别关乎两条支撑、单支撑次数和一个匹配根的必要方程，须保留[G4624](research/residual-poles-20261230/several75.md)和[G4641](research/residual-poles-20261230/onlystar75.md)的几何前提。[G4686](research/residual-poles-20261230/oddcheck75.md)的 Gröbner 基只覆盖所列次数。
4. 并行推进独立审查、分量几何与一般路线。保留推导、精确源码、实测日志、失败与更正、中文 ctexbook 论文并更新九份入口。禁止以证明占位、未证公理、有限检验或未经独立复核的推导宣布解决猜想。

## 第七十四卷后的研究约定

只在 G 盘本项目 `work/checkout` 的 `research/20261229-contracted-lines` 分支工作，以 GitHub 为唯一持久化研究区。沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并，不重置，不改动未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不操作旧盘、迁移核验目录与其他项目。

1. 核对 Git 分支、远端、PR、[实测记录](research/VERIFICATION.md)和已有重放进程，避免重启同一任务。读[G4606](research/punctured-graphs-20261230/crossreview74.md)、[G4607](research/punctured-graphs-20261230/return74.md)及[下一轮任务](research/NEXT_TASK.md)，从 G4608 接续。
2. 根目录运行 `python -B research/punctured-graphs-20261230/replay74.py` 可复算本卷。依赖 SymPy、python-flint、Lean 与配套 Mathlib。另加 `--previous` 会先运行第 10–73 卷默认链。区分单卷、完整默认链、可选长测和仅有预期文本四种情况。
3. 保留[G4528](research/punctured-graphs-20261230/startgraph74.md)和[G4582](research/punctured-graphs-20261230/graphcomplete74.md)的几何假设。[G4595](research/punctured-graphs-20261230/bound74.md)、[G4598](research/punctured-graphs-20261230/poleparity74.md)限制共同因子的下边。[G4603](research/punctured-graphs-20261230/bigclass74.md)只解决指定指数的两列分离。逐层替换与几何取阶都需要独立复核。
4. 并行推进独立审查、分量几何和一般路线。每轮保存完整推导、精确源码、实际日志、中文 ctexbook 续卷，更新九份入口。严格区分条件推导、形式化覆盖、有限验证、错误与未解问题。不得用证明占位或未证公理声称解决一般猜想。

## 第七十三卷后的接续指令

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支工作。GitHub 仓库为唯一持久研究区，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。保留历史和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不操作旧盘、迁移核验目录或其他项目。

1. 先核对远端分支、PR、工作区、[验证记录](research/VERIFICATION.md)及现有重放进程。读[G4527](research/digit-edges-20261230/hyperbolareview73.md)和[下一任务](research/NEXT_TASK.md)，接续 G4528。
2. 根目录运行 `python -B research/digit-edges-20261230/replay73.py`，依赖 SymPy、python-flint、Lean 和配套 Mathlib。另加 `--previous` 会先重放第 10–72 卷默认链。区别单卷实测、历史实测、预期摘要与可选长测，勿重复启动。
3. [G4475](research/digit-edges-20261230/allmultiples73.md)与[G4479](research/digit-edges-20261230/smallbound73.md)的分母及下标条件须和整数指数层分开。[G4502](research/digit-edges-20261230/result73.md)限定恰有三条支撑。[G4513](research/digit-edges-20261230/sevenpair73.md)和[G4526](research/digit-edges-20261230/hyperbolabound73.md)限定恰有两条支撑，保留中间层、短截面、一根且非一次等输入。它们均未给出一般解答。
4. 继续独立审查、分量几何与一般路线。每轮保存完整推导、可复算代码、实测、[中文论文](research/digit-edges-20261230/book.pdf)续卷及九份研究入口。记录失败与待证输入。禁止用占位证明、未证公理或有限实测冒充完整证明。

## 第七十二卷后的接续指令

本项目只在 G 盘既有 `work/checkout` 的 `research/20261229-contracted-lines` 分支工作。使用 GitHub 仓库作为唯一持久研究区，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。不访问旧盘、迁移存档或其他项目。保留历史、已有改动与未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。

1. 从[G4447](research/coordinate-support-20261230/handoff72.md)和[下一任务](research/NEXT_TASK.md)接续 G4448。先核对远端分支、PR、工作区和现有任务，避免重复启动。核验范围见[验证记录](research/VERIFICATION.md)。
2. 在根目录执行 `python -B research/coordinate-support-20261230/replay72.py`，需要 SymPy、python-flint、Lean 与配套 Mathlib。加 `--previous` 时额外重放第 10–71 卷默认链。[bezout72.py](research/coordinate-support-20261230/bezout72.py)的 `--full` 为独立长测。严格区分实测、预期与未执行。
3. [G4430](research/coordinate-support-20261230/seven72.md)的七次下界依赖[G4373](research/coordinate-support-20261230/open72.md)的全部输入。[G4445](research/coordinate-support-20261230/smallfactor72.md)是特定分母与下标条件下两参数无共同根的手写证明。它在一次判别式上的应用另需非整数指数。不得将任一项推成一般解答。
4. 并行保留独立审查、分量几何与一般路线。保存推导、复算源码、输出、[中文论文](research/coordinate-support-20261230/book.pdf)续卷和九份入口。标明引用、输入和失败记录。禁止以证明占位、未证公理或有限实验充当完整证明。

## 第七十一卷后的接续指令

只在本项目 G 盘 `work/checkout`、分支 `research/20261229-contracted-lines` 工作。GitHub 仓库为唯一持久化研究区，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。不访问旧盘或其他项目。保留所有历史、未提交改动及未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。

1. 核对分支、远端、PR 与活动进程，再查[核验记录](research/VERIFICATION.md)、[接续任务](research/NEXT_TASK.md)和[G4367](research/quartic-support-20261230/handoff71.md)。下一段从 G4368 开始。历史链按卷接续，不重复启动。
2. 在仓库根用 `python -B research/quartic-support-20261230/replay71.py` 核验本卷，需要 SymPy、python-flint、Lean 和配套 Mathlib。加 `--previous` 会先重放第 10–70 卷默认链。区分预期输出与实测。
3. [G4345](research/quartic-support-20261230/boundall71.md)的六次下界必须保留[G4288](research/quartic-support-20261230/scope71.md)的几何前提。[G4364](research/quartic-support-20261230/arithmeticfamily71.md)只涉及[G4351](research/quartic-support-20261230/shiftsetup71.md)的非整数层和指定素数幂。[G4358](research/quartic-support-20261230/realwarning71.md)的反例少了几何整数关系。独立复核前不得将手写候选提升为定论。
4. 持续推进证明审查、多分量几何与一般路线。保存失败尝试、推导、程序、核验输出与[中文论文](research/quartic-support-20261230/book.pdf)续卷，更新全部入口。不得用局部形式化或有限计算代替一般证明，禁止证明占位和未证公理。

## 第七十卷后的接续指令

固定使用本项目 G 盘 `work/checkout` 中的 `research/20261229-contracted-lines` 分支。GitHub 仓库为唯一持久化研究区，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。保留全部历史、未提交改动及未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不操作旧盘、其他项目或迁移参照。

1. 核对分支、远端、PR 和在运行的核验进程。阅读[验证记录](research/VERIFICATION.md)、[接续任务](research/NEXT_TASK.md)和[G4287](research/axis-contact-20261230/summary70.md)，从 G4288 开始。避免重复重放。
2. 在仓库根运行 `python -B research/axis-contact-20261230/replay70.py`。需要 python-flint 与 Lean 环境。加 `--previous` 先重放第 10–69 卷的默认链，区分预期文本、单卷实测与递归实测。
3. [G4247](research/axis-contact-20261230/table70.md)和[G4258](research/axis-contact-20261230/forksummary70.md)限于指定临界点和光滑真轴。[G4241](research/axis-contact-20261230/lift70.md)的延拓允许调整轴的高阶项。[G4272](research/axis-contact-20261230/support70.md)重新列出另一条路线的条件，[G4287](research/axis-contact-20261230/summary70.md)的五次下界需要多条支撑。严禁省略这些量词。
4. 同时推进独立复核、几何分量与一般理论。保留失败记录，更新[中文论文](research/axis-contact-20261230/book.pdf)的续卷、源码、实测和各研究入口。分开记录条件推导、有限检查、局部形式化和未证结论，不得使用证明占位或未证公理。

## 第六十九卷后的接续指令

仅使用本项目 G 盘的 `work/checkout` 和 `research/20261229-contracted-lines` 分支。以 GitHub 仓库为唯一持久化研究区，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。保留原始历史及未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不操作其他项目、旧盘或迁移参照。

1. 核对分支、远端、PR 和正在运行的进程，避免重复启动。读[核验记录](research/VERIFICATION.md)、[接续任务](research/NEXT_TASK.md)和[G4207](research/mixed-cubic-20261230/handoff69.md)，从 G4208 接续。
2. 在仓库根可运行 `python -B research/mixed-cubic-20261230/replay69.py`，本卷开始使用 `python-flint==0.9.0` 做精确整数运算。保留 Python 断言。加 `--previous` 先递归重放第 10–68 卷的默认链。预期输出和完成后保存的实际日志要分开记录。
3. [G4188](research/mixed-cubic-20261230/cubicclaim69.md)的三次排除只适用于本项目的一次判别式与指定反向模型。[G4201](research/mixed-cubic-20261230/globalpole69.md)的总界使用面上所有光滑临界点和奇点覆盖。[G4206](research/mixed-cubic-20261230/squaredroots69.md)只限于特定平移次数和根重数组合。区分条件证明、局部形式化、有限试验及未证输入。
4. 并行保留独立审查、多分量几何和一般性证明三条路线。每轮更新[论文](research/mixed-cubic-20261230/book.pdf)的续卷、研究记录、可复算程序和验证结果。不得用未证明的公理或证明占位冒充已验证结论。

## 第六十八卷后的接续指令

仅在本项目 G 盘的 `work/checkout` 使用 `research/20261229-contracted-lines`，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。只以本仓库作为持久研究工作区。保留历史和未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 原样，不操作旧盘、迁移资料或其他项目。

1. 核对分支头、远端、PR 和在途进程。先读[验证记录](research/VERIFICATION.md)、[下一步](research/NEXT_TASK.md)、[G4127](research/punctured-chart-20261230/exit68.md)，避免重复启动递归重放。从 G4128 继续。
2. [中文论文](research/punctured-chart-20261230/book.pdf)、[排版源](research/punctured-chart-20261230/book.tex)与本卷复算代码同目录。在仓库根运行 `python -B research/punctured-chart-20261230/replay68.py`。另加 `--previous` 将先重放第 10–67 卷默认链，预期摘要和实测日志分列。
3. [G4096](research/punctured-chart-20261230/summary68.md)需要一根、非一次、单支撑与幂次方程。[G4116](research/punctured-chart-20261230/rank1768.md)至[G4125](research/punctured-chart-20261230/strictbound68.md)的三次结论需要判别式一次、反向归约和 $\beta=0$。[G4126](research/punctured-chart-20261230/allodd68.md)在更高奇数时额外要求同图加权齐次。混合型从[G4111](research/punctured-chart-20261230/gammaterm68.md)核对第二层，保留最高项和误差项。
4. 并行推进独立审查、一般多分量及其他普遍路线。保存所有推导、失败记录、精确程序和实测日志，更新中文论文、九份接续文件及同一 PR。严禁证明占位与未证公理。未经完整独立复核不宣称解决。

## 第六十七卷后的接续指令

仅在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 工作。沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。原成果、历史和未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 原样保留。不访问旧盘、迁移目录或其他项目。只以该仓库为持久化研究记录。

1. 核对分支头、远端和 PR，先查在途历史重放，避免重复。读[验证进度](research/VERIFICATION.md)、[下一步](research/NEXT_TASK.md)、[G4044](research/conjugate-axis-20261230/four67.md)至[G4047](research/conjugate-axis-20261230/exit67.md)，从 G4048 开始。
2. 本卷[论文](research/conjugate-axis-20261230/book.pdf)和[排版源](research/conjugate-axis-20261230/book.tex)与复算材料同目录。在仓库根运行 `python -B research/conjugate-axis-20261230/replay67.py`。另加 `--previous` 将重放第 10–66 卷默认链。预期摘要与实测分开记录。
3. [G3992](research/conjugate-axis-20261230/separation67.md)的首项常数允许两种首系数。引用[G4044](research/conjugate-axis-20261230/four67.md)前先核对[G3968](research/conjugate-axis-20261230/scope67.md)和[G4000](research/conjugate-axis-20261230/onepole67.md)的全部条件。[G4046](research/conjugate-axis-20261230/shortlist67.md)的四行筛选还用了单支撑、幂次模型和线性条件，禁止外推到任意四次以上曲线。
4. 同步进行证明审查、多分量与一般路线。每轮保存推导、失败记录、精确程序、形式化及实测输出，更新中文 ctexbook、九份接续记录和同一 PR。禁止证明占位或未证公理，未经完整独立复核不得宣称解决。

## 第六十六卷后的接续指令

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 上接续。保留 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 开放，不合并，保留所有新旧成果和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不访问旧盘、迁移目录或其他项目。只以本仓库作为长期研究记录。

1. 核对本地及远端分支、PR、在途进程、[验证记录](research/VERIFICATION.md)和[下一步](research/NEXT_TASK.md)。读[G3967](research/volume-form-20261230/exit66.md)，从 G3968 开始。避免重复启动历史重放。
2. 本卷[论文](research/volume-form-20261230/book.pdf)、[排版源](research/volume-form-20261230/book.tex)和复算源码同目录。仓库根执行 `python -B research/volume-form-20261230/replay66.py`。可选 `--previous` 先重放第 10–65 卷默认链。把预期摘要和 UTF-8、LF 实测分开。
3. 区分[G3927](research/volume-form-20261230/statement66.md)的判别式一次和[G3929](research/volume-form-20261230/ramified66.md)的分歧短截面。两者可以相交，互不蕴含。降次后 `V` 未必仍是低次目标。用[G3959](research/volume-form-20261230/conjugate66.md)起的导子论证时必须核对长边条件或另证底值有限。
4. 研究须独立审查、保存失败和反例、标注局部形式化边界。不得用占位或未证公理。每轮保存推导、可复算源码、实测记录、中文 ctexbook，更新九份接续记录及 PR。完整独立复核之前不得宣称解决。

## 第六十五卷后的接续指令

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支接续，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。保留历史、全部现有改动和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不使用旧盘、迁移目录或其他项目。研究成果只在本仓库持久化。

1. 先核对本地与远端分支头、在途进程、[验证记录](research/VERIFICATION.md)及[下一步](research/NEXT_TASK.md)。读[G3887](research/double-model-20261230/breakpoint65.md)，从 G3888 接续。不要重复启动递归重放。
2. 第 65 卷[论文](research/double-model-20261230/book.pdf)、[排版源](research/double-model-20261230/book.tex)、笔记和脚本同目录。仓库根运行 `python -B research/double-model-20261230/replay65.py`。`--previous` 还会先复算第 10–64 卷默认历史链。按 UTF-8 及 LF 核对实际输出，预期摘要另列。
3. 区分一般中间层、判别式关于 $V$ 一次和反向行列式解三个层次。旧反向方程记低次目标为 $U$，一般路线记作 $V$。引用时先转换记号，尤其不可从[G3883](research/double-model-20261230/snormal65.md)直接调用[G3872](research/double-model-20261230/fullgroup65.md)。
4. 检查每次推广的几何输入与独立复核状态，保留反例和失败记录。Lean 只报逐条检查的命题，禁用证明占位或未证公理。每轮更新中文 ctexbook、可复算代码、九份接续记录和 PR。未经完整独立验证，不得宣称解决猜想。

## 第六十四卷后的接续指令

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支继续，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。只用本仓库持久化。保留现有历史、全部改动和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不访问旧盘、归档或其他项目。

1. 先核对本地与远端分支头、历史和在途任务。读[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[下一步](research/NEXT_TASK.md)。从[G3807](research/split-scales-20261230/oneend64.md)后接续。
2. 第 64 卷的[中文论文](research/split-scales-20261230/book.pdf)与逐章稿同目录。仓库根运行 `python -B research/split-scales-20261230/replay64.py` 复算。本卷可选 `--previous` 会启动第 10–63 卷递归链，先排除重复运行。把预期摘要和实际运行记录分开。
3. 独立复核[G3790](research/split-scales-20261230/review64.md)列出的盘外轨道、稠密圆柱、首图计数、全方向覆盖、环带和 Cauchy 估计。检查[G3797](research/split-scales-20261230/finitearc64.md)对有界弧的要求，复算[G3799](research/split-scales-20261230/phasejoin64.md)的所有相位、[G3803](research/split-scales-20261230/monomial64.md)的短端参数。
4. 多分量路线保留任意底圈、横截指数和伴随次数。一般路线续查[G3806](research/split-scales-20261230/quadratic64.md)的二次正规化、竖直收缩和最高权。不要把有理函数域的次数二直接当成仿射有限二重映射。
5. 每轮保留失败路径，更新计算、记录、中文 ctexbook 和九份入口，分批追加到本分支。手证候选、外部定理、有限计算和局部形式验证分列。禁止使用占位证明或未证公理。二维雅可比猜想仍未解决。

## 第六十三卷后的接续指令

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支继续，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，未经明确指令不合并。本仓库是唯一持久化研究工作区。保留所有历史和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不要改动归档、旧盘和其他项目。续研以可核实提交为准。

1. 核对本地改动、最近提交、PR 头、各分支、标签、Releases 和同项目在途进程。先读[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)及[下一步](research/NEXT_TASK.md)。
2. 第 63 卷的[中文论文](research/intermediate-orbits-20261229/book.pdf)与逐章稿并存。仓库根执行 `python -B research/intermediate-orbits-20261229/replay63.py`。追加 `--previous` 会重跑第 10–62 卷默认链，启动前排除重复。已测记录与预期值分列。
3. 路线 A 独立检查[G3656](research/intermediate-orbits-20261229/summation63.md)、[G3664](research/intermediate-orbits-20261229/notwonow63.md)、[G3689](research/intermediate-orbits-20261229/fiveexcluded63.md)、[G3702](research/intermediate-orbits-20261229/notriples63.md)和[G3720](research/intermediate-orbits-20261229/justoneterminal63.md)，重点找出逆支标号的重复计数、非 Cartier 除子和二阶商点的错误。依赖旧卷的地方见[G3713](research/intermediate-orbits-20261229/affineruling63.md)。
4. 路线 B 从[G3727](research/intermediate-orbits-20261229/continued63.md)的分裂首面入手，保留不同真像、同像分量、不同底圈和任意高度。不得把三片总支撑等同于单条三轮换。不要把中间域次数同原次数的整数因子混淆。
5. 路线 C 继续一般中间域的次数、微分导子和交比域审查。设法去掉盘内支撑限制，检验是否真有强制低秩的来源。
6. 维护九份入口、中文 ctexbook、计算程序、实际记录和未解处。几何手证、局部形式验证、有限实验须分别标明范围。禁止占位证明和未证公理。二维雅可比猜想仍未解决。

## 第六十二卷后的接续指令

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 分支和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 继续，未经指令不合并。唯一持久化研究记录在本 GitHub 仓库。保留原有成果、全部历史和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不改动归档及其他项目。恢复只依赖仓库中的可核验断点。

1. 先核实工作树、分支、最近可复核提交、PR 头、远端分支、标签、Releases 和同项目在途进程。读[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证范围](research/VERIFICATION.md)、[下一步](research/NEXT_TASK.md)。区分早期未完成的历史记录与最新实际输出。
2. 第 62 卷主文见[中文论文](research/pencil-monodromy-20261229/book.pdf)。从仓库根执行 `python -B research/pencil-monodromy-20261229/replay62.py`。`--previous` 先调用第 61 卷递归链，确认未在执行同一任务后再用。
3. 路线 A 依[G3647](research/pencil-monodromy-20261229/limitations62.md)检查有限路径、底圈、局部补群、端图及有序根覆盖。[G3631](research/pencil-monodromy-20261229/rationaldescent62.md)尚待独立全文复核，引用它时标明依赖。
4. 路线 B 先把[G3588](research/pencil-monodromy-20261229/orbitshape62.md)改写到任意中间域的底圈轨道上，保留多分量、同像、不同开根和高次伴随。不得假定盘内经线保持该分组。
5. 路线 C 从[G3638](research/pencil-monodromy-20261229/tworatios62.md)至[G3646](research/pencil-monodromy-20261229/conjugatepairs62.md)研究交比域、任意目标导子与低秩坐标。没有证明非平凡扩张必会给低秩元素。
6. 保存每轮的新推导、失败方案、源码和实际输出。维护九份入口和中文 ctexbook。精确计算、局部形式验证、依赖外部定理的手证和完整证明必须分开。禁止证明占位或引入未证公理。二维雅可比猜想仍未解决。

## 第六十一卷后的接续指令

唯一持久化研究工作区为本 GitHub 仓库。依用户恢复口令只在 `work/checkout` 的 `research/20261229-contracted-lines` 分支及 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 接续，未经指令不合并。保留全部已有成果、提交与未跟踪的暂停记录，不重置、不清理、不覆盖用户改动。猜想未解决。

1. 先核对当前目录、工作树、最新可复核提交、PR 头、远端分支、标签、Releases 及同项目的现有进程。读 [研究状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md) 与[下一步](research/NEXT_TASK.md)。归档是只读断点，不能覆盖之后的新工作。
2. 在仓库根用 `python -B research/terminal-covers-20261229/replay61.py` 复算第 61 卷，另加 `--previous` 才从第 10 卷开始。确认同一历史任务没有运行后再发起，区分预期摘要、实际日志和中断记录。
3. 路线 A 复核 [G3480](research/terminal-covers-20261229/liftpaths61.md)、[G3481](research/terminal-covers-20261229/diskaction61.md)、[G3546](research/terminal-covers-20261229/integerzero61.md)、[G3559](research/terminal-covers-20261229/edgecombined61.md) 和 [G3564](research/terminal-covers-20261229/twospare61.md)。路线 B 从 [G3475](research/terminal-covers-20261229/primitive61.md)、[G3483](research/terminal-covers-20261229/packets61.md)、[G3497](research/terminal-covers-20261229/redundant61.md) 的全部终式图接续，保留少固定片、同像、非正规层和高次伴随。路线 C 研究一般中间域和有理铅笔，不能预设域外生成元服从特殊支撑。
4. 逐轮维护九份入口、中文 ctexbook、PDF、数学推导、源码、真实输出和失败记录。区分手写、已形式核对的局部命题、待复核与错误。禁用证明占位符和未证公理。仅在一般证明或实际反例经过严格独立复核后，才能宣布解决。

## 第六十卷后的接续指令

唯一持久化研究工作区为本 GitHub 仓库。本轮依用户要求沿 `research/20261229-contracted-lines`、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 继续，不擅自合并。保留已有提交、分支、研究成果和未提交的暂停文件。用户继续指定这个分支时沿用它，将来独立开轮时依用户要求用独立分支和 PR。猜想尚未解决。

1. 从实际工作树与最新可复核提交开始。核对 PR、分支与标签、Releases、已有进程和历史重放状态。区分归档时点与现有进展。先读 [下一步](research/NEXT_TASK.md)、[命题依赖](research/PROOF_DEPENDENCIES.md) 和[验证记录](research/VERIFICATION.md)。
2. 从仓库根执行 `python -B research/axis-20261229/replay60.py`，核对精确输出与 37 条局部 Lean 定理。用 `--previous` 时会再跑第 10–59 卷完整默认链。先确认同一任务未在运行。单列的可选大型实验不由该标志自动覆盖。
3. 路线 A 独立复核 [G3402](research/axis-20261229/twomarks60.md)、[G3420](research/axis-20261229/sections60.md)、[G3444](research/axis-20261229/largest60.md)、[G3452](research/axis-20261229/deckmarks60.md) 和 [G3467](research/axis-20261229/arbitraryedge60.md) 的几何与赋值前提。路线 B 保留同像、多个正方向、混合伴随和非正规层。路线 C 既研究 [G3464](research/axis-20261229/logarea60.md) 的外积，也寻找不依赖某一支撑的方案。不能假定任意域外元有这种关系。
4. 更新九份入口、中文 ctexbook、PDF、推导、源码、真实日志和失败情形。手写结果与形式化的部分分开标记。禁用占位证明和未经证明的公理。仅在一般证明或真实反例经过独立严格核验后才可宣布目标达成。

## 第五十九卷后的接续指令

唯一持久化工作区为本 GitHub 仓库。按本轮用户限定，在 `research/20261229-contracted-lines` 和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 继续。第五十九卷由第 58 卷检查点 `cc056e9` 接续。保留既有分支、提交、未提交的暂停文件和历史成果，不擅自合并。若以后另开独立研究轮，在不违反用户当前分支约束的前提下另建分支和 PR。

1. 先核对当前分支、提交树、工作区、远端 PR、其他分支、标签、Releases 和已有压缩包。再读 [下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[进度](research/PROGRESS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[未决问题](research/OPEN_PROBLEMS.md)、[核验](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。从最新可核验的 PR 提交继续。旧暂停文档只作历史参照。
2. 在仓库根运行 `python -B research/five-terms-20261229/replay59.py`。可用 `--previous` 追加重放第 10–58 卷默认递归链。区分历史摘要校验、分段重放、默认递归链和单独的大规模选项。先核实已有进程，避免重复启动。
3. 路线 A 从 [G3366](research/five-terms-20261229/fiveindependent59.md)、[G3370](research/five-terms-20261229/budgettheorem59.md)、[G3385](research/five-terms-20261229/tworanks59.md) 和 [G3390](research/five-terms-20261229/wronskian59.md) 复核赋值、次数、局部级数与前卷输入。路线 B 保留多方向多分量、同像与高次伴随分量，尤其 [G3285](research/contracted-lines-20261229/blockdeficit58.md) 的其他来源贡献。路线 C 研究不限项数的 [G3373](research/five-terms-20261229/arbitrary59.md) 及其失效条件，不把给定 Newton 支撑或一个参数族当作一般归约。
4. 每轮保存推导、源码及实际输出，维护九份入口和中文 ctexbook、PDF。按实际范围区分局部形式化、有限测试、手写推导和待解决问题。不得使用未经证明的公理或证明占位。直到一般证明或真实反例经过独立严格核验，始终如实标明猜想未解决。

## 第五十八卷后的研究指令

唯一持久化研究工作区是本 GitHub 仓库。第五十八卷从 PR #56 的 `7161415` 接续，位于 `research/20261229-contracted-lines` 与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。按用户指定的当前分支继续，保留历史和未提交内容。后续独立研究轮使用独立分支及 PR，未经明确授权不合并。核对远端分支头、提交树、全部分支、PR、标签、Releases、目录和历史压缩包。不要用主分支的旧内容覆盖尚未合并的成果。

1. 先读[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[进度](research/PROGRESS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)、[失败记录](research/FAILED_APPROACHES.md)和[未决问题](research/OPEN_PROBLEMS.md)。本卷从[阅读边界](research/contracted-lines-20261229/boundaries58.md)进入。阶段性暂停文件只作原样核对，不替代最新提交。
2. 在仓库根运行 `python -B research/contracted-lines-20261229/replay58.py` 与 `python -B research/contracted-lines-20261229/supplement58.py`。按需要用 `links58.py --run` 分段复查历史。区分读入既存摘要、重新运行分段及一次递归执行。
3. 路线 A 交叉核对 G3172、G3263、G3308、G3313 与 G3325，特别检查正规化上的分歧、幂像提升的量词和分母。路线 B 沿非固有值集、无穷展开、Newton 多边形和块作用推进，保留同像、多方向和高次伴随分量。路线 C 不固定反例形状，从任意中间域开始。区分目标单项式和包含根变量的三维单项式。
4. 每轮更新本文件、README 和 research 下的七份入口、中文 ctexbook 与 PDF。保存推导、精确源码、实际日志、失败方案和可直接复算的起点。优先精确计算和可独立核验的形式证明。禁止证明占位或未证公理。有限枚举与局部引理只标为其实际覆盖范围。一般情形完整独立复核或真实二维多项式反例严格验证以前，保持未解决状态。

## 第五十七卷后的研究指令

以本 GitHub 仓库为唯一持久化研究工作区。接续 [PR #56](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/56) 所在的 research/20261228-projection-gap，原起点为 PR #55 的 07a48ac。每轮先核实最新可复核提交、分支、目录、标签、发布、PR 和历史归档。保留各卷、原件、失败记录及全部提交。使用独立研究分支和 PR，未经明确授权不合并。

1. 先读[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。从仓库根运行 python -B research/projection-gap-20261228/replay57.py，按需要加 --previous。核对本卷的[验证边界](research/projection-gap-20261228/finalaudit57.md)。
2. 路线 A 检验隐藏的取值、重根和坐标分母假设。逐步复核 G3151–3157、G3161–3172 与 G3177–3181，特别注意实际出现的根与给定多项式的根并非同一量词。路线 B 保留多个正方向、同像轴及高次伴随分量。路线 C 研究一般 Keller 对，不把任一固定曲线或分母视为普遍归约。
3. 每轮维护本文件、README 和 research 下的七份入口。新增推导、反例检查、精确源码和输出须能从仓库复核，更新中文 ctexbook 及 PDF。区分手写论证、部分形式化、有限核验、猜想、错误与未决步骤。禁用证明占位和未证公理冒充证明。只有一般情形的完整独立复核或经验证的真实平面反例才可结束研究。

## 第五十六卷后的研究指令

- 本 GitHub 仓库是唯一持久化研究工作区。本卷 research/20261227-local-fibres 从 PR #54 的 99d6a19 接续。每轮核对目录、历史、所有分支、PR、Releases、标签及压缩包，确定最新可复核提交。先读[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败方法](research/FAILED_APPROACHES.md)。保留已有研究和全部历史，以独立分支向 main 提交 PR，不自动合并。
- 在仓库根运行 python -B research/local-fibres-20261227/replay56.py。加 --previous 串联前卷常规检查。读 [本卷的验证边界](research/local-fibres-20261227/twostepaudit56.md)。复核 G2896–2904 的局部开根和拼接，G3018–3027 的真实分裂，G3035–3038 的根位置量词，G3050–3054 的三个整数和转动轨道。区分同一指数上的最小公倍数和互异指数上的乘积。
- 路线 A 独立审查、找漏项和潜在反例。路线 B 研究非固有值集、无穷远展开、Newton 多边形、分歧、真实单值群、多个匹配分量和高次伴随分量。路线 C 从任意 Keller 对出发，不假定某个分母、特定曲线、单轴或单次分裂。
- 维护本文件、README 及研究目录七项记录，保存新推导、源码、精确输出、验证范围与中文 ctexbook 论文。区分手证、引用、有限精算、部分形式化、待证和错误。不得凭证明占位或未证公理宣布完成。一般结论或真实平面反例经完整独立复核之前，继续标为未解决。

## 第五十五卷后的研究指令

- 本 GitHub 仓库是唯一持久化研究工作区。第五十五卷 research/20261227-laurent-moments 从 PR #53 的 e43035d 接续。每轮先查分支、PR、历史、目录、Releases、标签和压缩包，定位最新可复核的研究分支。读[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败方法](research/FAILED_APPROACHES.md)。保留旧卷与全部历史，独立分支和 PR 交付，不自动合并。
- 在仓库根运行 python -B research/laurent-moments-20261227/replay55.py。--previous 检查前卷常规验证链。读 G2893 的三个对象和 G2892 的验证边界，重点复核 G2875–2891 的图类、两圈作用、有限轴与开根。对柱面例子要检查定义域及正则性。
- 路线 A 审查命题依赖、隐藏条件和反例，路线 B 研究非固有值曲线、Newton 多边形、无穷远分裂、同盘多块、拓扑单值群与高次伴随分量，路线 C 寻找适用于全部 Keller 对的证明或真实反例。不能预设固定曲线、单轴、特定分裂数或 G317。
- 保存全部新增推导、精确源码、重放日志、中文 ctexbook 论文，维护本文件、README 和七项研究记录。区分手证、引用、有限证书、部分形式化、待证和错误。禁止用占位符或未证公理冒充证明。未完整独立复核适用于一般情形的解答前，明确保留猜想未解决的状态。

## 第五十四卷后的研究指令

- 本 GitHub 仓库是唯一持久化研究工作区。第五十四卷 research/20261227-synchronized-blocks 从 PR #52 的 6135681 接续。每轮先查分支、PR、历史、目录、Releases、标签和压缩包，定位最新可复核的研究分支。读[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败方法](research/FAILED_APPROACHES.md)。保留旧卷与全部历史，独立分支和 PR 交付，不自动合并。
- 在仓库根运行 python -B research/synchronized-blocks-20261227/replay54.py。--independent 复查重复素因子型矩阵的独立见证，--tenmillion 扩至千万指标，--previous 串联前卷。区分固定参数、充分大参数和有限样本，两个例外量词见 G2719。检查 G2638 的整轮换共轭，G2661 需要实际盘承担指定商，G2692 容许有限极点。
- 路线 A 审查命题依赖、隐藏条件和反例，路线 B 研究非固有值曲线、Newton 多边形、无穷远分裂、同盘多块、拓扑单值群与高次伴随分量，路线 C 寻找适用于全部 Keller 对的证明或真实反例。不能预设固定曲线、单轴、特定分裂数或 G317。
- 保存全部新增推导、精确源码、重放日志、中文 ctexbook 论文，维护本文件、README 和七项研究记录。区分手证、引用、有限证书、部分形式化、待证和错误。禁止用占位符或未证公理冒充证明。未完整独立复核适用于一般情形的解答前，明确保留猜想未解决的状态。

## 第五十三卷后的研究指令

- 唯一持久化研究工作区为本 GitHub 仓库。第五十三卷 research/20261227-affine-sections 从 PR #51 的 f69bfb8 接续。每轮从最新可复核提交开始，先读[起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)，清点目录、历史、所有分支、PR、标签、Releases 与压缩包。保留原件及提交历史，另立分支向 main 提交 PR，未经授权不合并。
- 在仓库根重放 python -B research/affine-sections-20261227/replay53.py。另加 --extended 核对 r 为 41 至 128 的证书，加 --previous 串联前卷。区分 G2443 的充分大参数、G2466 的有限区间、G2521 的全参数不等式与 G2536 的充分大参数。G2537 之后另取有限群或实际穿孔盘。计数前确认是同一盘、同一群、不同商核。
- 路线 A 独立复核，记录错误、隐含条件与反例。路线 B 研究非固有值、无穷远展开、Newton 多边形、分歧曲线、拓扑单值群、多条匹配分量和高次伴随分量。路线 C 针对一般 Keller 对，不预设固定曲线或两图模型。
- 保存数学推导、精确计算源码、日志和中文 ctexbook 论文，维护本文件、README 与七项研究记录。区分手证、外部输入、部分形式化、有限证书、待证和错误。禁止证明占位及未经证明的公理。只有一般证明或真实多项式反例经严格独立复核后才可宣布解决。

## 第五十二卷后的研究指令

- 唯一持久化研究工作区为本 GitHub 仓库。第五十二卷 research/20261227-far-orbits 从 PR #50 的 ca828fc 接续。每轮从最新可复核提交开始，先查[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)，核对历史、分支、PR、标签、Releases、目录及压缩包。保留原件和历史，另建分支向 main 提交 PR，未经授权不合并。
- 在仓库根重放 python -B research/far-orbits-20261227/replay52.py。先复核 G2346–2349 的局部展开、G2356–2366 的相对次数、G2385–2395 的乘积曲线与迹、G2411–2439 的满射和亏格。G2396 只在 G317 固定 d,n,i,j 且 r 充分大时成立。G2400 的上界限所选路径。G2422 依赖多次真分裂和给定商，G2431 引用了有限单群分类推论。
- 路线 A 独立查错、检验隐含条件、寻找潜在反例。路线 B 研究非固有值、无穷远展开、Newton 多边形、分歧曲线、拓扑单值群、多条匹配分量与高次伴随分量。路线 C 独立处理一般 Keller 对，不预设曲线。
- 保存推导、精算源码、日志和中文 ctexbook 论文，维护本文件、README 和七项研究记录。标明手证、形式化、待验证、猜想和错误。禁止证明占位与未证公理。只有一般证明或真实多项式反例经严格独立复核后才可宣布解决。

## 第五十一卷后的研究指令

- 唯一持久化研究工作区为本 GitHub 仓库。第五十一卷 research/20261227-mixed-traces 从 PR #49 的 2f93fbe 接续。每轮从最新可复核提交开始，先查[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)，核对历史、分支、PR、标签、Releases、目录及压缩包。保留原件和历史，另建分支向 main 提交 PR，未经授权不合并。
- 先在仓库根运行 python -B research/mixed-traces-20261227/replay51.py。逐项区分本轮重放和存档。复核 G2254–2272 的 Laurent 复合与换序，G2282–2286 的相位分配，G2298–2306 的实际盘和分块，G2307–2311 的同步与支撑。G2269 限 G317，G2293 有整除假设，G2306 限单原始轴局部组。
- 路线 A 独立查错、检验隐含条件、寻找潜在反例。路线 B 研究非固有值、无穷远展开、Newton 多边形、分歧曲线、拓扑单值群、多条匹配分量与高次伴随分量。路线 C 独立处理一般 Keller 对，不预设曲线。
- 保存推导、精算源码、日志和中文 ctexbook 论文，维护本文件、README 和七项研究记录。标明手证、形式化、待验证、猜想和错误。禁止证明占位与未证公理。只有一般证明或真实多项式反例经严格独立复核后才可宣布解决。

## 第五十卷后的研究指令

- 唯一持久化研究工作区为本 GitHub 仓库。第五十卷 research/20261226-boundary-orders 接续 PR #48 的 db41d90。从最新可复核提交开始，核对工作树、历史、分支、标签、Releases、开放 PR 和历史压缩包。先读[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。保留全部原件与提交，另建分支向 main 提交 PR，未经授权不合并。
- 仓库根运行 python -B research/boundary-orders-20261226/replay50.py。分别记录本轮实跑项目和来自前卷的存档。优先复查 G2165–2176 的换底和周期、G2183 的积分估计、G2191–2194 的素位与插值、G2197–2206 的两种对合。G2207 只适用于 G317，不能当作一般归约。
- 路线 A 独立查错与找反例。路线 B 研究非固有值集、无穷远展开、Newton 多边形、分歧曲线、拓扑单值群、多条匹配与高次伴随分量。路线 C 从一般 Keller 对出发，不固定曲线。
- 每轮保存新推导、复算源码、日志和中文 ctexbook 论文，维护本文件、README 及七项研究记录。明确手证范围、形式化范围、猜想、未决与失败。禁止以证明占位、未证公理或有限实验冒充证明。只有一般情形的完整证明或真实二维多项式反例经严格独立复核后才可宣布解决。

## 第四十九卷后的研究指令

- 唯一持久化研究区为本 GitHub 仓库。第四十九卷 research/20261226-axis-defect 接续 PR #47 的 7f36040。先核对最新提交、分支、完整目录、标签、Releases、历史压缩包和开放 PR。读[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)及[失败记录](research/FAILED_APPROACHES.md)。保留原件、历史和其他分支，每轮另建分支向 main 提交 PR，不自行合并。
- 在仓库根运行 python -B research/axis-defect-20261226/replay49.py。区分实跑结果与前卷所存的串联记录。优先复核 G2023–2028 的对偶与挠长、G2058 的远支差阶、G2078 的开根平均、G2092–2097 的两套格及根群证书、G2111–2115 的二阶分母与整数跨度。
- 路线 A 独立找漏洞、循环及边界反例。路线 B 研究非固有值集、无穷远展开、Newton 多边形、分歧曲线、拓扑单值群、多条匹配和任意高次伴随分量。路线 C 从一般 Keller 对出发，避免把固定曲线或局部组合数据作为普遍假设。
- 保存全部新推导、精确源码、日志和中文 ctexbook 论文，维护本文件、README 和七项研究记录。区分证明、待复核、猜想与错误。禁止使用证明占位或未经证明的公理冒充证明。一般证明或真实二维多项式反例经严格独立复核后才能宣称解决。

## 第四十八卷后的研究指令

- 唯一持久化研究区为本 GitHub 仓库。第四十八卷 research/20261226-slice-differences 接续 PR #46 的 23c3a3f。先核对最新提交、分支、完整目录、标签、Releases、历史压缩包和开放 PR。读[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)及[失败记录](research/FAILED_APPROACHES.md)。保留原件、历史和其他分支，每轮另建分支向 main 提交 PR，不自行合并。
- 在仓库根运行 python -B research/slice-differences-20261226/replay48.py。区分实跑结果与前卷所存的串联记录。优先复核 G1962–1965 的删支对偶、G1979–1988 的换图与短周期、G2002–2006 的整数格消元和 G2010–2016 的素数分母及特征和假设。
- 路线 A 独立找漏洞、循环及边界反例。路线 B 研究非固有值集、无穷远展开、Newton 多边形、分歧曲线、拓扑单值群、多条匹配和任意高次伴随分量。路线 C 从一般 Keller 对出发，避免把固定曲线或局部组合数据作为普遍假设。
- 保存全部新推导、精确源码、日志和中文 ctexbook 论文，维护本文件、README 和七项研究记录。区分证明、待复核、猜想与错误。禁止使用证明占位或未经证明的公理冒充证明。一般证明或真实二维多项式反例经严格独立复核后才能宣称解决。

## 第四十七卷后的研究指令

- 唯一持久化研究区为本 GitHub 仓库。第四十七卷 research/20261223-terminal-pairs 接续 PR #45 的 3955c9b。先检查最新提交、文件目录、分支、标签、Releases、全部压缩包与开放 PR。读[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。保留历史、原件与并行分支，每轮另建分支向 main 提交 PR，不自行合并。
- 在仓库根运行 python -B research/terminal-pairs-20261223/replay47.py。历史复算可分段，明确哪些已实跑、哪些依赖留存记录。重点独立核对 G1843–1848 的终点阶数、G1870–1872 与 G1882 的特征限制、G1886–1901 的消失和素数估计、G1910–1929 的分圆投影及二阶变分。
- 并行推进独立审查、非固有值集与无穷远展开、Newton 多边形、分歧曲线、拓扑单值群、多条匹配及高次数伴随分量。保留不依赖双底值图、不预设曲线和次数的一般证明路线。
- 保存全部新推导、精确源码、验证记录及中文 ctexbook 论文。维护本文件、README 与七项研究记录。标清已证明、待复核、猜想及错误结论。不得使用证明占位或未经证明的公理。只有一般证明或真实二维多项式反例经严格独立复核后才能宣称解决。

## 第四十六卷后的研究指令

- 本 GitHub 仓库是唯一持久化研究工作区。第四十六卷 research/20261223-critical-axis 接续 3dda604。先核对目录、历史、分支、标签、Releases、压缩包和未合并 PR，按最新可复核提交接续。保留原件和全部历史，每轮另开分支，向 main 提交 PR，不自行合并。
- 依次读[起点](research/NEXT_TASK.md)、[进度](research/STATUS.md)、[证明依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)与[失败记录](research/FAILED_APPROACHES.md)。在仓库根运行 python -B research/critical-axis-20261223/replay46.py。历史验证可以分段执行，须标清实跑和复用范围。
- 独立审查 G1757–1787 的赋值精度、G1798–1805 的旋转与分数次共振、G1819–1823 的单位根引理、G1825–1831 的极限及 G1836 的整性。继续非固有值集、Newton 多边形、无穷远展开、分歧、拓扑单值群及多条匹配分量和高次伴随分量。保留不限曲线与次数的一般路线。
- 每轮保存中文 ctexbook 论文、数学推导、精确源码与记录，更新本文件、README 和七项研究记录。区分证明、计算、猜想与失败。严禁用证明占位或未经证明的公理填补缺口。只有一般证明或真实多项式反例经严格独立复核后才可宣称解决。

## 第四十五卷后的研究指令

- GitHub 本仓库是唯一持久化研究工作区。第四十五卷 research/20261222-odd-moments 接续 ccfe6d6。每轮先核对分支、目录、历史、标签、Releases、存档和未合并 PR，从最新可复核提交接续。保留原件及历史，另开分支，向 main 提交 PR，不自行合并。
- 优先读[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。从仓库根运行 python -B research/odd-moments-20261222/replay45.py。前卷按记录分段重放。
- 独立审查 G1683–1695、G1703–1711、G1717–1729、G1734–1737、G1743–1750。继续非固有值集、无穷远、Newton 多边形、分歧曲线、拓扑单值群、多条匹配分量和高次伴随分量。一般路线不固定首边或反例次数。
- 保存中文 ctexbook 论文、推导、源码、验证和失败记录。每轮更新本文件、README 和七项研究记录。严格区分已证条件命题、计算验证、待证和错误论证，不用占位或未证公理。除非一般证明或真实多项式反例经严格独立复核，不得宣称解决。

## 第四十四卷后的研究指令

- GitHub 本仓库是唯一持久化研究工作区。第四十四卷 research/20261222-linear-center 接续 10af239。每轮先核对分支、目录、历史、标签、Releases、存档和未合并 PR，从最新可复核提交接续。保留原件及历史，另开分支，向 main 提交 PR，不自行合并。
- 优先读[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。从仓库根运行 python -B research/linear-center-20261222/replay44.py。前卷按记录分段重放。
- 独立审查 G1610、G1634、G1643–1646、G1655、G1665–1669、G1672–1676。继续非固有值集、无穷远、Newton 多边形、分歧曲线、拓扑单值群、多条匹配分量和高次伴随分量。一般路线不固定首边或反例次数。
- 保存中文 ctexbook 论文、推导、源码、验证和失败记录。每轮更新本文件、README 和七项研究记录。严格区分已证条件命题、计算验证、待证和错误论证，不用占位或未证公理。除非一般证明或真实多项式反例经严格独立复核，不得宣称解决。

## 第四十三卷后的研究指令

- 以 GitHub 本仓库为唯一持久化研究工作区。第四十三卷 research/20261222-remainders 从 4df2d21 接续。下一轮从最新可复核提交开始，先检查分支、提交、目录、标签、Releases、未合并 PR 和存档。保留全部原件和历史，独立开分支，向 main 提交 PR，不自行合并。
- 先读[起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。在仓库根运行 python -B research/remainders-20261222/replay43.py。前卷可按各卷记录分段重放。
- 独立复查 G1533、G1552、G1566–1569、G1576 和 G1589–1600。多分量路线保留多条匹配分量、高次伴随分量、非固有值集、无穷远、分歧曲线和拓扑单值群问题。一般路线从任意次数出发，检查一次中心等未覆盖假设。
- 保存推导、精确源码和记录、中文 ctexbook 论文与失败方案，更新本文件、README 和七项研究记录。区分手证、计算前提、已形式化步骤、猜想与被否结论。不得用证明占位或未证公理充当证明。局部排除或有限计算均不解决一般问题。

## 第四十二卷后的研究指令

- GitHub 仓库是唯一持久化研究工作区。第四十二卷在 research/20261222-traces 从 aee4bdd 接续。下一轮以实际可复核的最新提交为准，核对目录、分支、历史、标签、开放 PR、Releases 和压缩包。保留旧成果与历史，在独立分支上工作，向 main 开 PR，不自行合并。
- 先读[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)和[验证记录](research/VERIFICATION.md)。在仓库根运行 python -B research/traces-20261222/replay42.py。历史核对可用同目录的 history42.py 分段运行。
- 独立审查 G1448–1532，尤其核查 G1515 的一次项、G1518 的两层根组、G1522 的负幂界及 G1529 的枚举范围。多分量路线同时推进多条匹配分量、高次伴随分量、非固有值集、分歧曲线、拓扑单值群与横极轴。一般路线优先寻找任意次数适用的约束。
- 保留所有新推导、精确计算程序、日志、中文 ctexbook 论文和失败方案，维护本文件、README 和七项研究记录。分清已证引理、计算前提、待核查步骤、猜想和已否定论断。禁用证明占位或未证公理。仅有经过严格独立复核的一般证明或真实反例才算解决。

## 第四十一卷后的研究指令

- 本仓库是唯一持久化研究工作区。第四十一卷在 research/20261222-heights 从 46dd79f 接续。检查全部目录、历史提交、分支、标签、PR、Releases、归档和最新可复核提交。每轮独立分支，向 main 开 PR，保留原始材料和历史，不自行合并。
- 先读[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)、[验证记录](research/VERIFICATION.md)。从仓库根运行 python -B research/heights-20261222/replay41.py。--previous 串联前卷，留足时间和内存。
- 独立审查 G1349–1354、G1386–1398、G1423–1430 的开根、横向指数及特征指数证明。多分量路线继续 G905 的两点、未同时分拆与高次伴随分量，追踪非固有值集、分歧曲线和拓扑单值群。一般路线查 G1440 的适用范围并给所有潜在反例寻找共同限制。
- 保存完整推导、修正、失败方案、可复算程序、验证日志和中文 ctexbook 论文。维护本文件、README 和七份研究记录。区分手证、形式化、依赖有限计算的结论和猜想。不用证明占位或未证公理。仅有覆盖一般情形且经独立严格复核的证明或反例才可宣布解决。

## 第四十卷后的研究指令

- 唯一持久化研究工作区为本仓库。第四十卷在 research/20261222-action 从 4be1370 接续。先检查目录、提交、分支、PR、标签、Releases、压缩包及最新可复核头。每轮独立分支向 main 开 PR，不自行合并，不改写历史。
- 先读[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)、[验证记录](research/VERIFICATION.md)。在仓库根运行 python -B research/action-20261222/replay40.py 核对本卷，--previous 串联前卷，保留时间与内存余量。
- 三路并行。独立审查 G1278–1282、G1299–1313、G1314–1323。多分量路线查 G1325 的严格宽度、G1328 的系数空缺和对称情形。一般路线查 G1256 的无穷剩余域、六次投影、匹配、高次伴随分量、拓扑单值群和一般分歧理论。继续未限定分拆的问题。
- 保存推导、纠错、失败原因、源码、日志及中文 ctexbook 论文，维护本文件、README 和七份研究记录。明确区分手证、形式化、有限计算和猜想。不用证明占位或未证公理代替证明。一般证明或真实二维反例必须独立复核。

## 第三十九卷后的研究指令

- 唯一持久化研究工作区为本仓库。第三十九卷在 research/20261221-critical 从 9823aaf 接续。每轮复核目录、历史、分支、PR、标签、Releases 和历史压缩包，从最新可复核的累计提交开独立分支，向 main 提交 PR，不自行合并或改写历史。
- 先读[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)、[复算说明](research/VERIFICATION.md)。在仓库根运行 python -B research/critical-20261221/replay39.py。用 --previous 串联上游常规重放，耗时较长。
- 并行推进独立审查、多分量和一般路线。独立核对 G1184、G1215、G1228、G1242、G1246。先查 G1219 的四点方程和 G1246 势函数的三次情形。保留非固有值集、无穷展开、分歧与拓扑单值群、多个匹配及高次伴随分量和 G489 等路线。
- 每轮保存全部推导、纠错、失败原因、可复算源码、日志及中文 ctexbook 论文。维护本文件、README 和七份研究记录。关键引理尽量形式化。严禁以证明占位、未证公理或有限检验代替全称证明。一般证明或真实的二维多项式反例须严格独立复核。

## 第三十八卷后的研究指令

- 唯一持久化研究工作区为本仓库。第三十八卷在 research/20261221-moments 从 7201ebe 接续。每轮复核目录、历史、分支、PR、标签、Releases 和历史压缩包，从最新可复核的累计提交开独立分支，向 main 提交 PR，不自行合并或改写历史。
- 先读[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)、[复算说明](research/VERIFICATION.md)。在仓库根运行 python -B research/moments-20261221/replay38.py。用 --previous 串联上游常规重放，耗时较长。
- 并行推进独立审查、多分量和一般路线。独立核对 G1085、G1115、G1142、G1150，研究 G1143 的交集与 G905 的多个高重底值。保留非固有值集、无穷展开、分歧与拓扑单值群、多个匹配及高次伴随分量和 G489 等路线。
- 每轮保存全部推导、纠错、失败原因、可复算源码、日志及中文 ctexbook 论文。维护本文件、README 和七份研究记录。关键引理尽量形式化。严禁以证明占位、未证公理或有限检验代替全称证明。一般证明或真实的二维多项式反例须严格独立复核。

## 第三十七卷后的研究指令

- 仅以本仓库持久化研究。第三十七卷在 research/20261221-germs 从 0021200 接续。复核目录、历史、分支、PR、标签、Releases 及历史压缩包，从最新可复核的累计提交开独立分支，向 main 提交 PR，保留旧分支与历史，不自行合并。
- 先读[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)和[复算说明](research/VERIFICATION.md)。在仓库根运行 python -B research/germs-20261221/replay37.py。用 --previous 串联上游常规重放，耗时较长。
- 平行推进独立审查、多分量和一般路线。独立复核 G1058–1065，检查首一与中心化。优先研究 G1056 的一次运动分量及 G1080 的三重根。保留 G489、非固有值集、无穷远展开、分歧与单值群、匹配和高次伴随分量。
- 每轮保存推导和失败原因、精确源码、验证日志与中文 ctexbook 论文。更新本文件、README 和七份研究记录。尽量形式化关键引理。严禁证明占位、以新增未证公理冒充证明、用有限试算替代全称命题。只有一般证明或真实反例经完整独立复核才能宣布解决。

## 第三十六卷后的研究指令

- 研究只持久化到此仓库。本卷在 research/20261221-lines 从 30a1583 接续。核对目录、历史、分支、PR、标签、Releases 及压缩包，从最新可复核的累计提交另开分支，向 main 提交 PR，保留旧分支与历史，不自行合并。
- 先读[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖关系](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)及[复算说明](research/VERIFICATION.md)。本卷在仓库根运行 python -B research/lines-20261221/replay36.py --isolate。--previous 可串联此前常规重放。可独立复核 G980 和 G982 的整除边界。
- 平行推进独立审查、多分量与一般路线。G975 与 G997 必须分别核对 G861、G899 和 G905 的假设。优先检验公共临界点的多层分离。保留不固定曲线的 G489 与非固有值集、单值群、多条匹配及高次数伴随分量的研究。
- 每轮保存推导与失败原因、可复算源码、日志、中文 ctexbook 论文，更新本文件、README 和七份研究记录。优先精确算术和关键引理形式化，禁止证明占位与新增未证公理。只有一般情形的完整证明或真实反例经独立严格复核，才能宣告解决。

## 第三十五卷后的研究指令

- 仅用本 GitHub 仓库持久化。本卷在 research/20261221-single 从 f461aad 接续。核查目录、提交、分支、PR、标签、Releases 及压缩包，从最新可复核的累计提交另开分支，向 main 提 PR，不合并或改写历史。
- 从[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)及[复算说明](research/VERIFICATION.md)进入。仓库根运行 python -B research/single-20261221/replay35.py。第八阶大矩阵另选 --quartic。
- 按 [G928](research/single-20261221/review35.md) 交叉核对 G660、G716 的几何前提、G867 反向充分性、G915 三点代数问题与 G922 的有限秩证书。并行推进独立审查、非固有值集与多分量、一般归约。保留 G489 的全称量词。
- 每轮保存推导、中文 ctexbook、源码、日志与失败原因，维护本文件、README 和七份研究记录。优先精确算术与关键引理形式化，禁止占位与新增未证公理。只有完整一般证明或真实反例经独立严格复核，才能宣告解决。

## 第三十四卷后的研究指令

- 仅用本 GitHub 仓库持久化。第三十四卷在 research/20261221-six 从 3940f23 接续。核查所有目录、分支、提交、PR、标签、Releases 及历史压缩包后，从最新已核实的累计提交开独立分支。向 main 提 PR，不自动合并，不改写历史。
- 从[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)和[复算说明](research/VERIFICATION.md)进入。仓库根运行 python -B research/six-20261221/replay34.py。两个大例可分开选择 --eight 或 --seven。
- 独立复查 [G859](research/six-20261221/review34.md)。分开 G660 的一般中间域、G806 和 G822 的多项式引理、G830 和 G847 的反向构造。并行推进多条匹配分量与伴随分量、极轴和无穷远、一般中间域及不依赖固定曲线的论证。
- 每轮保存全部新推导、失败原因、中文 ctexbook、可复算源码及日志。更新本文件、README 和七份研究记录。优先精确计算与关键引理形式化，不得用占位或未经证明的公理填补缺口。只有一般证明或真实反例经独立复核，才可宣告解决。

## 第三十三卷后的研究指令

- 仅用本 GitHub 仓库持久化。第三十三卷从 bd9b85a 在 research/20261221-rotation 接续。每轮核查全部目录、历史、分支、PR、标签、Releases 及历史压缩包，选最新已核实的累计提交开独立分支，向 main 提 PR，不自动合并、不改写原历史。
- 先读[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)及[复算说明](research/VERIFICATION.md)。从仓库根运行 python -B research/rotation-20261221/replay33.py。上游重放可分段，参见第三十一卷 chain31.py 和 leaf31.py。
- 按 [G798](research/rotation-20261221/audit33.md) 独立复核三条路径。区分 G660 一般中间域、G777 水平支撑、G762 与 G791 的专用方程。计数时分开零根、非零轨道以及终点。并行研究无穷远与多分量、非固有值集与单值群、一般递推问题。G489 讨论递推归零。
- 每轮保存全部推导、中文 ctexbook、可复算程序与日志，更新本文件、README 和七份研究记录。优先精确计算及关键引理形式化。严禁占位证明与引入未证公理。只有完整一般证明或真实多项式反例经独立核验才能宣告解决。

## 第三十二卷后的研究指令

- 仅用本 GitHub 仓库持久化。第三十二卷从 7ac38b2 在 research/20261221-trees 接续。每轮核查全部目录、历史、分支、PR、标签、Releases 及历史压缩包，选最新已核实的累计提交开独立分支，向 main 提 PR，不自动合并、不改写原历史。
- 先读[下一步](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)及[复算说明](research/VERIFICATION.md)。从仓库根运行 python -B research/trees-20261221/replay32.py。上游重放可分段，参见第三十一卷 chain31.py 和 leaf31.py。
- 按 [G745](research/trees-20261221/audit32.md) 独立复核三条路径。分开 G650 的二次关系情形 II、G731 的局部次数及 G660 的一般中间域。并行研究无穷远与多分量、非固有值集与单值群、一般递推问题。G489 讨论递推归零。
- 每轮保存全部推导、中文 ctexbook、可复算程序与日志，更新本文件、README 和七份研究记录。优先精确计算及关键引理形式化。严禁占位证明与引入未证公理。只有完整一般证明或真实多项式反例经独立核验才能宣告解决。

## 第三十一卷后的研究指令

- 只用本 GitHub 仓库持久化研究。第三十一卷从 832318d 在 research/20261221-split 接续。每轮核对全部目录、历史、分支、标签、Releases、PR 和压缩包，从最新可复核的累计提交创建独立分支，对 main 提 PR，不自动合并或改写历史。
- 先读[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)与[核验环境](research/VERIFICATION.md)。仓库根执行 python -B research/split-20261221/replay31.py。--previous 递归至第十卷。也可用 python -B research/split-20261221/chain31.py 分段复算，--matrix 和 --large 另行调用较大计算。
- 同时推进独立审查、无穷远与多分量、一般理论。按 [G684](research/split-20261221/audit31.md) 重读。G676b 限于 G650 的情形 II，G660–663 可分出一般中间域部分。保留情形 I 的 G630、任意投影次数和 G489。
- 保留原研究及失败记录，更新中文 ctexbook、计算源码和验证日志及九份研究入口。优先精确计算与关键引理形式化。严格区分已证明、待验证、猜想及错误，禁止占位证明与新增未证公理。只有一般证明或真实多项式反例经独立完整复核后才可宣告解决。

## 第三十卷后的研究指令

- 只把本 GitHub 仓库作为持久化研究工作区。第三十卷在 research/20261220-discriminant 从 49809e4 接续。下一轮先核对所有跟踪目录、历史、分支、标签、Releases、PR 和压缩包，选最新可复核的累计成果创建独立分支，向 main 提 PR，保留历史，不自动合并。
- 从[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)进入。在仓库根执行 python -B research/discriminant-20261220/replay30.py，附加 --previous 可递归重放第十至第二十九卷，--matrix 与 --large 对应两类独立大计算。
- 独立审查、无穷远与多分量、一般理论同时推进。先按 [G648](research/discriminant-20261220/audit30.md) 重读依赖。G647 只在 G593 的情形 I 下使用。G630 的充分性可独立核验，尚无实际解。保留分裂情形、任意投影次数及 G489。
- 严格区分已证、待核、猜想、反例和失败方案。尽量精确计算并形式化关键引理，禁止证明占位与未经证明的公理。保存新增推导、计算程序和日志、中文 ctexbook 及九份研究入口。仅在一般证明或真实二维多项式反例经独立严格复核后才能宣布解决。

## 第二十九卷后的研究指令

- 以本 GitHub 仓库为唯一持久化研究工作区。第二十九卷在 research/20261220-reconstruction 从 f14c772 接续。新一轮先核对全部跟踪目录、历史、分支、标签、Releases、PR 和压缩包。从最新可复核的累计成果提交新开分支，向 main 提独立 PR，保留全部历史，不自动合并。
- 先读[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)及[失败记录](research/FAILED_APPROACHES.md)。在根目录运行 python -B research/reconstruction-20261220/replay29.py。--previous 递归重放第十至第二十八卷常规记录，--matrix 单独重算第二十八卷权 47 矩阵，--large 另算第二十卷大矩阵。
- 同时推进独立审查、无穷远与多分量、一般理论。先复核 G595–607 的接触计数和两端开根。G608–609 是构造反例的充分条件，尚未找到满足条件的实例。保留一般投影次数和其他候选路线。
- 严格区分书面证明、外部输入、精确计算、猜想和错误。关键步骤尽量形式化，不得用证明占位或未证公理。保存全部新增推导和失败记录、源码与日志、中文 ctexbook 和九份研究入口。只有完整的一般证明或真实反例经独立严格复核后才能宣布解决。

## 第二十八卷后的研究指令

- 仅以本 GitHub 仓库为持久化工作区。第二十八卷在 research/20261220-vertical 从 42ca3eb 接续。每轮核对全部跟踪目录、历史、分支、标签、Releases、PR 和压缩包。从最新可复核的累计成果提交另开分支，向 main 提交独立 PR，保留全部历史，不自动合并。
- 先读[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)与[失败记录](research/FAILED_APPROACHES.md)。在根目录运行 python -B research/vertical-20261220/replay28.py。--previous 递归核对第十至第二十七卷常规记录，--matrix 另算本卷权 47 的两项秩检验，--large 另算第二十卷大矩阵。
- 继续独立审查、无穷远及多分量、一般理论三条路线。优先复核 G551b、G555、G564–568 的几何和次数前提。G569 的行列式要求恰两条特殊分量且 C=1。保留多分量、其他投影次数、一般递推方向。
- 严格区分书面证明、外部数学输入、精确计算、待验证猜想和错误。保留失败记录，关键步骤尽量形式化，禁止用证明占位或未证公理。保存全部新增推导、计算源码与日志、中文 ctexbook 和九份研究入口。只有完整的一般证明或真实反例经独立严格复核才能宣布解决。

## 第二十七卷后的研究指令

- 唯一持久化工作区为本 GitHub 仓库。第二十七卷 research/20261220-relations 从第二十六卷 8c110be 接续。每轮核对全部跟踪目录、历史、分支、标签、Releases、PR 和压缩包。选择覆盖最新可复核成果的提交另开独立分支，对 main 建累计 PR，保留此前历史，不自动合并。
- 先读[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)与[失败记录](research/FAILED_APPROACHES.md)。在根目录运行 python -B research/relations-20261220/replay27.py。--previous 递归核对第十至第二十六卷常规输出，--large 另算第二十卷大矩阵。
- 继续独立审查、无穷远及多分量、一般理论三条路线。特别复审 G524–526 的共同开根数和 G536 的绕数。G542 的正规化只用于已列明的单个二次因子。更高次数及一般判据仍是目标。
- 逐项区分书面推导、外部数学输入、机器核对、待验证结论和错误。保留失败例，关键步骤尽可能形式化，禁止用证明占位或未证公理。每轮保存推导、源码、逐项输出、中文 ctexbook 及九份研究入口。只有一般性完证或真实反例并经独立严格复核，才能宣布解决。

## 第二十六卷后的研究指令

- 唯一持久化研究工作区是本 GitHub 仓库。第二十六卷分支 research/20261220-remainders 从第二十五卷 e5bea3e 接续。每次检查全部目录、提交历史、分支、PR、标签、Releases、跟踪和历史压缩包。选覆盖最新可复核结果的提交另开独立分支，对 main 建累计 PR，保留各卷与全部历史，不自动合并。
- 开始时阅读[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[核验](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。在仓库根执行 python -B research/remainders-20261220/replay26.py。--previous 递归核对第十至第二十五卷常规输出，--large 另算第二十卷大矩阵。按实际范围记录。
- 继续独立审查、无穷远分量和一般理论三条路线。优先复查 [G512–514](research/remainders-20261220/exclude26.md)。将根组、共轭根和曲线点分开，检查迁移到特殊底值时的单根条件。不把有理表示的排除直接推广到高次代数关系。
- 每轮保存中文 ctexbook 论文、推导、计算源码、日志和失败分支，更新本文件、README 与七项研究记录。优先精确运算并查形式化声明的依赖。禁用证明占位和未证公理。只有一般证明或真实多项式反例经严格独立复核才算完成。

## 第二十五卷后的研究指令

- 唯一持久化研究工作区是本 GitHub 仓库。第二十五卷分支 research/20261220-widths，接续第二十四卷 725f1b2。每轮检查目录、历史提交、所有分支和 PR、标签、Releases、跟踪及历史压缩包。从包含全部最新可复核成果的头另开独立分支，对 main 建累计 PR。不擅自合并、改写或删减前卷。
- 从[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[核验](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)接续。在仓库根执行 python -B research/widths-20261220/replay25.py。--previous 重放第十至第二十四卷常规项，--large 另算第二十卷大矩阵。标明实际跑过的范围。
- 继续并行推进独立审查、无穷远多分量与单值群、一般证明及反例探索。优先复核 [G485–489](research/widths-20261220/length25.md)。将首次归零与取得非零线性关系分开。把局部行列式单位、一般纤维上的可解性和整个平面上的常数行列式严格区分。
- 保留推导和失败分支。采用精确计算，关键引理尽量形式化并查依赖。不得用证明占位、未证公理或有限样本冒充一般证明。每轮更新中文 ctexbook、计算源码、核验日志、本文件、README 及七项研究记录。只有经严格独立复核的一般证明或真实多项式反例才算完成。

## 第二十四卷后的研究指令

- 以本仓库为唯一持久化研究工作区。第二十四卷分支 research/20261220-layers，父卷头 9e39b10。先核对所有分支、PR、历史、标签、Releases 和压缩包。沿所有可复核成果的最新头另开独立分支，向 main 提累计 PR，保留旧分支和历史，不擅自合并。
- 从[下一轮起点](research/NEXT_TASK.md)、[现状](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[复算](research/VERIFICATION.md)、[失败记录](research/FAILED_APPROACHES.md)接续。先从根目录运行 python -B research/layers-20261220/replay24.py。可加 --previous 重放第十至第二十三卷的常规检查。--large 另算第二十卷大矩阵。注明实际执行范围。
- 同步推进共同标号和投影的独立复查、多条分歧像与高次数伴随分量的研究、一般性证明及反例的探索。区分整条光滑图与商上的局部统一化、首次分裂与第一个特征指数、局部形式解与全局多项式。参见[第二十四卷结尾](research/layers-20261220/end24.md)。
- 优先做精确计算，关键引理尽量形式化并核查依赖。不得用证明占位或未证公理。每轮保存新增推导、代码、验证日志、中文 ctexbook，更新本文件、README 及七项研究记录。发现错误时标明受影响结论，恢复误排除情形。未经严格独立复核的一般证明或真实反例不得宣布解决。

## 第二十三卷后的研究指令

- 唯一持久化工作区为此 GitHub 仓库。第二十三卷在 research/20261220-packets，父卷头 694ece8。核对远端各分支、PR、历史、标签、Releases 及压缩包。沿最新可复核头另开分支，不改写前卷，向 main 提累计 PR，不擅自合并。
- 先读[下一轮起点](research/NEXT_TASK.md)、[现状](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[复算](research/VERIFICATION.md)、[失效方案](research/FAILED_APPROACHES.md)。从根目录运行 python -B research/packets-20261220/replay23.py。可加 --previous 递归重放旧卷常规输出，或另用 --large 复算第二十卷大矩阵。注明实际覆盖范围。
- 同时复核[移动圆和片组](research/packets-20261220/packet23.md)、研究多条像及高次数伴随分量、从[正宽度首面](research/packets-20261220/weights23.md)或其他独立方向探索一般论证。分别写明何处需要独根、某一端无分歧、二重惯性、片对传递。每个轴和像的标号、次数和稳定子分别计算。
- 优先精确计算，尽可能形式化并检查依赖，不使用证明占位或无证公理。每轮将推导、源码、验证日志、中文 ctexbook 和下一步存入仓库，更新本文件、README 和七项研究记录。发现错误明确影响范围，恢复被误排除的情形。完整一般证明或真实反例未经独立严格复核，不能宣布解决。

## 第二十二卷后的研究指令

- 以此 GitHub 仓库为唯一持久化研究工作区。第二十二卷在 research/20261220-ramification，父提交 1f19ef2。核对远端分支、PR 头、提交、标签、Releases 和历史包。若有较新可复核头，从该头接续。每轮另开分支，向 main 提累计 PR，保留原件和全部历史，不擅自合并。
- 先读[下一轮起点](research/NEXT_TASK.md)、[现状](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[复算](research/VERIFICATION.md)、[失效方案](research/FAILED_APPROACHES.md)。从仓库根运行 python -B research/ramification-20261220/replay22.py。可用 --previous 重放旧卷常规输出，--large 复算第二十卷大矩阵。记录各自实际运行范围。
- 并行复核[参数和终点](research/ramification-20261220/polygon22.md)、研究多条像的共同标号和无穷远首差、探索一般覆盖及其他路线。单像、二重惯性、真轴同方向或本原性均须显式说明。切向消失总阶与奇点数有别。
- 优先精确计算和可复核的形式化，禁止证明占位或引入未证公理。每轮保存全部推导、计算源码、实测记录、中文 ctexbook 和下一步，更新本文件、README 及七份研究记录。发现问题明确受影响的结论，重新开放被误排除的候选。未经完整证明和独立复核，不宣布解决。

## 第二十一卷后的研究指令

- 以本 GitHub 仓库为唯一持久化工作区。第二十一卷位于 research/20261220-orbits，父卷头为 d3a2d54。先核对远端分支、PR、提交父链、Releases、标签和历史包。从最新可复核研究头另开分支，向 main 提累计 PR。保留原件和全部历史，不擅自合并。
- 依次查阅[下一轮起点](research/NEXT_TASK.md)、[现状](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)、[失败记录](research/FAILED_APPROACHES.md)。运行 python -B research/orbits-20261220/replay21.py。可分开用 --previous 递归复算旧卷、--large 复算第二十卷八变量大矩阵，保留实测日志。
- 三线同时推进。审查 [G368–376](research/orbits-20261220/crossing21.md) 的有限局部群、相交、分类及指标论证。比较多条分歧像的高度与匹配交数。一般路线从任意域次数和惯性出发，避免将二重惯性、单像、极小性或存在循环层作为普遍假设。
- 优先精确计算，尽量形式化关键命题并核对实际依赖，禁止证明占位或新增未证公理。每轮保存全部推导、源码、复算记录、中文 ctexbook 和未决起点，更新本文件、README 及七项研究记录。若发现错误，说明受影响的结论并重新开放候选。未经完整证明和独立复核，不能宣布解决。

## 第二十卷后的研究指令

- GitHub 仓库是唯一持久化工作区。第二十卷在 research/20261220-contact，从第十九卷 fed64d5 接续。先核对远端分支、PR 头、父提交、Releases、标签和历史压缩档。沿最新可复核的研究头另开分支，向 main 提累计 PR。保留旧材料、历史和失败记录，未经授权不合并或改写。
- 先读[下一轮起点](research/NEXT_TASK.md)、[现状](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)、[失败方案](research/FAILED_APPROACHES.md)。从仓库根运行 python -B research/contact-20261220/replay20.py --previous。另用 --large 复算八变量矩阵，可分开运行以降低并发内存使用。
- 同步推进三条路线。独立核查 [G343–345](research/contact-20261220/base20.md) 中间开曲面纤维化、目标次数比、换底与矩形。对高次数伴随分量检查 [G325–328](research/contact-20261220/ends20.md) 及 [G340–342](research/contact-20261220/torus20.md) 的缺点计数。一般方向不预设曲线、次数、边界数或原映射有自同构。
- 优先用精确计算，检查 Lean 实际依赖，禁止证明占位或新增未证公理。每轮保存推导、源码、实测日志和中文 ctexbook，更新本文件、README 及七项研究入口。指出错误并恢复对应候选。一般证明或真实反例未经严格独立复核，不宣布解决。

## 第十九卷后的研究指令

- 此 GitHub 仓库是唯一持久化工作区。第十九卷在 research/20261219-square，从第十八卷 6b29b28 续建。续研先核对远端分支、提交父链、PR、标签、Releases 及历史压缩档。在最新可复核提交上另开独立分支，向 main 提累计 PR。未经授权不合并、不改写历史、不覆盖旧材料。
- 先读[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)和[验证](research/VERIFICATION.md)。在仓库根运行 python -B research/square-20261219/replay19.py --previous。用 --large 另算 G275 第一行最大矩阵，预留足够内存。每轮更新九项入口、中文 ctexbook、证明、源码和实测日志。
- 平行推进独立审查、多分量无穷几何、一般证明或真实反例。复核 [G297–298](research/square-20261219/rows19.md) 的根组投影、[G304–305](research/square-20261219/even19.md) 的权比较和 [G307–308](research/square-20261219/onecheck19.md) 正反两张图。发现错误要明示、更正并恢复对应候选。
- 优先精确计算，标明手证、外部输入、特征零排除、有限样本及未决命题。不得以占位证明或自设未证公理冒充完整证明。未得到严格独立复核的一般证明或真实二维多项式反例，不得宣布解决。

## 第十八卷后的研究指令

- 唯一持久化工作区为本 GitHub 仓库。第十八卷在 research/20261219-rulings，基点为第十七卷 5785e2e。检查最新分支、提交父链、PR、标签、Releases 和历史压缩包。从最新可核实的进度提交续建独立分支，向 main 提累计 PR。未获明确授权不合并、不改写历史、不覆盖旧材料。
- 先读[下一轮入口](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)和[验证](research/VERIFICATION.md)。从仓库根执行 python -B research/rulings-20261219/replay18.py --previous。每轮更新九项入口、中文 ctexbook 论文、逐项推导、精确源码和实测输出。
- 并行推进独立审查、多分量几何、一般证明或真实反例。复核 [G262](research/rulings-20261219/independent18.md) 的正反换坐标、[G259](research/rulings-20261219/approx18.md) 的全组截断及 [G260](research/rulings-20261219/quadratic18.md) 的二次临界曲线。若投影阶数或某组完整性被推翻，恢复对应的次数族。
- [G261](research/rulings-20261219/square18.md) 和 [G150](research/seven-20261215/lift10.md) 是可反向构造的两类判据。平方系统须保留三项负幂检查、逆变换参数关系及两行不同的最高系数。短边四和五均未解，不限制之后对任意短边的工作。禁止以计算截断、局部型、候选表、形式化片段或带占位的证明宣布完成。一般性解答须严格独立复核。

## 第十七卷后的研究指令

- 唯一持久化工作区为本 GitHub 仓库。第十七卷分支为 research/20261219-tails。检查所有分支、PR、提交父链、标签、Releases、历史压缩档及验证记录。未合并时从最新可复核提交续建独立分支，向 main 提累计 PR，保留原始材料和完整历史，不擅自合并。
- 先读[下一轮](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。配置 Lean 与 Python 后在仓库根运行 python -B research/tails-20261219/replay17.py --previous。每轮更新九项入口、中文 ctexbook 论文、推导、可复算源码和实测输出。
- 并行推进独立审查、多分量无穷几何及无预设曲线的一般证明。[G237](research/tails-20261219/end17.md) 是有前提的亏格下界，限中间正规化对目标次数至少六、取复合次数较高的坐标。核验 G219、G227、G234、G236 的共同输入及严格正性，遇到反证恢复受影响记录。区分固定亏格下各自的粗行号、完整分配号与交图编号。
- 优先精确计算。明确已证明的子命题、条件结论、待验证草案及错误路径。禁止占位证明及自设未证公理。不得把有限枚举、低阶展开或未独立复核的结果称为一般证明。一般情形完整证明或真实多项式反例均需独立核验。

## 第十六卷后的研究指令

- 本 GitHub 仓库为唯一持久化工作区。开卷检查所有分支、提交父链、PR、标签、Releases、历史压缩档和验证记录。第十六卷分支为 research/20261219-pencils。若未合并，从最新可复核提交另开独立分支，保留全部历史，向 main 建累计 PR，未经另外授权不合并。
- 先读[下一轮起点](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)及[失败记录](research/FAILED_APPROACHES.md)。在仓库根执行 python -B research/pencils-20261219/replay16.py --previous。每轮更新九项入口、中文 ctexbook、逐项证明、源码及实测日志。
- 平行推进独立审查、非固有值集与多分量几何、无预设曲线的一般路线。[G215](research/pencils-20261219/end16.md) 的亏格五表为空依赖前卷和本卷的条件论证。先审四行的收缩、极阶与有限块，若推翻某项，恢复依赖分配。亏格五用 G139b 行号，亏格六用 Q216 新行号，并记全分拆和分组。
- Q210d–l、Q213x–y、Q216、Q217 均不作为 G215 的输入。禁止把支集初值、有限域搜索或有限次数检查当作一般证明。先在特征零证明次数界，再说明各秩怎样提升。逐项复核 Lean 的实际公理依赖，禁止证明占位及自设公理。只有一般证明或真实二维多项式反例经严格独立复核后，才能宣布解决。

## 第十五卷后的研究指令

- 唯一持久化工作区为本 GitHub 仓库。先查看所有分支、提交、PR、标签、Release、历史压缩包和校验记录。第十五卷在 research/20261215-forks。若未合并，沿最新可复核提交另开分支，不要只从 main 重做。保留旧成果及提交历史，未另获授权不合并。
- 先读[下一轮任务](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。从仓库根重放 python -B research/forks-20261215/replay15.py --previous。另按验证记录核对 direct15.py。每轮保存推导、精确源码和日志，更新九项入口及中文 ctexbook，提交到独立分支并创建 PR。
- 按第十卷 G139b 固定行号和两个完整极阶分拆复核 [G208](research/forks-20261215/end15.md)。在该限定范围内仅余四条单片。优先检查 G204 的节点权、中心重合和隐含除法，以及 G207 三截面和六次域的秩提升。若某步被推翻，恢复依赖它的分配。不同卷的同号行不一定相同。
- 平行进行独立审查、非固有值集与多分量研究、不限曲线的一般研究。严格区分有前提的手证、待审推导、程序检验和形式化命题。Q203、Q205 及 Q207h 不参与余表扣除。特别勿把某尺度的最高项丢失当作一般次数上界。核查 Lean 的实际公理依赖，禁用证明占位和自设公理。仅一般证明或真实二维反例经严格独立复核后可称解决。

## 第十四卷后的研究指令

- 仅从该 GitHub 仓库恢复，先检查全分支、提交链、PR、标签、Release 和旧材料校验。已提交的卷可能仍在开放 PR 内。第十四卷在 research/20261215-triples，沿最新可复核提交另开独立分支。保留原始材料、历史和旧 PR，不自行合并。
- 并行推进[下一轮任务](research/NEXT_TASK.md)，按[状态](research/STATUS.md)、[依赖图](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)接续。先重放 replay14.py --previous，另核 pairs14.py。每轮更新九项入口、中文 ctexbook、证明和可重放源码与日志。
- 采用 G139b 行号和完整极阶重建 [G202](research/triples-20261215/end14.md)。当前六行八条，Q200、Q201 及其后续差商均待审，不据此扣除。若推翻某个排除，立即恢复依赖它的数据。
- 复核 G198 应区分核心与尾、极阶与重数、收缩分组与光滑图的局部次数。一般路线的 G196 仍从 G150 出发。勿把纯奇支推广至任意初值，勿将有限秩验证当作一般证明。核查每个 Lean 声明依赖，禁用占位和自设公理。仅一般性完整证明或真实二维反例经严格独立复核后可称解决。

## 第十三卷后的研究指令

- 只从本仓库恢复。先查远程分支、开放 PR、标签和 Release，沿最新可复核的提交父链另建独立分支。合并须有用户另外明确授权。保留原有历史、旧卷、材料与失败记录。最新起点见[任务](research/NEXT_TASK.md)、[状态](research/STATUS.md)、[验证](research/VERIFICATION.md)。
- 并行进行独立审查、多分量及非固有值集研究、无预设曲线的一般研究。每轮更新九项入口、数学推导、精确源码及日志、中文 ctexbook 论文，创建独立 PR。未经独立复核的推导要标为草案。
- 用第十卷 G139b 的固定行号及完整极阶从头还原 [G193](research/nodes-20261215/end13.md) 的二十条。第 16 行双片 $(2,6)$ 仍在。先审 [Q192](research/nodes-20261215/residual13.md) 的全部中心重数，再审[近似平方](research/nodes-20261215/approx13.md)。第 37 行的四组必要轴数据不能当作四条新片分配。
- 双片区分临界根所在的源正规化、解消图上的接点及整除子拉回。三片须使用 G178a 只粘常数项的中央环。一般路线须核对 G150 的初值，G183 的总次数界仅属纯奇分支，[Q191](research/nodes-20261215/seed13.md) 暂未计入结论。
- 程序范围、手证前提、Lean 引理分别报告。核查实际公理依赖，禁用证明占位或自设公理。候选反例须恢复真实二维多项式对，严验行列式为非零常数与不可逆性。未覆盖一般情形并通过独立复核前，不能宣布解决。

## 第十二卷后的研究指令

- 从 GitHub 实际分支和开放 PR 的提交父链接续，先对照[当前状态](research/STATUS.md)、[下一轮](research/NEXT_TASK.md)及[复算说明](research/VERIFICATION.md)。逐轮使用独立分支，保留旧卷、压缩档及基线，向 main 提累计 PR，未经明确指示不合并。不可依赖工作站的临时文件或旧聊天。
- 继续并行做独立复核、非固有值集与多分量研究、无固定曲线的一般理论。维护九个入口、推导、精确计算源码、输出和中文 ctexbook。检查每条 Lean 声明的实际公理依赖。候选反例须恢复原多项式，独立检验其常数非零行列式和非可逆性。
- 亏格五沿用第十卷 G139b 的粗表行号。先从原始极阶重建片分配，按 [G179b](research/contact-20261215/final12.md) 逐项核对。单片被否定不能连带删除同一行的双片。特别保留第 53 行双片。横向指数不同时按 G178 先做换底再用判别式。第 112 行的分裂图数与中央支数不同。
- 在吹起、换底和取商时分别记录目标点、有限正规化接点、解消后接点。重算每条轴在各紧化上的局部正规化商长度。第二次吹起的正则性只要求相应系数值消失，额外导数条件须另证。
- [G164](research/contact-20261215/free12.md) 和 [G167](research/contact-20261215/eta12.md) 的赋值界只在 G150 的标定和初值下使用。区分恒等消元、赋值误差、有限枚举与依赖前卷的条件结论，未完成一般独立复核以前不得宣布解决。

## 第十一卷后的研究指令

- 只从 GitHub 仓库的实际分支、开放 PR、提交父链、标签及 Releases 判断进度。保留原档、旧卷、源代码和失败记录。以最新可复核提交为父另起分支，建立指向 main 的累计 PR，未经明确指示不合并。开卷先读[下一轮起点](research/NEXT_TASK.md)及[依赖表](research/PROOF_DEPENDENCIES.md)。
- 每轮并行复核、推进多分量并探索无次数界的一般路线。交付中文 ctexbook、推导、可复算代码、输出和九个入口。标明条件、手证、程序覆盖和未解决问题。禁止以形式化占位、未证公理、文献摘要或有限计算充当完整证明。
- 做 [G157](research/abel-20261215/loop11.md) 时分别保留节点指数、两端阶及首层幂。奇数指数下的反对称式含二次项。比较临界方向必须同时比较目标共轭和源正规化的点。不同真轴不保证在极小解消上仍接在同点。
- 做 [G159](research/abel-20261215/nef11.md) 时先辨别中央曲线是否平面。换根轨道长度、临界值轨道长度和横向指数是三个数。数值拉回为整不保证局部主理想。核对算术亏格应保留例外系数和非约化结构。
- [G154](research/abel-20261215/bridge11.md) 把 A42 的旧参数 $j$ 换成 $n-1$，别与 G146 的轴参数四混用。固定 [G150](research/seven-20261215/lift10.md) 全部初值，额外初值须先证明。先验 [G154c](research/abel-20261215/power11.md) 原行组合，再算新消元。不要靠另一台机器或聊天记录中的临时消元文件续算。若得到候选，必须重建实际两个多项式并独立核对常数行列式和非固有路径。

## 第十卷后的研究指令

- 每轮从 GitHub 查询实际仓库头、全部研究分支与开放 PR、父链、标签及 Releases。以最新可复核提交为唯一续研起点，保留旧卷、归档、失败记录和基线。独立分支提交新卷源码、日志和入口更新，向 main 建立累计 PR，未经用户指示不合并。
- 先读 [G139](research/seven-20261215/fifth10.md) 及 [依赖表](research/PROOF_DEPENDENCIES.md)。固定中间域对目标的次数、两方向次数比和投影。区分一般紧纤维、特殊纤维与去掉穿孔的开纤维。亏格下界不是无界情形的排除。
- G137 的唯一点在有限正规化上。解消时逐个重算接点，切勿假定所有轴在极小解消上仍同点。横向一次的漏片不自动属于真分歧轴。每次改变紧化重新求横向重数、体积形式极阶和例外修正。
- 单轴路线先核查 (140) 和 (141) 的截断端点。检查局部伸缩、换根作用、投影方向、负幂消失、接触阶和有限点导数。光滑的轴可以映成有尖点的曲线。G144 是条件构造，不能用它代替实际反例。
- 每轮并行复审旧稿、推进多分量和独立一般理论。精确证书要标出域、主元、共轭与适用的几何输入。Lean 逐声明核对公理依赖。不得将有限计算、未证假设或局部验证替代完整证明。
- 优先读 [G148](research/seven-20261215/reverse10.md)、[G149](research/seven-20261215/completed10.md)、[G150](research/seven-20261215/lift10.md)、[G151b](research/seven-20261215/ranks10.md)、[G152](research/seven-20261215/abel10.md)。逆向构造可独立检验。初值以显式相除为准，不要把文献第三条件的额外项、单轴的几何前提或最小次数分类当成一般等价关系。对任一候选必须重建实际的两个多项式并另行独立核对常数行列式和无界路径。

## 第九卷后的复核要求

- 仍以 GitHub 实际分支、提交祖先和开放 PR 确认续研起点。旧卷、归档和失败记录原样保留。每轮在最新可复核提交上另开分支，更新中文论文、源码、原始输出及九份入口文档，建立指向 main 的累计 PR，不自行合并。
- [G132](research/fibers-20261215/remaining9.md) 是条件汇总。每次引用须附相对目标次数、较高次数坐标、互素次数比及所用投影。一般中间域不能当成原源，真正分歧轴不能替代完整非固有值集。分清解析支、正规化上的点和解消后的接点。
- 每次用加权边界先证一般约化，分开有限、轴臂、节点和多支点的例外贡献。与桥交数为零并不表示桥系数为零。先核矩阵维数和正负指数，再用行列式。光滑的中间面仍可有像支奇性和局部余项。每项排除都须指明失效后恢复哪些候选。
- 先核对当前常规入口、独立行组合和 Lean 输出。良约化要列出消去的主元、特征零中的次数界及非零子式的提升方向。有限证书只保证对应等式。保持人工几何推导、形式化引理和待验证猜想分栏记录。
- 每轮平行安排质疑既有证明、扩展多分量分歧和独立一般路线。优先修补发现的问题，禁止以未经证明的假设或证明占位填补结论。六组数值全部失效也仍需独立处理无界亏格。

## 第八卷后的复核要求

- 本仓库是唯一持久研究记录。接续前核实实际分支头、PR、祖先、标签和 Releases。新卷用独立分支和未合并 PR，继续保留所有旧稿。以本轮命题依赖表和原始验证日志为准，注明手证、条件输入、有限计算、形式化覆盖范围与未解决问题。
- 在 G71a–G116b 中分别记录中间域对目标的次数 $m$、原源到中间域的次数、横纵坐标、消项及互素比 $q/p$。一般紧纤维的亏格随固定坐标而定。若交换投影后比值成为整数，要重新消项并说明保持了哪些极阶。不可把某一方向的亏格下界用作次数上界。
- 复查 G105、G113 时先证中央纤维约化、分量数、正规化亏格、作用及节点，再计算严格变换。分别标明有限解消和无穷解消，使用整条边界的交矩阵与有理拉回。每次收缩核对无穷支所在的点、阶数、典范系数和完整曲线。使用线性系时先排除所需的固定分量。
- 复算有限域结论先核对赋值提升方向、退化轴和列含义。先跑日常入口，再按硬件选择单独的大矩阵。秩、核中指定坐标、检查和及可验行组合分别记录。形式化声明逐项输出依赖，不能用局部数值复算代替几何证明。

## 第七卷后的复核要求

- 每轮先比对默认分支、全部研究 PR 及远端引用，以提交祖先关系选取最新可复核工作。保留原有基线、旧文稿及失败证书，新分支交付并保持 PR 未合并。文稿和程序统一使用 UTF-8、LF，逐卷记录版本和复算命令。
- 中间域次数相对目标计。复核 G65–68 时明确取何种底圈方向、经线序、右作用、框架、填充斜率。交叉形式先验证有限性、光滑性、紧核及挠子群。若上游几何输入失效，要保留只依赖整数表或显式辫的条件计算。
- 一元方程的矩阵证书区分系数重建、子式复算和数域提升。记录有理分支、单项式半群、每次取逆及精确运算的界。大矩阵与日常复算分开。赋值约化写明所取嵌入和归一，不能把约化后的零系数当成特征零恒等式。
- 移动穿孔前核对共同生成系和管的统一分离。域自同构只传递已代数化的覆盖及正规化参数关联，不对接入路径逐点作域自同构。不得把指定表的计数扩为任意非固有值集的结论。

## 第六卷之后的核查约定

- 用实际提交祖先关系确定接续稿。区分完整手证、依赖前卷的推导、有限参数的精确证书、形式化引理和仍未覆盖的情形。较早版本的失败与已修正证据并存，优先查本轮依赖表。
- 中间域的次数以目标为基域。单值分块只数整个移动块，原正规化的边界还要计横向指数一。接点按正规化的不同参数计，接点的参数次数可以为一。
- 用 A28–44 时写明总次数是否已约化、两坐标顺序、坐标图重叠区域及非零系数。一个参数值可能有两种不共轭的最高根。对矩阵取模时记录分母可逆性、列的精确集合、提升到特征零的理由和证书包含的目标单项式。不得把一次秩亏解释为存在复数解。
- 续研论文从版本目录中的 Markdown 稿生成，保留对应的转换程序、ctexbook 主文档、PDF 和可复算输出。更新数值脚本后要用同一版重跑总入口。

## 第五卷之后的复核约定

- 用旧卷时保留原始文本。第四卷 A16 有重复算例，采用第五卷 A20 的更正，簇外和为 $416/51$。论文和复算日志绑定到同一目录，复算时用 Python 的 -B 参数，禁止关闭断言。
- 对每个新结论列出最弱的已用输入。G39 的单侧情况只取 G35a 的曲线估计，勿误引商中心手证。比较高度先写明局部参数或统一按 $1/x$ 的阶。分别追踪辅助有限映射次数、原 Keller 次数与正规化边界的横向指数。
- 检验坐标变换时记录是源解析右等价、有限次形式截断、全局多项式自同构还是分歧换底。A24 的解析流不提供全局多项式变换。A26 的充分条件不成立时必须保留已知可逆例作对照。
- 将指定表的计数与经线生成、整体拼合分开审查。复算新脚本后，确认日志中的运行清单和源码一致，并检查编译 PDF 的警告及链接。

## 第四卷之后的核查约定

- 使用最近一份研究稿的提交和本仓库内的证据接续，先比对远端分支、PR、标签及 Releases。长期目标只在一般证明或真实二维反例完成独立严格复核后才达成。以局部构造、条件排除、程序通过或一轮交付为阶段记录。
- 区分根簇绕行、额外指定的循环作用与全局置换群。审查 A14–A17 时检查全部较早下标、每点返回周期、移动积分圈的标记、在穿孔底可逆的检验基以及下降前后的变量。程序只返一棵树，给局部次数界须控制全部允许路径。
- 研究全局交数时分别标明一般经线的移动支撑和包括横向指数一的漏片标签。指定比较高度集、紧化边界、横坐标及所有影响交数的重数。消失环的几何交点逐个计数。禁止仅据同调生成宣称基本群生成。
- 每次改动诊断或复算程序后更新对应版本目录中的证书。保留旧版失败证据。文稿完成后按实际版本逐个核对新增引理与输入，维护论文、记录和复算说明。

## 跨卷交接

- 未合并稿可能以前一个 PR 的头提交为父。启动时先用提交祖先关系识别最新完整稿，分别比较相对默认分支和相对上轮研究头的差异。不要重复应用已在历史中的补丁。不要将未合并的研究稿视为默认分支。
- 前卷编号和原始证书按版本目录保留。新卷修订旧结论时，在状态表中说明哪个量词或依赖发生了变化，并保留原证据。程序能复算的条件与需要手证的几何、级数或拓扑步骤分别记录。
- 切片研究中分别标明光滑统一化上的交数、正规化曲面的局部次数、全局几何次数。传递分裂树标号前，检查根是否已按共同前缀平移、极点阶是否精确、零子簇与非零轨道是否都已考虑。

## 持续研究约定

- 以本 GitHub 仓库为唯一长期工作区。启动时读取远端默认分支、未合并的研究 PR、标签和 Releases，确认最近一次可复核提交。未合并稿与主分支结论分开记录。无需上传续研包或读取历史对话。
- 先读 research/STATUS.md、research/NEXT_TASK.md 和 research/PROOF_DEPENDENCIES.md，查看相应原稿、失败记录及证书。下面的首轮任务作为历史起点，当前优先级见 NEXT_TASK。
- 三路并行。A 独立复核量词、依赖和反例，B 研究无穷远、Newton 多边形、分歧及多分量单值，C 尝试不指定曲线的一般归约。每路一次集中于一个精确命题，交叉复核后再写入结论。
- 使用精确算术、区间证书和可用的形式化工具。保留程序入口、版本、输出和失败边界。Lean 检查声明的公理依赖，不能用 sorry、admit 或新增未证公理填补证明。对假设的应用、有限算例、手写推理及内核验证逐项标注。
- 发现不成立的推论时写下首个错误、反例或修补及受影响的下游命题。没有证明一般反例必满足某前提时，不向一般二维猜想外推。

用中文记录推导。目标是寻找可独立复查的证明或反例。把前卷作为待审研究稿，不预设结论正确。开始时依次阅读 START.md、research/STATUS.md、baseline/README.md、baseline/chapters.tsv。优先接续上次未解决的具体问题。若本次任务另有指定，按本次任务执行。

## 复算与原稿

- baseline/ 保存交付时的原稿、校验清单及前卷。修订、反例搜索、临时展开的旧卷与新证书分别写到 research/ 下的独立目录中。保留原始证据和失败记录。
- 初次运行或校验程序发生变化时，在项目根目录运行 python3 -B baseline/verify_project.py。Windows 可用 py -3.12 -B baseline/verify_project.py。不要使用 -O 或 PYTHONOPTIMIZE。检查脚本退出状态。脚本只核验指定的计算命题。
- 如论证依赖前卷的辫证书，另运行 python3 -B baseline/verify_project.py --rebuild-braids。脚本会自动按层提取依赖。若某一步无法运行，记录报错和未核验范围，并继续其余独立工作。
- 每次只认领一个明确的核心命题。为它列出量词、假设、结论、依赖及可证伪条件。区分文献定理、手写证明、程序证书、数值线索、未证命题及已否定陈述。引用文献写明定理号、页码或段落与原文链接，并核对假设。

## 首轮任务和后续路线

1. 首先独立审查 baseline/JC-plane-scale.md 的比较引理。重点检查换参后首项的代数性与超越性、极点判别、韦达乘积的适用条件，特别区分 β≥1 与 0<β<1 时的零标号。逐条标明成立理由或最早缺口，并尝试构造反例。再检查 JC-plane-blocks.md 中严格不等式的传递。
2. 若第一条路线成立，优先推进多条横坐标六次、接近阶七的伴随分量同时存在的情形。先从两条伴随分量开始。核对前卷配对经线的证明在哪一步用到了唯一性，研究第三个穿孔对弧的输送与经线支撑的影响。不能直接把唯一匹配判据逐对套用。
3. 可独立研究高次分量或摆脱固定曲线 B 的假设。核查第六章小次数结论时，把外部候选表的完备性和本项目的推导分开。第六章第二节用到附录 C。检查两种正权证明是否真的相互独立。
4. 任何仅在 B 属于非固有值集时成立的结论都要保留该前提。不存在一般归约证明时，不得据此宣布二维雅可比猜想成立。数值样本、程序成功、未搜索到反例均不足以确认一般命题。

## 每轮交付

把中文推导、可运行源码、证书和日志写入 research/ 下的版本目录，随轮次更新 ctexbook 论文和源文件。维持根目录 AGENTS.md、README.md 和 research/ 中的 STATUS、PROGRESS、OPEN_PROBLEMS、PROOF_DEPENDENCIES、VERIFICATION、FAILED_APPROACHES、NEXT_TASK 七份 Markdown 记录。核对引用、校验清单及临时文件，不提交环境目录或隐私数据。

每轮在独立研究分支上提交，向本仓库默认分支创建 PR，核对提交、文件差异和 PR 状态。保留全部历史，不改写原卷，不擅自合并或另行发布。资源不足时先保存已证部分和运行状态，明确剩余最小问题。
