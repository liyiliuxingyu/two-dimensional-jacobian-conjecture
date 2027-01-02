# Two-Dimensional Jacobian Conjecture

## 第一百一十四卷 · 雅可比逐层延拓与终止问题

**二维雅可比猜想仍未解决。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 新增 G7728–G7807、[中文论文](research/resonance-20270102/book.pdf)、[ctexbook 源文件](research/resonance-20270102/book.tex)和[默认重放记录](research/resonance-20270102/replay.log)。

- [G7736](research/resonance-20270102/nogap114.md) 证明旧层产生的非齐次右端自动满足雅可比的兼容关系。[G7804](research/resonance-20270102/residuesfree114.md)、[G7805](research/resonance-20270102/futuremethodopen114.md) 在正参数首式与特征零下把第一图全部形式解归结为两条形式级数、一个常数与 $u+v-1$ 个标量。终止性仍待判别。
- [G7782](research/resonance-20270102/targetcondition114.md) 用十一层约束排除 $(u,v)=(19,12)$ 的特定三图输入。[G7784](research/resonance-20270102/conditionk3114.md) 合并前两组排除，在 [G7408](research/mixed-primitives-20270102/mixedinput110.md) 的多首根、模数三及局部取等的普通矩形条件且短边九时，剩余参数 $a_0\ge3$。
- [G7791](research/resonance-20270102/partialjac114.md) 与 [G7795](research/resonance-20270102/secondtarget114.md) 在各自的非退化输入下给出同一雅可比对的正则性传递。一般混合根、多个匹配分量及独立路线仍开放。

## 第一百一十三卷 · 三图六层与雅可比线性化

**二维雅可比猜想仍未解决。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 新增 G7648–G7727、[中文论文](research/six-layers-20270102/book.pdf)、[ctexbook 源文件](research/six-layers-20270102/book.tex)和[默认重放记录](research/six-layers-20270102/replay.log)。

- 在 [G7408](research/mixed-primitives-20270102/mixedinput110.md) 的多个纵首根、模数三且局部取等的普通矩形假设下，[G7700](research/six-layers-20270102/geometryresult113.md) 排除短边九的 $(u,v)=(11,7)$。连同 [G7526](research/quadratic-edge-20270102/specialexclude111.md)，尚存的整数参数为 $a_0\ge2$。第一组为 $(19,12)$。
- [G7659](research/six-layers-20270102/allclasses113.md) 将归一首式写为一张[九十九点表](research/six-layers-20270102/points99.tsv)。[G7697](research/six-layers-20270102/impossible113.md) 的三图不相容命题只需六层方程。[G7709](research/six-layers-20270102/exactcorrection113.md) 给两种精确复算之间的一次行变换。
- [G7719](research/six-layers-20270102/kernelbasis113.md) 对任意正参数的低层求出雅可比线性算子的核，[G7722](research/six-layers-20270102/omitfirst113.md) 给出单一可解条件及可统一删除的行。高次非线性限制与一般几何情形仍待继续。

## 第一百一十二卷 · 首边的良约化与根配置

**二维雅可比猜想仍未解决。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 新增 G7568–G7647、[中文论文](research/edge-reduction-20270102/book.pdf)、[ctexbook 源文件](research/edge-reduction-20270102/book.tex)与[重放记录](research/edge-reduction-20270102/replay.log)。

- [G7587](research/edge-reduction-20270102/algebraicexit112.md) 给出一类一元首边的良约化证明，[G7582](research/edge-reduction-20270102/totaldegree112.md) 反驳删去原点条件的过强版本。[G7605](research/edge-reduction-20270102/singlefour112.md) 结合[模 37 的乘子表](research/edge-reduction-20270102/multipliers37.tsv)，在复数域排除四次与三次的特定间隙和六行条件。几何应用 [G7606](research/edge-reduction-20270102/conditionalfour112.md) 仅涉及一高一低、短边十二且 $(u,v)=(4,3)$。
- [G7618](research/edge-reduction-20270102/twobytwo112.md) 将六阶行列式化到二阶，[G7620](research/edge-reduction-20270102/squarecompat112.md) 恢复平方关系，[G7623](research/edge-reduction-20270102/residualfree112.md) 保留可能导致除零的分支。[G7635](research/edge-reduction-20270102/freescale112.md) 在正参数下用加权幂和计算首式数目。$(11,7)$ 有九十九类，[G7644](research/edge-reduction-20270102/weightend112.md) 给出一种归一后的四百九十五维商环。
- [独立核乘](research/edge-reduction-20270102/products112.py)只需 Python 标准库。默认重放包括四份精确脚本和 52 条 Lean 局部定理。几何推导与一般计数仍需独立复核。详见 [现状](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md) 和 [下一步](research/NEXT_TASK.md)。

## 第一百一十一卷 · 共轭首式与第二次修正

**二维雅可比猜想仍未解决。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 追加 G7488–G7567、[中文论文](research/quadratic-edge-20270102/book.pdf)、[ctexbook 源文件](research/quadratic-edge-20270102/book.tex)和[默认重放记录](research/quadratic-edge-20270102/replay.log)。手写的几何输入仍待独立复核。

- [G7525](research/quadratic-edge-20270102/firstblock111.md) 在两个多项式环中排除一组次数三、二的候选。[G7526](research/quadratic-edge-20270102/specialexclude111.md) 应用到 [G7437](research/mixed-primitives-20270102/mixedresult110.md) 的短边九情形时，还要求 $(u,v)=(3,2)$。四个[整数证书](research/quadratic-edge-20270102/edgecert.tsv)把首式限定为一对共轭值。[G7517](research/quadratic-edge-20270102/consistency111.md) 和 [G7538](research/quadratic-edge-20270102/minors111.md) 在不同坐标中分别给出矛盾。
- [G7566](research/quadratic-edge-20270102/conditionalgeneral111.md) 给出一高一低、$u=k,v=k-1$ 的六阶必要条件。行列式权为 $6k$。[G7565](research/quadratic-edge-20270102/sixcheck111.md) 对 $k=3$ 的两个归一首式分别得到模十九的九和八。更大 $k$ 尚待联立首式方程。
- 本卷四份 Python 脚本与 49 条 Lean 局部定理的记录见 [验证](research/VERIFICATION.md)。研究入口见 [现状](research/STATUS.md)、[依赖](research/PROOF_DEPENDENCIES.md) 和 [下一步](research/NEXT_TASK.md)。

## 第一百一十卷 · 混合根集与三张坐标图

**二维雅可比猜想仍未解决。** [中文论文](research/mixed-primitives-20270102/book.pdf) · [ctexbook](research/mixed-primitives-20270102/book.tex) · [验证](research/VERIFICATION.md) · [续研入口](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

[G7437](research/mixed-primitives-20270102/mixedresult110.md) 在 [G7408](research/mixed-primitives-20270102/mixedinput110.md) 的普通矩形有多个不同纵首根、每个高重根均在模数三取等的条件下，将短边九的可能性压到一高一低。四高一低由 [G7434](research/mixed-primitives-20270102/degreeeight110.md) 和 [G7435](research/mixed-primitives-20270102/extraquartic110.md) 的整数恒等式排除。[G7443](research/mixed-primitives-20270102/exactatlow110.md) 另用各低重末组的有限留数，得到所有正整数特征的正则性。

对一高一低及 $B=3k$，[G7455](research/mixed-primitives-20270102/lowchart110.md)、[G7472](research/mixed-primitives-20270102/targetpoly110.md) 把两个目标写入三张多项式坐标图。新参数的次数固定为 $3k-1,3k-4$。[G7484](research/mixed-primitives-20270102/singularchart110.md) 给出反向换元的显式基，最小参数下两个空间为十九维和十维。[G7473](research/mixed-primitives-20270102/thirdjac110.md) 的非线性方程仍未解决。几何推导仍需独立复核。

## 第一百零九卷 · 相邻原函数与多根插值

**二维雅可比猜想仍未解决。** [中文论文](research/root-jets-20270102/book.pdf) · [ctexbook](research/root-jets-20270102/book.tex) · [验证](research/VERIFICATION.md) · [续研起点](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

本卷给出一项有条件的排除论证。若普通矩形中至少有两个不同纵首根且均为高重根，则不可能每处都在模数三达到局部下界。由 [G7404](research/root-jets-20270102/costbound109.md)、[G7405](research/root-jets-20270102/consistency109.md)，在这些前提下至少一处应有 $L_c\ge B_0+2$。手写的几何归约仍待独立复核。

[G7373](research/root-jets-20270102/rationaldata109.md) 至 [G7377](research/root-jets-20270102/totalderivative109.md) 从相邻两项反演原像得到 $kD\le2D+2$。剩余三根、四根和六根分别见 [G7365](research/root-jets-20270102/cubicconclusion109.md)、[G7345](research/root-jets-20270102/smallestquartic109.md)、[G7403](research/root-jets-20270102/rotationsix109.md)。可直接核对 [三根整数恒等式](research/root-jets-20270102/CubicObstruction.lean) 和 [六根整数乘子表](research/root-jets-20270102/certificate49.tsv)。低重根、多个正中心以及更大的局部贡献需要继续研究。

## 第一百零八卷 · 高重根的分裂与分歧差

**二维雅可比猜想仍未解决。** [中文论文](research/local-quotients-20270102/book.pdf) · [ctexbook 源码](research/local-quotients-20270102/book.tex) · [验证](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

在沿用矩形归约和末组条件时，[G7276](research/local-quotients-20270102/divisibilityexit108.md) 推得每个高重根的局部贡献严格超过 $B_0$。两个不同高重根还要求 $\delta\ge3$，见 [G7285](research/local-quotients-20270102/highthree108.md)。[G7294](research/local-quotients-20270102/sumdrops108.md) 给出按各次分裂直接复算这个局部贡献的等式。

在所有高重根都以模数三取等、至少两根且无低重根的子族，[G7314](research/local-quotients-20270102/highratio108.md) 把短边限为 $9,12,15,18$。[G7321](research/local-quotients-20270102/gapcertificate108.md) 在五根和六根的两个最小情形用满秩矩阵得到矛盾，[G7323](research/local-quotients-20270102/quarticdet108.md) 在四根情形留下偶四次式。仍需处理更多根、其他分裂及一般情形。

## 第一百零七卷 · 缩小圆盘与分歧差

**二维雅可比猜想仍未解决。** [中文论文](research/balanced-disks-20270101/book.pdf) · [ctexbook 源码](research/balanced-disks-20270101/book.tex) · [研究状态](research/STATUS.md) · [验证记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

对 [G247](research/rulings-20261219/rectangle18.md) 的假想普通矩形，$B_0=B/g_0$，$R$ 为纵首系数 $a(x)$ 的不同有限根数。下面结论是本卷的手写推导，曲面与赋值部分待独立复核。

- [G7172](research/balanced-disks-20270101/normalizeddefect107.md) 得 $\delta=(H-J-G_*+2g_0)/(2g_0)\in\mathbb Z_{\ge0}$。[G7217](research/balanced-disks-20270101/graphformula107.md) 另将它写成循环覆盖的亏格和与展开图的回路秩。
- [G7229](research/balanced-disks-20270101/heavier107.md) 得 $B_0\ge3$。[G7237](research/balanced-disks-20270101/smalllast107.md)、[G7242](research/balanced-disks-20270101/additive107.md) 推出 $\delta\le1$ 时必须有 $B_0\ge4$ 且 $R\le2$，若 $R\ge3$ 则 $\delta\ge R-1$。
- [G7183](research/balanced-disks-20270101/firstlevel107.md) 将全部缩盘有界多项式的存在性降到第一层。[G7246](research/balanced-disks-20270101/gluingclass107.md) 给出一个 $\delta$ 维空间中的线丛障碍。[G7201](research/balanced-disks-20270101/genusone107.md) 与 [G7203](research/balanced-disks-20270101/exactsplit107.md) 在 $\delta=1$、全部正组 $Z=1$ 且 $N\ge s$ 时，从原盘构造亏格一的辅助铅笔。

四份精确计算和 66 条 Lean 局部定理保留在[核验目录](research/balanced-disks-20270101/verify.py)。这些结果既没有排除全部剩余参数，也没有构造真实反例。

## 第一百零六卷 · 分歧取等与有理铅笔

**二维雅可比猜想仍未解决。** [中文论文](research/graded-sections-20270101/book.pdf) · [ctexbook 源码](research/graded-sections-20270101/book.tex) · [研究状态](research/STATUS.md) · [验证记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- **普通矩形的条件性结论**　[G7151](research/graded-sections-20270101/universalpencil106.md) 从 [G7061](research/paired-branches-20270101/indexdefects105.md) 的分歧取等 $\Delta=0$ 构造一支有理铅笔。[G7164](research/graded-sections-20270101/everyroot106.md) 由原线交数推得此时纵首系数至多有两个不同根。若有至少三个，有限分歧下界相应提高。
- **多条中心轨道**　[G7161](research/graded-sections-20270101/twoprimitive106.md) 在同一等号前提下，推得归一质量和归一分子互素的正中心轨道至多两条。[G7136](research/graded-sections-20270101/zerodifference106.md) 在有长点且归一分子全为一时从辅助平面的二形式另作核查。
- **一般局部判据**　[G7140](research/graded-sections-20270101/nonintegral106.md)、[G7141](research/graded-sections-20270101/integersector106.md) 在正宽度且尚未到达终点的分裂处给留数与根方向限制，不要求分歧取等。

四份精确脚本和 61 条 Lean 局部定理已重放。整个几何论证仍待独立复核，单根位置、双根位置以及分歧差为正的情形仍未排除。

## 第一百零五卷 · 末组插值与一般纤维

**二维雅可比猜想仍未解决。** [中文论文](research/paired-branches-20270101/book.pdf) · [ctexbook 源码](research/paired-branches-20270101/book.tex) · [研究状态](research/STATUS.md) · [复算记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- **一般矩形**　[G7053](research/paired-branches-20270101/extension105.md) 推导 $0\le t<u$ 时，给一般 $F$ 纤维规定逐点取整的极阶上界，可将全部允许函数唯一延拓为受控全局多项式。[G7054](research/paired-branches-20270101/symmetrichilbert105.md) 比较两个目标次序的线性系。
- **多组共同约束**　[G7043](research/paired-branches-20270101/globallattice105.md) 的局部格指标与 [G7059](research/paired-branches-20270101/jumpindex105.md) 的首项计数相消，[G7061](research/paired-branches-20270101/indexdefects105.md) 得到有限分歧下界。[G7086](research/paired-branches-20270101/rationalpencil105.md) 在取等和逐轨单位条件下给出一族亏格零的辅助曲线。
- **仿射对称**　[G7031](research/paired-branches-20270101/thirdconclusion105.md) 推得有实际仿射对称的不可逆候选归约后须 $B\ge2e+5$。大中心并列、近根与三阶分别处理。

四份精确脚本与 50 条局部 Lean 定理已复算，包含 [允许重复标签的严格选择证明](research/paired-branches-20270101/ContactChoice.lean)。全部几何推导仍待独立复核。

## 第一百零四卷 · 共轭差与旋转短边

**二维雅可比猜想仍未解决。** [中文论文](research/conjugate-differences-20270101/book.pdf) · [ctexbook 源码](research/conjugate-differences-20270101/book.tex) · [研究状态](research/STATUS.md) · [复算记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- [G6943](research/conjugate-differences-20270101/finitecriterion104.md) 从逆根留数给出右因子次数整除条件的有限判据。此处用到 [G6931](research/conjugate-differences-20270101/periodicspace104.md) 引用的有理表示定理。
- [G6979](research/conjugate-differences-20270101/triplerange104.md) 比较一般纤维上的共轭差，在普通矩形 $B\le3(p+q)$ 时推得两种次序的亏格上界。[G6975](research/conjugate-differences-20270101/losscoefficient104.md) 保留范围以外的显式系数。
- [G6994](research/conjugate-differences-20270101/rotationplusfour104.md) 在一般直线上有阶 $e>1$ 的仿射对称时，将不可逆矩形的必要条件推至 $B\ge2e+4$。等号还有 [G7006](research/conjugate-differences-20270101/largefour104.md)、[G7007](research/conjugate-differences-20270101/splitfour104.md) 及阶三问题。

四份精确脚本与 55 条局部 Lean 定理已复算。几何推导仍待独立复核。

## 第一百零三卷 · 简单方向与相对迹

**二维雅可比猜想仍未解决。** [中文论文](research/simple-directions-20270101/book.pdf) · [ctexbook 源码](research/simple-directions-20270101/book.tex) · [当前状态](research/STATUS.md) · [复算记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- [G6906](research/simple-directions-20270101/firstgone103.md) 在一般直线的仿射对称阶为 $e>1$ 时，手写推导把不可逆矩形候选的短边下界提升到 $B\ge2e+3$。推导包括 [G6888](research/simple-directions-20270101/resonant103.md) 的二十一阶并列权。
- [G6910](research/simple-directions-20270101/leadingtrace103.md) 对一般 Keller 对 $(F,G)$ 给出独立的相对迹约束。若 $N=\deg_y F$ 不整除 $M=\deg_y G$，则 $\mathbb C(x,F)$ 以上的任一真中间域在 $\mathbb C(x,y)$ 中的指数也不整除 $M$。
- [G6913](research/simple-directions-20270101/genusnecessary103.md)、[G6922](research/simple-directions-20270101/shortplus103.md) 和 [G6924](research/simple-directions-20270101/allsizes103.md) 把生成性用于两族一般纤维。短边 $B\le p+q+2$ 时给出无交叉超额的次数界。四份精确脚本和五十六条局部 Lean 定理均已复算，整体几何推导待复核。

## 第一百零二卷 · 旋转中心与短边下界

**二维雅可比猜想仍未解决。** [中文论文](research/rotating-centers-20270101/book.pdf) · [ctexbook 源码](research/rotating-centers-20270101/book.tex) · [研究状态](research/STATUS.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

若某目标在一般坐标直线上有阶 $e>1$ 的仿射对称，[G6847](research/rotating-centers-20270101/nextrotation102.md) 导出假想反例在保对称矩形归约后必须满足 $B\ge 2e+2$，其中两纵次数为 $pB,qB$，$p,q$ 互素。这部分为待独立审查的手证。[G6827](research/rotating-centers-20270101/abstractobstruction102.md) 给出不含 Jacobian 假设的多方向插值判据，[G6838](research/rotating-centers-20270101/borderexample102.md) 给出最高权取等时的反例。[G6790](research/rotating-centers-20270101/branchnotsmooth102.md) 与 [G6799](research/rotating-centers-20270101/roottwists102.md) 则从中心图线找出奇异像支和一批匹配端。

## 第一百零一卷 · 单临界点与中间域

**二维雅可比猜想仍未解决。** 对 $dv\wedge dz=dw\wedge dT$ 的复多项式对，若 $z$ 在一般 $T$ 的直线上作为 $w$ 的多项式只有一个不同的有限临界点，[G6741](research/quadratic-bases-20261231/directpair101.md) 给出显式逆。[G6743](research/quadratic-bases-20261231/coefficientroute101.md) 至 [G6745](research/quadratic-bases-20261231/integralshortcut101.md) 用系数递推和整闭性再作一次手证。它们共用积分消项，尚未覆盖多个不同临界点。

在全部补轴均真分歧的假想反例中，若有真中间域 $K\subsetneq I\subsetneq L$，[G6718](research/quadratic-bases-20261231/gapthree101.md) 给出 $B_L\ge3A_I-2B_I$。[G6740](research/quadratic-bases-20261231/onecritical101.md) 进一步限制底函数。[G6757](research/quadratic-bases-20261231/monodromyformula101.md) 区分两种正规闭包群的旋转奇偶条件。

[中文论文](research/quadratic-bases-20261231/book.pdf) · [ctexbook 源码](research/quadratic-bases-20261231/book.tex) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [复算](research/VERIFICATION.md) · [续研](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

## 第一百卷 · 补轴与中间域的底函数

**二维雅可比猜想仍未解决。** 在假想反例的多项式换底问题里，[G6632](research/vertical-centers-20261231/choicecount100.md) 数出可行的主部，[G6638](research/vertical-centers-20261231/ramtable100.md) 计算每条旧轴的分裂，[G6655](research/vertical-centers-20261231/passport100.md) 把恢复平面图的可能次数联系到多项式的临界分拆。

对 $K\subsetneq I\subsetneq J\subseteq L$，若下层底函数限制到上层一般纤维的次数为 $a>0$，[G6667](research/vertical-centers-20261231/gapbetween100.md) 给出 $B_J\ge B_I+a(A_I-B_I)$。一次情形由 [G6670](research/vertical-centers-20261231/reciprocalpower100.md) 归结为倒数幂扩张。若原平面全部补轴均有真分歧，[G6685](research/vertical-centers-20261231/nofields100.md) 的下界只约束真中间域。

[中文论文](research/vertical-centers-20261231/book.pdf) · [ctexbook 源码](research/vertical-centers-20261231/book.tex) · [依赖](research/PROOF_DEPENDENCIES.md) · [核验](research/VERIFICATION.md) · [续研](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

## 第九十九卷 · 双重原点与系数曲面

**二维雅可比猜想仍未解决。** [G6567](research/double-origin-20261231/poleequiv99.md) 将存在极阶二无分歧补轴的问题，联系到两种纵次数二的系数曲面及曲面 $Z^2=1-z^2u$ 上的函数对。这是允许更换多项式映射的存在性等价。

当双图开集的底函数 $z$ 有二阶边界极点时，[G6578](research/double-origin-20261231/constant99.md) 将过渡主部化为单项，[G6581](research/double-origin-20261231/cone99.md) 和 [G6592](research/double-origin-20261231/hyperplane99.md) 分别给出纵次数 $2m-2$。[G6597](research/double-origin-20261231/evenonly99.md)、[G6600](research/double-origin-20261231/evenrealize99.md) 研究偶数极阶的有限下降。[G6606](research/double-origin-20261231/blocklattice99.md) 列出该插值模型上方的全部中间域。几何推导待独立复核。

[中文论文](research/double-origin-20261231/book.pdf) · [排版源文件](research/double-origin-20261231/book.tex) · [验证](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

## 第九十八卷 · 共轭交数与无分歧补轴

**猜想仍未解决。** 本卷把中间域的纵次数写为共轭横坐标的交数行和。在 [G6462](research/conjugate-intersections-20261231/fourfields98.md) 的完整方格条件下得到四域不等式。[G6472](research/conjugate-intersections-20261231/cyclic98.md) 讨论域塔中正规扩张的循环性。[G6486](research/conjugate-intersections-20261231/finiteiff98.md)、[G6489](research/conjugate-intersections-20261231/normclass98.md) 分别刻画边界增长取等和纵次数取等。

[G6526](research/conjugate-intersections-20261231/symmetrytest98.md) 将含无分歧补轴的假想反例，与多项式三次模型、非平凡换片和两坐标环交中的 Keller 对联系起来。它们是允许更换原映射的存在性等价。未证明这些对象存在，也未排除全部真分歧情形。

[中文论文](research/conjugate-intersections-20261231/book.pdf) · [ctexbook 源码](research/conjugate-intersections-20261231/book.tex) · [本卷重放](research/conjugate-intersections-20261231/replay98.py) · [分段重放](research/conjugate-intersections-20261231/segments98.py) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [核验记录](research/VERIFICATION.md) · [未决问题](research/OPEN_PROBLEMS.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

## 第九十七卷 · 系数曲面与有限交数

**二维雅可比猜想未解决。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 接续至 G6447。见[中文论文](research/companion-contacts-20261231/book.pdf)和 [ctexbook 源码](research/companion-contacts-20261231/book.tex)。以下均属矩形型假想反例下的条件推导，几何手证还须独立审查。

* [G6372](research/companion-contacts-20261231/finitecontact97.md) 至 [G6376](research/companion-contacts-20261231/twoorientations97.md) 按有限补轴计算伴随分量的局部次数。[G6377](research/companion-contacts-20261231/coefficientimage97.md) 至 [G6393](research/companion-contacts-20261231/threeweights97.md) 把横坐标的共轭根写成齐次式。在系数像的正规化上，唯一极曲线的补集仿射，一般截面的自交数是系数公共分母的纵次数 $r_F$。
* [G6410](research/companion-contacts-20261231/degreeinequality97.md) 对两层 $K\subseteq F'\subset F$、$F\cap\mathbb C(x)=\mathbb C$ 得 $r_{F'}\ge [F:F']r_F$。若 $F'=K$ 为目标域且下降非平凡，不等式严格。
* 辅助多项式非一次且 $[L:F]>E$ 时，[G6426](research/companion-contacts-20261231/strictminimal97.md)、[G6427](research/companion-contacts-20261231/pairindex97.md) 排除纵次数二的等号，得新增同像参数对的总交数至少为相对次数。此处按交数加权。
* [G6435](research/companion-contacts-20261231/cusppolynomial97.md)、[G6438](research/companion-contacts-20261231/triplelocation97.md)、[G6445](research/companion-contacts-20261231/excludeone97.md) 限制纵次数二的切线模型，排除带结点的不可约三次分支和一种简单极点。仍有多类候选。

在仓库根运行 `python -B research/companion-contacts-20261231/replay97.py`。参阅[证明依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)及[下一步](research/NEXT_TASK.md)。

## 第九十六卷 · 共轭横坐标与伴随曲线

**二维雅可比猜想未解决。** 本卷在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 上接续至 G6367。见[中文论文](research/conjugate-traces-20261231/book.pdf)和 [ctexbook 源码](research/conjugate-traces-20261231/book.tex)。以下结果均以复矩形型假想反例为前提，手证还须独立复核。

* [G6292](research/conjugate-traces-20261231/jacorder96.md) 至 [G6305](research/conjugate-traces-20261231/rootformula96.md) 在任意除子赋值和一般竖线的剩余域上比较共轭。[G6310](research/conjugate-traces-20261231/norational96.md) 得任一中间域含横坐标的非常数有理函数，当且仅当它含横坐标的非常数多项式。
* 辅助多项式非一次时，[G6315](research/conjugate-traces-20261231/fixcorner96.md) 得到两相邻或相等的中间域。[G6335](research/conjugate-traces-20261231/evenconductor96.md)、[G6338](research/conjugate-traces-20261231/noverticalline96.md)、[G6343](research/conjugate-traces-20261231/incidentorder96.md) 用长边有限参数中哪些仍被识别来判定一段中间域偏序。[G6347](research/conjugate-traces-20261231/orienteddegree96.md) 在参数线上分方向计交数。
* [G6357](research/conjugate-traces-20261231/threezerotable96.md) 至 [G6361](research/conjugate-traces-20261231/arithmeticlimit96.md) 分类一类三倍分母增长的零点，接终式时 $3\nmid (p-q)$，仍有整数候选。
* [G6362](research/conjugate-traces-20261231/exactdx96.md) 至 [G6366](research/conjugate-traces-20261231/rankordinary96.md) 从有理原函数推出每条长边伴随分量都须遇到高重根。这里用到非一次辅助多项式和长边唯一极轴。

在仓库根执行 `python -B research/conjugate-traces-20261231/replay96.py`。另见[证明依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[下一步](research/NEXT_TASK.md)。

## 第九十五卷 · 省项与中间域

**二维雅可比猜想仍未解决。** 本卷 G6208–G6287 在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 上续写，见[中文论文](research/omitted-exponents-20261231/book.pdf)和 [ctexbook 源码](research/omitted-exponents-20261231/book.tex)。结论是复矩形假想反例的必要条件，整体手证仍须独立复核。

* [G6209](research/omitted-exponents-20261231/exactpreimage95.md) 至 [G6214](research/omitted-exponents-20261231/uniqueprimitive95.md) 利用共同保留的分歧盘证明活动片取完整逆像，从而每个固定反例的函数域扩张有唯一最小非平凡中间域。该域可以就是原域。
* [G6227](research/omitted-exponents-20261231/cutformula95.md) 从一般纤维的边界绕数算出任意中间尺度的活动片数。[G6231](research/omitted-exponents-20261231/forcednodes95.md)、[G6232](research/omitted-exponents-20261231/rootlevel95.md) 分开处理首次省去的指数大于或等于 $1/B$ 的情形。[G6243](research/omitted-exponents-20261231/noimmediate95.md) 排除省项切口上的正段直接终止。
* [G6257](research/omitted-exponents-20261231/markedimage95.md) 至 [G6266](research/omitted-exponents-20261231/genuine95.md) 在保留的分母增长处用带指定点的球面覆盖重构下层首面方程。[G6275](research/omitted-exponents-20261231/retainedtest95.md) 推得若中间层提前停止，则其已保留的部分必须有一次至少三倍的分母增长。
* [G6279](research/omitted-exponents-20261231/allconjugates95.md) 至 [G6284](research/omitted-exponents-20261231/uniqueaxis95.md) 独立地用代数共轭的两个无穷赋值，判别中间域何时含有横坐标的非常数多项式。

仓库根执行 `python -B research/omitted-exponents-20261231/replay95.py`。另见[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[下一步](research/NEXT_TASK.md)。

## 第九十四卷 · 活动片与分数正幂

**二维雅可比猜想仍未解决。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 在原分支续至 G6207。[中文论文](research/residual-sheets-20261231/book.pdf)及 [ctexbook 源码](research/residual-sheets-20261231/book.tex)给出新的必要条件，整体手证仍须独立复核。

* 取任一复矩形假想反例，令 $p:q$ 为约简次数比、$U=T^p$。[G6183](research/residual-sheets-20261231/fractional94.md) 推得每个非平凡中间层都必须保留一条真分歧像，使 $UV$ 按 $T$ 展开的正幂中有非整数指数。[G6184](research/residual-sheets-20261231/fracnormal94.md) 由此推得这些像的经线在全局单值群中的正规闭包已经传递。
* 关键比较来自 [G6174](research/residual-sheets-20261231/selectedgroups94.md) 的原层完整组、[G6179](research/residual-sheets-20261231/squaregroup94.md) 的精确平方和 [G6182](research/residual-sheets-20261231/removeaffine94.md) 的边界独立性。若下层只有整指数真像，实际运输与严格交数分别给出 $H\ge k m s$ 和 $H<k m s$。不需要先选单轴提升。
* [G6187](research/residual-sheets-20261231/suffixnonpos94.md) 至 [G6195](research/residual-sheets-20261231/lastbound94.md) 处理分数正幂情况下的共同前缀盘和活动片数。[G6204](research/residual-sheets-20261231/noequal94.md) 证明只有一次分母增长且没有早层真像时，各共轭盘的活动片集不能两两不交。[G6206](research/residual-sheets-20261231/arithexample94.md) 的整数例只检验条件的强度。

在仓库根目录执行 `python -B research/residual-sheets-20261231/replay94.py`。详见[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)和[下一步](research/NEXT_TASK.md)。

## 第九十三卷 · 角点赋值与分歧支撑

**二维雅可比猜想仍未解决。** 在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 续至 G6127。[中文论文](research/corner-valuations-20261231/book.pdf)和[ctexbook 源码](research/corner-valuations-20261231/book.tex)给出以下条件性进展。

* [G6051](research/corner-valuations-20261231/twoweights93.md)、[G6060](research/corner-valuations-20261231/cornerbasis93.md) 用同一组基计算假想矩形反例上任意目标多项式的两个源次数，[G6069](research/corner-valuations-20261231/recoverdown93.md) 用下层整数重建单轴提升的分裂树。
* [G6079](research/corner-valuations-20261231/separatec93.md) 至 [G6082](research/corner-valuations-20261231/fivenodes93.md) 研究次数 $2a,3a$ 的本原参数。若 $m=\deg(Y^2-X^3-A X)$ 介于零与 $a$ 之间，则 $m/a$ 属于 $\{2/3,4/5\}\cup[14/17,1)$。两个孤立值都得到明确模型。[G6100](research/corner-valuations-20261231/applylayers93.md) 排除两个结点水平集与其中单个模型构成的真分歧配置。
* [G6109](research/corner-valuations-20261231/lastwindow93.md) 缩小另一类二倍参数的次数范围，[G6111](research/corner-valuations-20261231/quarticresult93.md) 给出次数四、十的本原参数和一个五次环元。
* [G6121](research/corner-valuations-20261231/minimalsheets93.md) 至 [G6127](research/corner-valuations-20261231/twosigns93.md) 用片及片对的两组交数矩阵。在无序片对传递和单轴提升等条件下，所选浸入轴的同相位共轭数 $a$ 满足 $M\ge a+3$。下层指数二、仅一部分且取此下限时，剩余两片给同层多共轭伴随分量一个三次量级的下界。

从根目录运行 `python -B research/corner-valuations-20261231/replay93.py`，参见[依赖](research/PROOF_DEPENDENCIES.md)和[验证](research/VERIFICATION.md)。局部排除和复算不能代替全部反例的排除。

## 第九十二卷 · 最小环元与分歧盘投影

**二维雅可比猜想仍未解决。** 本卷在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 续至 G6047。[中文论文](research/critical-products-20261231/book.pdf)及[ctexbook 源文件](research/critical-products-20261231/book.tex)记录以下结果。

* [G6006](research/critical-products-20261231/quadraticresult92.md) 给出本原参数次数 $(qd,md)$、$1<q<m$ 互素时的曲线手证。坐标环有 $q$ 次元，恰在 $d=1$ 或一个归一后的 $(2,3,3)$ 例外。例外取 $z=u^2$，$X=z^3-6z$，$Y=u(z^4-9z^2+27/2)$。[G6008](research/critical-products-20261231/errorlength92.md) 与 [G6009](research/critical-products-20261231/firstgap92.md) 把这一结论换成余长和交数下界。
* 对二倍数且有 $m$ 次元的情形，[G6021](research/critical-products-20261231/quarticfamily92.md) 分类四次六次参数，[G6026](research/critical-products-20261231/nearupper92.md) 给出整数窗口。[G6030](research/critical-products-20261231/fortycases92.md) 对 $3\le q\le32,\ q<m<2q$ 的四十组剩余次数精确消元。
* [G6035](research/critical-products-20261231/exactpairs92.md) 分清同标记与异标记的局部交数。[G6041](research/critical-products-20261231/childmeet92.md) 至 [G6046](research/critical-products-20261231/allfirstnegative92.md) 从原覆盖的单标记组向中间层投影，得陪集计数和双重轴的首负幂条件。

从根目录运行 `python -B research/critical-products-20261231/replay92.py`。[依赖](research/PROOF_DEPENDENCIES.md)和[验证](research/VERIFICATION.md)标明手证范围。没有证据表明每个假想反例都必有这些取等情形或单标记组。

## 第九十一卷 · 浸入曲线与局部单值群

**二维雅可比猜想仍未解决。** [中文论文](research/triangle-families-20261231/book.pdf) · [ctexbook 源码](research/triangle-families-20261231/book.tex) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [验证记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- **逐条分歧轴的检验。** 在 [G5938](research/triangle-families-20261231/markedcycle91.md) 的有限层，指定真分歧像具有浸入的本原参数，横坐标次数 $n$，有有限自交。若单值群本原，[G5952](research/triangle-families-20261231/fineblock91.md) 的手证要求每个指定轮换都与高度差 $o(|x|^{1/n-1})$ 内某条完整经线像不交换。[G5955](research/triangle-families-20261231/realdouble91.md) 把最后实际层的要求送回原覆盖的每个相关部分。一般传递层见 [G5958](research/triangle-families-20261231/largesplit91.md) 的较大圆盘。
- **多分量。** [G5893](research/triangle-families-20261231/repeated91.md) 分类次数比 $3:4$ 的三斜率模型，[G5917](research/triangle-families-20261231/nobranch91.md) 以单值排除只在该三角形上分歧。另有真分歧像时用 [G5918](research/triangle-families-20261231/normal91.md)。[G5906](research/triangle-families-20261231/twomembers91.md) 在次数比 $3:5$ 下得到每个顶点至多一个交数三的邻居。
- **更高投影次数。** [G5967](research/triangle-families-20261231/scope91.md) 在 $e>1,\ d-e>h-2$ 等条件下排除近似根中依赖低坐标的混合系数。其余情况未排除。

八份脚本、五份 Lean 源码共 41 条局部定理已按输出逐项重放。整体拓扑及代数推导有待继续独立审查。

## 第九十卷 · 三次环元与曲线交数

**二维雅可比猜想仍未解决。** [中文论文](research/cubic-minors-20261231/book.pdf) · [ctexbook 源码](research/cubic-minors-20261231/book.tex) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [验证记录](research/VERIFICATION.md) · [续研入口](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- **坐标环中的三次多项式。** 对复本原多项式参数 $X(u),Y(u)$，设 $\deg X=3d,\ \deg Y=md$，$m>3,\ 3\nmid m$。[G5867](research/cubic-minors-20261231/semigroupthree90.md) 给出手写证明，$\mathbb C[X,Y]$ 中有关于 $u$ 的三次多项式当且仅当 $d=1$。[G5871](research/cubic-minors-20261231/formalcenters90.md) 至 [G5877](research/cubic-minors-20261231/baseverify90.md) 重新核对近似根和嵌入条件。
- **任意降次三次式。** [G5839](research/cubic-minors-20261231/generaldegree90.md) 对 $\deg Q=m,\ 3\deg P<2m$ 的 $Y^3-3P(X)Y-Q(X)$ 证明，若参数上恰为三次且 $X$ 非常数，则它是 $X$ 的一次式。允许 $P$ 退化。
- **多条曲线。** [G5868](research/cubic-minors-20261231/threeedge90.md) 处理交数恰为三的全部倍数。[G5882](research/cubic-minors-20261231/threecurves90.md) 和 [G5883](research/cubic-minors-20261231/zeropencil90.md) 给出一个二参数族内至多三条有多项式参数的曲线。[G5884](research/cubic-minors-20261231/smallcliques90.md) 的 $(3,4)$ 三角形达到这个上界。尚无证据表明它能来自一个 Keller 映射。

五份脚本和五份 Lean 源码共 52 条局部定理有独立重放记录。[G5887](research/cubic-minors-20261231/scope90.md) 说明适用范围。

## 第八十九卷 · 共轭插值与中间覆盖

**二维雅可比猜想仍未解决。** [中文论文](research/trace-interpolation-20261231/book.pdf) · [ctexbook 源码](research/trace-interpolation-20261231/book.tex) · [依赖](research/PROOF_DEPENDENCIES.md) · [验证](research/VERIFICATION.md) · [接续入口](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- **取等分类。** 对 [G5426](research/extra-meridians-20261231/fourmodel85.md)、[G5703](research/outer-parity-20261231/eightelliptic88.md) 的两个固定方程 $F_6,F_8$，分别取 $m=4,5$。当 $x(u)$ 和 $F(x(u),y(u))$ 都非常数时，最小正次数为 $m$。[G5793](research/trace-interpolation-20261231/sharpclassification89.md) 给出任意倍数的手写分类证明。取等时参数次数必为 $(3,m)$，在既定坐标中模可逆仿射换参分别只有三组与一组。[G5794](research/trace-interpolation-20261231/polarreview89.md) 列明两条计算路径的共同前提。
- **中间覆盖。** [G5796](research/trace-interpolation-20261231/fixedsections89.md) 在经线消失时给出沿非固有值曲线正规化的截面。[G5798](research/trace-interpolation-20261231/endswithpunctures89.md) 至 [G5803](research/trace-interpolation-20261231/simplecontacts89.md) 在有不交对时比较一般和特殊纤维的亏格，包含所有额外真分歧分量。[G5805](research/trace-interpolation-20261231/commonword89.md) 给高倍数分量的共同幂限制。
- **独立审查。** [G5756](research/trace-interpolation-20261231/auditresult89.md) 补足多中心误差和低阶变化的复核，只在给定偶次模型的条件内使用。[G5807](research/trace-interpolation-20261231/scope89.md) 汇总未解决部分。八份精确脚本和 43 条局部 Lean 定理均有可复算输出。

## 第八十八卷 · 外侧奇偶性与三次投影

**二维雅可比猜想仍未解决。** [中文论文](research/outer-parity-20261231/book.pdf) · [ctexbook 源码](research/outer-parity-20261231/book.tex) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [验证记录](research/VERIFICATION.md) · [接续入口](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- **普通分量。** 在 [G5248](research/branch-moments-20261231/slopes83.md) 指定的真实偶次模型中，[G5662](research/outer-parity-20261231/alllargea88.md) 和 [G5679](research/outer-parity-20261231/ninecontradiction88.md) 分别处理前卷遗留的两种情形。[G5680](research/outer-parity-20261231/evenresult88.md) 给出普通部分不可约的手写证明候选，尚须独立检查两条迹的截断和模型输入。
- **一般约束。** 对本原参数次数 $(pd,qd)$，其中 $p>q>1$ 互素，[G5714](research/outer-parity-20261231/monoidinclusion88.md) 得到坐标环的次数半群包含在 $\langle p,q\rangle$ 内。[G5715](research/outer-parity-20261231/secondprimitive88.md) 处理较大生成元 $p$ 取到时的环结构。
- **指定方程的锐界。** 对 [G5426](research/extra-meridians-20261231/fourmodel85.md) 的 $F_6$、[G5431](research/extra-meridians-20261231/fivemodel85.md) 的 $F_8$，当多项式参数的 $x$ 与方程值都非常数时，[G5716](research/outer-parity-20261231/positivebound88.md) 分别得到次数至少四和五。[G5719](research/outer-parity-20261231/fivecurves88.md)、[G5721](research/outer-parity-20261231/minimalfive88.md) 给出取等例。两张完整表只涵盖 [G5718](research/outer-parity-20261231/smallthreshold88.md) 的互素次数和交数阈值，不能涵盖 [G5725](research/outer-parity-20261231/layercost88.md) 指出的高倍数分量。

## 第八十七卷 · 多中心分取与外侧循环

**二维雅可比猜想仍未解决。** [中文论文](research/split-centers-20261231/book.pdf) · [ctexbook 源码](research/split-centers-20261231/book.tex) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [验证](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

在 [G5248](research/branch-moments-20261231/slopes83.md) 的偶次坐标模型内，本卷的手写候选证明用五进距离和五次根特征标分开不同中心。[G5598](research/split-centers-20261231/everyouter87.md) 得到每条普通分量都含外侧支。[G5626](research/split-centers-20261231/invariant87.md) 说明任何非空真分量并的外侧标号不在加 $2N$ 下封闭。

由 [G5639](research/split-centers-20261231/smallall87.md) 的旋转插值和 [G5647](research/split-centers-20261231/endquarter87.md) 的倒数对称，若仍可约，必须 $\nu_2(t)\ge\nu_2(s)+3$，且在 [G5627](research/split-centers-20261231/quartergrid87.md) 的记号下仍有 $a=1$，或 $a\ge3,\ E>8a,\ ga/v$ 为偶整数并满足 [G5644](research/split-centers-20261231/determinant87.md) 的 $K=0$。这些条件尚未排尽。全卷有六份精确脚本和六十条 Lean 局部定理，未形式化整体几何推导。

## 第八十六卷 · 分离高度与交数下界

**二维雅可比猜想仍未解决。** 本卷 G5488–G5567 的[中文论文](research/separated-heights-20261231/book.pdf)、[主文件](research/separated-heights-20261231/book.tex)和[重放脚本](research/separated-heights-20261231/replay86.py)均已入库。见[状态](research/STATUS.md)、[任务](research/NEXT_TASK.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)及 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

* [G5496](research/separated-heights-20261231/blocktest86.md) 从标记的交叠关系得到本原单值群对有限奇支的要求。[G5509](research/separated-heights-20261231/ordinarycontact86.md) 给出同组临界像与普通像的仿射交数，[G5511](research/separated-heights-20261231/zerointersection86.md) 推出不交时的指数限制。
* [G5525](research/separated-heights-20261231/equalitybound86.md)–[G5534](research/separated-heights-20261231/commonjacobian86.md) 研究相同约简次数比 $p/q$ 的两条本原多项式参数曲线。若有有限交点，总交数至少为 $q$。取等限制两侧半群和公共子环。
* [G5546](research/separated-heights-20261231/allquadratics86.md) 给出奇次首一切比雪夫多项式 $C_m$ 的二次差分类。若 $X$ 非常数，$C_m(X)-Y^2$ 恰为二次，则只可能有 $(m,\deg X)=(3,2),(3,6),(5,2)$，各有显式方程。[G5547](research/separated-heights-20261231/samekeller86.md) 另列应用于非固有值集所需的假设。
* [G5557](research/separated-heights-20261231/earlier86.md)–[G5566](research/separated-heights-20261231/narrowresult86.md) 将平方根尾项提前，在偶次模型窄区间排除不含外侧支且不拆非单位中心的分量。[G5567](research/separated-heights-20261231/opensplit86.md) 记录部分选取的误差。

五个精确脚本和五份 Lean 源码中的 34 条局部定理已复算。分类、拓扑和几何提升仍待独立复核。

## 第八十五卷 · 不交对与分量交数

**二维雅可比猜想仍未解决。** [中文论文](research/extra-meridians-20261231/book.pdf)和[主文件](research/extra-meridians-20261231/book.tex)保存在本仓库，范围为 G5408–G5487。续研见[状态](research/STATUS.md)、[任务](research/NEXT_TASK.md)、[依赖](research/PROOF_DEPENDENCIES.md)与[验证](research/VERIFICATION.md)。当前独立分支接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

* [G5433](research/extra-meridians-20261231/classification85.md)给出两个不交的奇异多项式参数曲线的三类约简模型。[G5468](research/extra-meridians-20261231/lonelypair85.md)给出同一非固有值集的相交图至多缺一条边的手写证明候选。
* [G5451](research/extra-meridians-20261231/allnodes85.md)、[G5464](research/extra-meridians-20261231/thirdreview85.md)核对极小交数的第三曲线。[G5469](research/extra-meridians-20261231/smallcatalog85.md)列出互素参数次数的候选，[G5470](research/extra-meridians-20261231/bigmandatory85.md)说明另须有高倍数的真分歧像。
* [G5478](research/extra-meridians-20261231/cutoff85.md)从一般矩形给出正幂截断。[G5480](research/extra-meridians-20261231/commonweights85.md)比较任意两个不同层，[G5482](research/extra-meridians-20261231/selflevels85.md)保留自身旋转中的负幂修正。上述几何与展开步骤仍需独立复审。六个精确脚本、三份 Lean 源码的十九条局部定理已逐项复算。

## 第八十四卷 · 不交曲线与覆盖的连通性

**二维雅可比猜想仍未解决。** [中文论文](research/translated-contacts-20261231/book.pdf) · [ctexbook 源码](research/translated-contacts-20261231/book.tex) · [复算入口](research/translated-contacts-20261231/replay84.py) · [研究状态](research/STATUS.md) · [验证范围](research/VERIFICATION.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

本卷 G5328–G5407 的主要手写证明候选是[G5391](research/translated-contacts-20261231/connectedbranch84.md)。在复平面 Keller 映射的任一次数大于一的中间正规化上，真正分歧像应当连通。论证从[G5345](research/translated-contacts-20261231/onlynodes84.md)的两条不交曲线的结点条件，经过[G5380](research/translated-contacts-20261231/tree84.md)的消失圈交图和[G5386](research/translated-contacts-20261231/globalset84.md)的余片集，到[G5389](research/translated-contacts-20261231/lowerblocks84.md)的块数上界。这个结论仍待独立复审。

[G5401](research/translated-contacts-20261231/equalthm84.md)研究放弃上述片数上界时的等号情形。在一般水平集的覆盖连通、结点两支经线支撑不交的条件下，[G5399](research/translated-contacts-20261231/quarticsurface84.md)给出次数 $4k$ 的有限曲面模型。它们删去分歧轴后有非恒定可逆函数，[G5405](research/translated-contacts-20261231/unitobstruction84.md)说明其与开平面来源相冲突。[G5406](research/translated-contacts-20261231/withdrawal84.md)核对了不能从连通性直接推出矛盾的原因。

本卷四份精确脚本和七份 Lean 源文件中的 68 个局部定理已逐项复算。尚未形式化消失圈的拓扑、正规化和全覆盖分类。

## 第八十三卷 · 单中心分量与循环商曲线

**二维雅可比猜想仍未解决。** [中文论文](research/branch-moments-20261231/book.pdf)共 86 页，收录 G5248–5327，在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 续存。

- [G5250](research/branch-moments-20261231/upper83.md)在指定偶次模型中得到 $5j\le12z+10$。[G5301](research/branch-moments-20261231/onecenter83.md)给出单中心条件 $\gcd(j+z,5j-2)=1$ 下伴随曲线不可约的手证，仍需独立审查。[G5302](research/branch-moments-20261231/threesmall83.md)把最终用到的低次检查缩为三组。
- [G5306](research/branch-moments-20261231/axiskernel83.md)至[G5310](research/branch-moments-20261231/crossdisc83.md)从普通曲线对偶重算了循环商判别式。[G5312](research/branch-moments-20261231/onedirection83.md)分开计算每个权的正规化余长。[G5317](research/branch-moments-20261231/signtest83.md)以尖点族三套整基检查了 37205 个特征标。
- [G5321](research/branch-moments-20261231/globalgain83.md)与[G5323](research/branch-moments-20261231/orderedpairs83.md)从两条路径计算多轴下原曲线的分歧和余长。[G5326](research/branch-moments-20261231/missingpoint83.md)在删轴后为开平面的假设下限制了缺失值的位置。

本卷附七份精确程序和七份 Lean 源码。运行方式与验证边界见[核验记录](research/VERIFICATION.md)，待查问题见[续研入口](research/NEXT_TASK.md)。

## 第八十二卷 · 一元参数与二次坐标

**二维雅可比猜想仍未解决。** [中文论文](research/quartic-descent-20261231/book.pdf)共 86 页，收录 G5168–5247。继续在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 保存。

- [G5205](research/quartic-descent-20261231/input82.md)给出一个反例的充分条件。[Lean 证明](research/quartic-descent-20261231/PolynomialPair.lean)在归一二次、三次坐标模型内双向恢复一元参数，并证明若输入存在，就有行列式为 32 且不能用输出多项式恢复第一输入的映射。尚未找到这样的输入。
- [G5218](research/quartic-descent-20261231/rankcount82.md)给出任意允许次数的线性秩。[G5232](research/quartic-descent-20261231/octreturn82.md)把八次首系数归一后精确分成五组。[G5203](research/quartic-descent-20261231/seventhexclusion82.md)、[G5244](research/quartic-descent-20261231/sevenend82.md)用精确消元证明在四次或八次首系数下，中心次数 $z$ 必须至少为八。该下界限于本模型。
- [G5245](research/quartic-descent-20261231/consttrace82.md)至[G5247](research/quartic-descent-20261231/resmoments82.md)从不含外侧解的分量推导出三阶留数条件。这部分几何前提和推导仍待独立复核。

[整卷验证](research/quartic-descent-20261231/verify.log)与[单卷重放](research/quartic-descent-20261231/replay.log)涵盖七份程序、九份 Lean 源码中的 92 条定理。[下一轮起点](research/NEXT_TASK.md)保留高次情形与一般路线。

## 第八十一卷 · 临界轴与伴随曲线的分量

**二维雅可比猜想仍未解决。** [中文论文](research/outer-cycles-20261230/book.pdf)共 86 页，收录 G5088–5167。沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

- 对一条临界像换底，怎样算出普通部分的判别式阶？[G5097](research/outer-cycles-20261230/exactdisc81.md)给出局部等式，[G5098](research/outer-cycles-20261230/globaldisc81.md)推广到多条轴。[G5106](research/outer-cycles-20261230/differentweights81.md)展示取错特征标会漏掉的整数修正。
- [G5115](research/outer-cycles-20261230/unionheight81.md)给出多条本原参数曲线的同像重数恒等式。[G5121](research/outer-cycles-20261230/oneimproved81.md)、[G5122](research/outer-cycles-20261230/evencoincidences81.md)将它用于两类二次坐标模型。
- 在偶次首系数模型中，[G5153](research/outer-cycles-20261230/cellcertificate81.md)、[G5155](research/outer-cycles-20261230/unshiftrem81.md)以两种方法排除 $j=2,z=1$。[G5165](research/outer-cycles-20261230/newthreshold81.md)在 $z\ge j-1$ 且 $\gcd(j+z,5j-2)=1$ 时给出伴随曲线不可约性的手写证明，仍待独立复核。

[整卷验证](research/outer-cycles-20261230/verify.log)与[单卷重放](research/outer-cycles-20261230/replay.log)核对七份程序和 69 条 Lean 局部定理。[G5167](research/outer-cycles-20261230/nextreview81.md)列出尚缺的论证与小次数入口。

## 第八十卷 · 临界像的分歧与同像参数

**一般二维雅可比猜想仍未解决。** [中文论文](research/ramification-traces-20261230/book.pdf)共 86 页，覆盖 G5008–5087。[G5087](research/ramification-traces-20261230/auditnext80.md)给出阅读顺序和复核起点。沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

- 怎样从相交的两条像支求分歧？[G5025](research/ramification-traces-20261230/localformula80.md)给光滑源秩一处的分段式。[G5037](research/ramification-traces-20261230/discsquare80.md)用多条轴像的导子、参数判别式和其他像方程求剩余置换的符号。
- 在二次模型的一次首系数分支，[G5047](research/ramification-traces-20261230/scalarbudget80.md)给伴随亏格公式。[G5058](research/ramification-traces-20261230/manycoincidences80.md)给不同参数同像的无序对数随次数增长的二次下界。
- 偶次分支的无穷纤维需要三种尺度。[G5072](research/ramification-traces-20261230/fullcount80.md)补回 $j$ 个有界底点。[G5085](research/ramification-traces-20261230/outerforced80.md)在额外次数条件下证明每个伴随分量必须含外侧解。

这些几何推导仍须独立复核。[整卷实测](research/ramification-traces-20261230/verify.log)与[单卷重放](research/ramification-traces-20261230/replay.log)覆盖六份精确计算程序和 59 条 Lean 命题。

## 第七十九卷 · 二次坐标与伴随曲线

**二维雅可比猜想仍未解决。** [中文论文](research/shift-relations-20261230/book.pdf) · [排版源文件](research/shift-relations-20261230/book.tex) · [本卷结论](research/shift-relations-20261230/overview79.md) · [验证范围](research/VERIFICATION.md) · [续研入口](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

本卷研究一类条件模型，在两张图上有多项式表达式，且满足
$$
 V=A(w)X^2-2D(w)X+G(w),\qquad V_w U_X-V_XU_w=wX^4-4X^2+16c,\quad c\ne0 .
$$
尚无满足全部条件的实际输入。[G4966](research/shift-relations-20261230/thirddivdiff79.md)给出高次首系数的新限制。[G4979](research/shift-relations-20261230/properness79.md)、[G4984](research/shift-relations-20261230/transpositions79.md)研究补回临界线后的有限映射和单值群。[G5002](research/shift-relations-20261230/onecomponent79.md)在 $A=w$ 时用无穷展开和多项式迹论证伴随曲线不可约。这些手写推导待独立复核。[G4955](research/shift-relations-20261230/twoconstant79.md)还缩小了六项稀疏输入的未决范围。

六份精确程序和七份 Lean 文件中的 71 条局部命题已重放。完整几何论证和稀疏极限分析没有全部形式化。

## 第七十八卷 · 稀疏输入的次数有限性

**二维雅可比猜想仍未解决。** [G4848](research/sparse-root-scales-20261230/sparsity78.md)研究一个足以产生平面反例的一元方程。从[G4865](research/sparse-root-scales-20261230/sparsebound78.md)的相对宽度下界和[G4879](research/sparse-root-scales-20261230/gaprate78.md)的首个缺口上界出发，[G4913](research/sparse-root-scales-20261230/five78.md)给出如下手写证明，尚待独立复核。若输入多项式 $B$ 至多含五个非零项，可能的次数只有有限多个。没有给出有效上界，也没有找到一组实际输入。

- [第七十八卷中文论文](research/sparse-root-scales-20261230/book.pdf) · [排版源文件](research/sparse-root-scales-20261230/book.tex) · [结论与限制](research/sparse-root-scales-20261230/nextgroups78.md) · [六项时保留的分组](research/sparse-root-scales-20261230/sixsparse78.md)
- [六份程序及 39 条 Lean 命题的实测](research/sparse-root-scales-20261230/verify.log) · [单卷重放](research/sparse-root-scales-20261230/replay.log) · [依赖关系](research/PROOF_DEPENDENCIES.md) · [续研任务](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

## 第七十七卷 · 平面搭档判据与三项式极限

**二维雅可比猜想尚未解决，未获得真实反例。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 保持开放。[中文论文](research/adjacent-coefficients-20261230/book.pdf) · [论文源文件](research/adjacent-coefficients-20261230/book.tex) · [验证](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md)

- **已形式化的充分条件**　若特征零域上存在 $c\ne0,\ B,p\in K[w]$ 满足[G4768](research/adjacent-coefficients-20261230/criterion77.md)的一元关系和常数项限制，就能写出行列式为 32 的平面多项式对，并证明无法用输出多项式恢复第一个输入。见[G4775](research/adjacent-coefficients-20261230/leancriterion77.md)及[PlaneCriterion.lean](research/adjacent-coefficients-20261230/PlaneCriterion.lean)。能否满足输入条件仍未知。
- **二次坐标**　[G4780](research/adjacent-coefficients-20261230/classification77.md)给出固定族的双向判据。[G4799](research/adjacent-coefficients-20261230/quadraticbound77.md)将更一般情形的二次首系数限制到一次或若干偶数次。六次排除有两份有理矩阵证书。
- **三项输入**　设 $B=B_q w^q(1-X/w-Y/w^D)$。[G4846](research/adjacent-coefficients-20261230/jointstatement77.md)的解析论证给出，若 $q$ 无界，则除去有限多个次数后，只有 $D=2,3$ 两种可能，分别要求 $Y/X^D$ 趋向 $-1/4,-4/27$。没有给出有效上界。接入前卷的计算机辅助支撑排除后，还须 $q\ge107$。

本卷含 6 份精确程序、6 份 Lean 源文件和 84 条形式命题。上游几何、解析证明和更广支撑仍有复核与研究任务。

## 第七十六卷 · 一元必要方程的系数限制

**二维雅可比猜想仍未解决。** [中文论文](research/odd-obstructions-20261230/book.pdf)与[ctexbook 源码](research/odd-obstructions-20261230/book.tex)收录 G4688–4767。[G4763](research/odd-obstructions-20261230/supportresult76.md)给出一条可独立核查的计算机辅助结论。若复多项式满足[G4688](research/odd-obstructions-20261230/odelift76.md)的全部条件，则 $q=\deg B\ge8$，且 $B$ 至少有三个非零项。恰有三项时，最高两项必须相邻。

- [G4700](research/odd-obstructions-20261230/bottomrun76.md)从两端得到非零指数差的限制。[G4712](research/odd-obstructions-20261230/binomial76.md)和[G4722](research/odd-obstructions-20261230/secondbin76.md)分别用二进赋值和严格对数凸性排除二项式。
- [G4731](research/odd-obstructions-20261230/fullrank76.md)给出固定次数下缩放轨道的有限性。[G4736](research/odd-obstructions-20261230/matrixfirst76.md)至[G4739](research/odd-obstructions-20261230/secondranks76.md)用两组不同素数的秩证书排除 $2\le q\le7$ 的全部系数。
- [G4727](research/odd-obstructions-20261230/trigap76.md)和[G4761](research/odd-obstructions-20261230/signsproof76.md)处理最高间距为三和二的三项式。[G4765](research/odd-obstructions-20261230/lastadjacent76.md)与[G4766](research/odd-obstructions-20261230/adjacentmatrix76.md)仅给相邻情形的必要条件。

按[G4767](research/odd-obstructions-20261230/nextadjacent76.md)的几何前提，单支撑、单匹配根、负方向分支的支撑次数须至少为 33。这一结论仍须连同上游归约复核。十个 Python 程序与 73 条 Lean 局部命题的实测见[验证](research/VERIFICATION.md)。另见[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)、[下一轮](research/NEXT_TASK.md)与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

## 第七十五卷 · 临界值范数与匹配根

**二维雅可比猜想仍未解决。** [中文论文](research/residual-poles-20261230/book.pdf)与[ctexbook 源码](research/residual-poles-20261230/book.tex)收录 G4608–4687。几何推导均依赖特定中间层、分歧短截面、一根及非一次解等条件，仍须独立复核。

- **两条支撑。** [G4638](research/residual-poles-20261230/graphresult75.md)将图线排除扩展到任意 $D(A)B+P(A)$，包括 $D$ 有多个不同零点的情形，不限制另一条支撑的次数。关键是[G4637](research/residual-poles-20261230/twowidth75.md)的指数宽度矛盾。
- **单条支撑。** [G4651](research/residual-poles-20261230/seventhbound75.md)将关于原纤维坐标的次数下界提高到八。[G4663](research/residual-poles-20261230/baseinteger75.md)给出负方向且平面上没有额外零点时的整除。若只有一个匹配根，[G4687](research/residual-poles-20261230/nextproblem75.md)只余次数 $4q+1,\ q\ge3$ 及两条一元多项式方程，这里的 $q$ 是星点的零阶。
- **独立的系数问题。** 在[G4610](research/residual-poles-20261230/edgeinput75.md)的同时例外下，[G4621](research/residual-poles-20261230/firstresult75.md)将第一族的共同边限制在至多一个数位。[G4623](research/residual-poles-20261230/unbounded75.md)给出对全部模四余一素数的一条 Lean 形式证明。第二族及一般的最后一层仍未解决。

本卷五个 Python 程序与 77 条 Lean 局部命题两轮实测通过。见[验证](research/VERIFICATION.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[失败记录](research/FAILED_APPROACHES.md)、[下一轮](research/NEXT_TASK.md)及 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

## 第七十四卷 · 穿孔图线与高位截断

**二维雅可比猜想仍未解决。** [中文论文](research/punctured-graphs-20261230/book.pdf)及[ctexbook 源码](research/punctured-graphs-20261230/book.tex)收录 G4528–4607。以下结论为本轮手写证明候选，均需独立核实。

- 在[G4528](research/punctured-graphs-20261230/startgraph74.md)的一根、非一次、单分歧短截面等中间层条件下，[G4582](research/punctured-graphs-20261230/graphcomplete74.md)对恰有两条支撑时给出新的排除。任一条若能写为 $A^r B+P(A)=0$，$r\ge1,\ P(0)\ne0$，则另一条即使次数任意也推得矛盾。[G4583](research/punctured-graphs-20261230/axistest74.md)展示固定线有限点可能与真正补点有相同的投影极限。
- 在两列有限和的分母素数 $\pi\ge5$ 处，[G4595](research/punctured-graphs-20261230/bound74.md)、[G4598](research/punctured-graphs-20261230/poleparity74.md)进一步限制双重同余例外中的下边，[G4601](research/punctured-graphs-20261230/depthdegree74.md)据此给出共同因子的次数上界。[G4603](research/punctured-graphs-20261230/bigclass74.md)得到一族下标无上界的互素条件。代回一次判别式模型，这覆盖 $q=5,\ a=5,\ h=391+450j$ 的第四层，仍缺第五层相容性。

本卷四个精确计算程序及 52 条 Lean 局部命题的两轮实测均匹配。见[实测](research/VERIFICATION.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[不适用的推法](research/FAILED_APPROACHES.md)、[下一轮](research/NEXT_TASK.md)及 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

## 第七十三卷 · 数位下边与双曲线投影

**二维雅可比猜想仍未解决。** [中文论文](research/digit-edges-20261230/book.pdf)及[ctexbook 源码](research/digit-edges-20261230/book.tex)收录 G4448–4527。以下为限定条件下的手写推导，尚须独立复核。

- [G4453](research/digit-edges-20261230/closeunits73.md)用根代数中的差分处理任意正下标的同余单位。[G4475](research/digit-edges-20261230/allmultiples73.md)对 $C=1/2,3/2$ 的两列有限和，若两个不同有理参数之一的最简分母与下标有共同素因子 $\pi\ge5$，则给出无共同复根的论证。[G4479](research/digit-edges-20261230/smallbound73.md)另给共同因子次数界及例外条件。
- 在既有的一根且非一次等假设下，[G4502](research/digit-edges-20261230/result73.md)处理恰有三条支撑的 $1+2+n$，第三条次数不限。
- 在同样前提下，[G4513](research/digit-edges-20261230/sevenpair73.md)将恰有两条支撑的总纤维次数下界提高到八。[G4526](research/digit-edges-20261230/hyperbolabound73.md)用双曲线投影、局部交数与临界值范数排除两条中的 $2+n$，不再要求另一条为五次。

本卷六份精确计算与六份 Lean 文件的 73 条局部命题均已两次复算。见[验证](research/VERIFICATION.md)、[依赖](research/PROOF_DEPENDENCIES.md)、[求导错误及修正](research/FAILED_APPROACHES.md)与[下一任务](research/NEXT_TASK.md)。独立分支使用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

## 第七十二卷 · 坐标曲线与分块系数

**二维雅可比猜想尚未解决。** [中文论文](research/coordinate-support-20261230/book.pdf)与[ctexbook 源码](research/coordinate-support-20261230/book.tex)收录 G4368–4447。本卷的几何和无限参数论证仍需独立复核。

- [G4371](research/coordinate-support-20261230/diagonal72.md)用四十九阶 Bézout 矩阵和反向差分回查高次消元，[G4372](research/coordinate-support-20261230/propagate72.md)把有限个差分符号向整个整数半轴传递的步骤形式化。
- [G4377](research/coordinate-support-20261230/weighted72.md)给出每条分母支撑上加权根差的两个界。[G4406](research/coordinate-support-20261230/twosupport72.md)在恰有两条支撑时排除其中一条为平面坐标的情形。结合[G4421](research/coordinate-support-20261230/many72.md)和单条六次的分类，在[G4373](research/coordinate-support-20261230/open72.md)的中间层、短截面、一根与非一次解等条件下，[G4430](research/coordinate-support-20261230/seven72.md)给出不同支撑的纤维次数和至少七的证明候选。
- [G4445](research/coordinate-support-20261230/smallfactor72.md)对 $M=c\pi^b$、素数 $\pi\ge5$、$b\ge1$、$1\le c\le(\pi-1)/2$，研究两个有理参数的有限和。若参数不同，且至少一个参数的最简分母含 $\pi$，由分块、差商与交叉导数排除共同复根。[G4446](research/coordinate-support-20261230/limits72.md)说明扩大 $c$ 时原论证的局限。

在仓库根运行 `python -B research/coordinate-support-20261230/replay72.py`，覆盖七份计算程序和七份 Lean 文件中的 80 条局部命题。详见[核验范围](research/VERIFICATION.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[接续任务](research/NEXT_TASK.md)与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

## 第七十一卷 · 补线上的微分与根间距

**二维雅可比猜想尚未解决。** [中文论文](research/quartic-support-20261230/book.pdf)与[ctexbook 源码](research/quartic-support-20261230/book.tex)收录 G4288–4367。主要手写论证仍待独立复核。

- [G4306](research/quartic-support-20261230/axisextension71.md)在正规曲面上先延拓两个商，再把雅可比形式限制到曲线，控制补点的零阶。[G4314](research/quartic-support-20261230/onesix71.md)据此和一般纤维的相对微分处理单条五次支撑。
- 若分母只有两条支撑，[G4330](research/quartic-support-20261230/ratio71.md)排除其中一条关于 $u$ 为一次的情形，另一条的次数任意。[G4345](research/quartic-support-20261230/boundall71.md)在[G4288](research/quartic-support-20261230/scope71.md)的单分歧短截面、一根和非一次解等条件下，得到不同支撑的 $u$ 次数和至少六的证明候选。
- [G4354](research/quartic-support-20261230/spacing71.md)用格点正交性排除一类正实共同根。[G4358](research/quartic-support-20261230/realwarning71.md)给出删掉整数条件后在负轴上的有理反例。[G4361](research/quartic-support-20261230/threeresidue71.md)和[G4364](research/quartic-support-20261230/arithmeticfamily71.md)用素数约化和不可约性处理部分复方向。

从仓库根运行 `python -B research/quartic-support-20261230/replay71.py`。本卷重放包含七份精确计算程序和五份 Lean 文件中的 67 条局部定理。详见[命题依赖](research/PROOF_DEPENDENCIES.md)、[核验记录](research/VERIFICATION.md)、[后续任务](research/NEXT_TASK.md)和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

## 第七十卷 · 真轴接触与分母多支撑

**二维雅可比猜想尚未解决。** 本卷整理了两类退化临界点的计算与对合分母的几何约束。[中文 ctexbook 论文](research/axis-contact-20261230/book.pdf)与[排版源](research/axis-contact-20261230/book.tex)收录 G4208–4287。主要结论仍须独立复核。

- [G4217](research/axis-contact-20261230/degree70.md)用不同的行列式算法复核上一卷的四个结果式恒等式，说明了取点数如何覆盖次数界。上一卷末端正性证书仍单独列为复核任务。
- 在光滑曲面上，设 $dV\wedge dU$ 沿一条光滑曲线有给定重数。[G4247](research/axis-contact-20261230/table70.md)与[G4258](research/axis-contact-20261230/forksummary70.md)列出 $V=X^2+Y^s$ 或 $V=YX^2+Y^r$ 时轴上导数之比出现极点的必要条件。[G4253](research/axis-contact-20261230/obstruction70.md)展示了首项可行而高阶无法满足的例子。
- [G4260](research/axis-contact-20261230/triangular70.md)至[G4266](research/axis-contact-20261230/regularity70.md)把末端图的积分和正则性化为多项式余式与整除。[G4271](research/axis-contact-20261230/separation70.md)只分离了部分奇数次数参数的两组根。
- 在[G4272](research/axis-contact-20261230/support70.md)的单分歧短截面、一根、非一次解条件下，[G4287](research/axis-contact-20261230/summary70.md)给出多条分母支撑的总次数至少五的手写证明候选。单条四次曲线仍是未决情形。

从仓库根运行 `python -B research/axis-contact-20261230/replay70.py`。本卷有 11 份精确程序和 45 条 Lean 局部定理。参看[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证记录](research/VERIFICATION.md)、[后续任务](research/NEXT_TASK.md)与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

## 第六十九卷 · 混合三次与真轴接触阶

**二维雅可比猜想尚未解决。** 仓库保存了一份带计算证书的条件证明候选。给定次数比 $p:q$、域次数 $2p<N<3p$，在第 66 卷判别式关于低次目标一次的几何归约下，[G4188](research/mixed-cubic-20261230/cubicclaim69.md)排除 $q=3$。在这个范围内，尚余奇数 $q\ge5$。更高判别式次数及其他域次数仍须独立研究。

- [中文 ctexbook 论文](research/mixed-cubic-20261230/book.pdf)与[排版源](research/mixed-cubic-20261230/book.tex)收录 G4128–4207。[G4158](research/mixed-cubic-20261230/sign60669.md)处理混合型余一类。[G4175](research/mixed-cubic-20261230/integergrid69.md)与[G4187](research/mixed-cubic-20261230/lastsign69.md)分别给出二元与一元差分证书，使用事先证明的次数界。
- [G4191](research/mixed-cubic-20261230/localindex69.md)、[G4200](research/mixed-cubic-20261230/singcontact69.md)与[G4201](research/mixed-cubic-20261230/globalpole69.md)把真轴上导数之比的极点和临界长度联系起来。[G4204](research/mixed-cubic-20261230/highernodes69.md)与[G4206](research/mixed-cubic-20261230/squaredroots69.md)限制重根允许的平移。
- 从仓库根运行 `python -B research/mixed-cubic-20261230/replay69.py`。本卷含 11 份精确程序和 45 条 Lean 局部定理。环境、实测范围和复核入口见[验证记录](research/VERIFICATION.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[下一步](research/NEXT_TASK.md)与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

## 第六十八卷 · 穿孔直线与三次低目标

**二维雅可比猜想仍未解决。** [中文论文 · 86 页](research/punctured-chart-20261230/book.pdf) · [排版源](research/punctured-chart-20261230/book.tex) · [验证记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

本卷研究 $2p<N<3p$ 的中间层，给出两项有前提的证明候选。

- [G4096](research/punctured-chart-20261230/summary68.md)在前卷一根且非一次的开平面上，排除以 $b^k w+g(b)=0$ 为唯一分母支撑的情形，$g(0)\ne0$。允许底坐标为任意平面坐标。一般有理曲线和多支撑尚未覆盖。
- [G4108](research/punctured-chart-20261230/branchcase68.md)至[G4125](research/punctured-chart-20261230/strictbound68.md)在判别式关于低次目标一次、接受第 66 卷反向归约的前提下，排除 $q=3,\beta=0$。[G4126](research/punctured-chart-20261230/allodd68.md)把其中的两个零系数论证推广到任意已加权齐次的奇数低次目标。混合型的额外项见[G4113](research/punctured-chart-20261230/merger68.md)。
- 10 份精确程序及 7 份 Lean 文件的 56 条局部定理经过两轮复算。[G4099](research/punctured-chart-20261230/twomethods68.md)用第二种展开法核对消元表。新旧几何证明和计算到原问题的对应仍需独立复核。

## 第六十七卷 · 对合端与真轴

**二维雅可比猜想仍未解决。** [中文论文 · 86 页](research/conjugate-axis-20261230/book.pdf) · [排版源](research/conjugate-axis-20261230/book.tex) · [验证记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- **首系数。** 在[G3968](research/conjugate-axis-20261230/scope67.md)的分歧短截面下，用一般目标曲线上体积比的单位性和高次目标的迹，得到[G3992](research/conjugate-axis-20261230/separation67.md)的首多项式为常数。低次目标的最高系数由[G3993](research/conjugate-axis-20261230/forced67.md)限制为一种单根支撑或一种双根支撑。这里统计不同的根，不表示零点重数为一。
- **分母下界。** 另加[G4000](research/conjugate-axis-20261230/onepole67.md)的一根、非一次解条件，单极轴给出开平面。在此图上底的对合像有真分母。[G4044](research/conjugate-axis-20261230/four67.md)得到分母素因子的纵次数之和至少四。[G4047](research/conjugate-axis-20261230/exit67.md)在特殊幂次模型中进一步排除两组整数。
- **验证范围。** 4 份精确程序、6 份 Lean 文件中的 54 条局部命题已两次复算。手写证明依赖前卷的无穷展开、正规化和曲线几何，尚待独立复核。

## 第六十六卷 · 体积形式与二次商面

**二维雅可比猜想仍未解决。** [中文论文 · 86 页](research/volume-form-20261230/book.pdf) · [排版源](research/volume-form-20261230/book.tex) · [验证](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

本卷 G3888–3967 仍在 $2p<n<3p$ 的中间层中工作。以下为有条件的手写推导，须独立复核。

- 若二次判别式对原低次目标为一次，[G3911](research/volume-form-20261230/obstruction66.md)排除同值行，[G3927](research/volume-form-20261230/statement66.md)通过两张图的交替降次和留数回到第 30 卷的反向方程。剩余方程的完整解是否存在尚未确定。
- 若短截面处开根函数的差有二阶零，[G3930](research/volume-form-20261230/product66.md)构造到 $WT=P(V)$ 的有限二次映射。[G3949](research/volume-form-20261230/width66.md)扣除特殊底线交数。[G3956](research/volume-form-20261230/generator66.md)给出首个变系数的一次分式限制。选长边后，[G3963](research/volume-form-20261230/covercase66.md)给出体积比首系数至多两个有限零点的限制。
- 5 份精确程序与 6 份 Lean 源码中 54 条局部定理完成两轮核对。[第二轮输出](research/volume-form-20261230/replay.log)只涉及本卷的程序检查。

## 第六十五卷 · 二次模型与反向行列式

**二维雅可比猜想仍未解决。** [中文论文 · 86 页](research/double-model-20261230/book.pdf) · [排版源](research/double-model-20261230/book.tex) · [验证](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

本卷的 G3808–3887 从两个方向研究同一种仿射曲面。以下几何论证均为待独立复核的手写证明候选。

- 在 $2p<n<3p$ 的中间层上，[G3817](research/double-model-20261230/cases65.md)限制判别式的最高权。[G3878](research/double-model-20261230/intrinsic65.md)比较不同稠密圆柱的开根多项式部分。若判别式关于低次目标一次，[G3883](research/double-model-20261230/snormal65.md)给出正规化的四个生成元。
- 从有限变换串和完整反向行列式恒等式出发，[G3845](research/double-model-20261230/truncated65.md)给出一个必要首项方程。[G3869](research/double-model-20261230/undopairs65.md)和[G3872](research/double-model-20261230/fullgroup65.md)分别研究真轴参数的映射次数和几何单值群。[G3887](research/double-model-20261230/breakpoint65.md)列出两条路线之间尚未证明的连接条件。
- 完成 3 份精确计算、5 份 Lean 文件共 39 条局部定理的两轮复算。[第二轮日志](research/double-model-20261230/replay.log)只覆盖本卷列出的检查。

## 第六十四卷 · 终式圆盘与低极阶函数

[中文论文](research/split-scales-20261230/book.pdf) · [研究状态](research/STATUS.md) · [验证记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

**二维雅可比猜想仍未解决。** 设约化目标的非固有值参数次数成互素比 $p:q$，$p>q>1$。$n$ 是任一非平凡中间层相对目标的次数，允许取原扩张。本卷得到待全文独立复核的手证候选

$$
                         n>2p .
$$

关键对象是在稠密圆柱的一般直线上取 $U^{1/p}$ 的多项式部分。[G3766](research/split-scales-20261230/levelcurve64.md)至[G3769](research/split-scales-20261230/polecurve64.md)给积分估计，[G3779](research/split-scales-20261230/twop64.md)和[G3789](research/split-scales-20261230/canonical64.md)分别处理小于和等于两倍的情形。结合上卷，盘内群的总支撑也不能为三。前面的分裂和交数论证可单独审查。

在 $2p<n<3p$ 下，[G3804](research/split-scales-20261230/degreeexact64.md)得到一般 $V$ 曲线上次数恰为二的函数。[G3805](research/split-scales-20261230/vertical64.md)说明特殊纤维必须有只接触短截面的收缩分量。[G3807](research/split-scales-20261230/oneend64.md)给出下一步的二次方程约束。四份精确程序和六份 Lean 源码只核对各自声明的局部部分。

## 第六十三卷 · 盘外轨道和小支撑分歧

**二维雅可比猜想未解决。** 本卷的几何推导是待独立复核的手写证明候选。[中文论文，86 页](research/intermediate-orbits-20261229/book.pdf) · [ctexbook 源码](research/intermediate-orbits-20261229/book.tex) · [验证记录](research/VERIFICATION.md) · [未解问题](research/OPEN_PROBLEMS.md) · [下一轮](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

设复平面 Keller 对的目标函数域为 $F$，中间域为 $F\subsetneq M\subseteq\mathbb C(x,y)$。令 $n=[M:F]$，$s$ 是无穷方向横盘内全部经线一共能移动的标号数。[G3656](research/intermediate-orbits-20261229/summation63.md)按盘外轨道计算 $s$。新推导分别给出下列必要条件。

| 假设 | 手证所得限制 | 关键步骤 |
|---|---|---|
| 任意这样的 $M$ | $n\ge6$ | [G3664](research/intermediate-orbits-20261229/notwonow63.md)排除两片总支撑，[G3689](research/intermediate-orbits-20261229/fiveexcluded63.md)用边界树处理五次商 |
| $s=3$ | 各真像的一般经线均为单换位 | [G3702](research/intermediate-orbits-20261229/notriples63.md)计入秩零点，允许不同真像 |
| $s=3$ 且接受第十八卷纤维化输入 | $n\ge18$ | [G3713](research/intermediate-orbits-20261229/affineruling63.md)至[G3725](research/intermediate-orbits-20261229/seventeencut63.md)倒推分裂节点 |

这没有排除任意大次数或更多活动片。五份 Python 与七份 Lean 中的 35 条局部定理均已复算。[本卷验证入口](research/intermediate-orbits-20261229/replay63.py)另有递归选项，实际进度见验证记录。

## 第六十二卷 · 有理铅笔与共轭根交比

**二维雅可比猜想仍未解决。** 本卷研究代入 Keller 对后，一维子域和代数方程的根会怎样变化。主结论为待独立复核的手写论证。

[中文论文 · 86 页](research/pencil-monodromy-20261229/book.pdf) · [ctexbook 源码](research/pencil-monodromy-20261229/book.tex) · [研究状态](research/STATUS.md) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [验证记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

设 $F=\mathbb C(U,V)\subseteq L_0=\mathbb C(x,y)$。[G3631](research/pencil-monodromy-20261229/rationaldescent62.md)主张对每个非常数 $T\in F$ 有

$$
\overline{\mathbb C(T)}^{\,L_0,\mathrm{alg}}
=\overline{\mathbb C(T)}^{\,F,\mathrm{alg}}.
$$

- [G3574](research/pencil-monodromy-20261229/normalreach62.md)、[G3578](research/pencil-monodromy-20261229/polyclosed62.md)先处理最高权比值为常数的情形，适用于所有目标多项式。其余情形用[G3600](research/pencil-monodromy-20261229/threeimages62.md)、[G3606](research/pencil-monodromy-20261229/pointstabilizer62.md)、[G3608](research/pencil-monodromy-20261229/tworemaining62.md)处理正亏量，以[G3624](research/pencil-monodromy-20261229/vanishing62.md)和[G3629](research/pencil-monodromy-20261229/sixchart62.md)等处理低次球面作用。
- [G3638](research/pencil-monodromy-20261229/tworatios62.md)推出每个域外元素的全部共轭根的有序交比必须有两个代数独立参数。[G3639](research/pencil-monodromy-20261229/riccati62.md)给出 Riccati 方程的降域结论。[G3640](research/pencil-monodromy-20261229/tangent62.md)和[G3643](research/pencil-monodromy-20261229/rankidentity62.md)给出不必求根的五行矩阵检验。
- [G3644](research/pencil-monodromy-20261229/movingsupport62.md)覆盖任意三个根次数及任意目标有理系数。[G3645](research/pencil-monodromy-20261229/coordinate62.md)把检验写到每个源多项式坐标上。

从仓库根用 `python -B research/pencil-monodromy-20261229/replay62.py` 重算四份 Python 程序及八份 Lean 文件的 37 条局部定理。它们没有形式化整条几何证明。尚未从任意假想反例推出一个秩小于五的坐标。

## 第六十一卷 · 终式覆盖与四面体支撑

**二维雅可比猜想仍未解决。** 本卷的两条主要结论分别限制无穷远单值作用和源函数域中可能出现的代数关系。整体论证为待独立复核的手写推导。

[中文论文 · 101 页](research/terminal-covers-20261229/book.pdf) · [ctexbook 源码](research/terminal-covers-20261229/book.tex) · [研究状态](research/STATUS.md) · [验证记录](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- **从一张终式图到全局分块。** [G3495](research/terminal-covers-20261229/singlechart61.md) 撤去首边分母三的限制。若有一张图的本原覆盖在第三个分歧值上有至少三个不动标号，则有唯一最粗多块分划，商含交错群。[G3565](research/terminal-covers-20261229/twoclose61.md) 把群论部分的固定列条件降为二，[G3566](research/terminal-covers-20261229/fivechart61.md) 补入次数比 $(5,2)$ 的五标号图。不能仅由此排除本原商。
- **从候选关系到域内根。** [G3559](research/terminal-covers-20261229/edgecombined61.md) 允许四面体四个顶点的根次数重复。除顶点外所有项都在一条棱上时，代入 Keller 对后的非零有理根只能在目标域，根次数宽度只能为一。尚无一般扩张到这类方程的归约。
- **验证。** [逐份验证](research/terminal-covers-20261229/verify.log) 与 [本卷重放](research/terminal-covers-20261229/replay.log) 涵盖九个精确脚本和 58 条 Lean 局部定理。[G3559](research/terminal-covers-20261229/edgecombined61.md) 记录了 [G3542](research/terminal-covers-20261229/threerays61.md) 选向符号的更正。前卷、计算材料及失败结果均保留。

## 第六十卷 · 终式单值群与单棱支撑

**二维雅可比猜想仍未解决。** 本卷研究两个问题。多张无穷远图之间怎样产生中间域？怎样的 Laurent 关系无法容纳源平面上的非零有理函数？

[中文论文 · 86 页](research/axis-20261229/book.pdf) · [ctexbook 源码](research/axis-20261229/book.tex) · [研究状态](research/STATUS.md) · [验证范围](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

- **公共分母三。** [G3444](research/axis-20261229/largest60.md)–[G3449](research/axis-20261229/kernel60.md) 用环带覆盖和三个公共固定片构造唯一最粗的多块分划，证明本原商为交错群或对称群。[G3452](research/axis-20261229/deckmarks60.md) 另把函数域自同构群的阶限制在一或三。块内作用可以非交换，需要另行确定。
- **单前缀、$W=3$。** [G3402](research/axis-20261229/twomarks60.md) 用五个矩和互补参数的积分比较排除两条未分歧标记。[G3435](research/axis-20261229/companion60.md) 在 $r>3$ 时给出每条普通伴随的次数下界，区别仅含远支或同时含近支的情况。
- **任意 Keller 对，限定方程支撑。** [G3463](research/axis-20261229/lineconclusion60.md) 补上五项满三维、根次数互异时共线三点的分支。[G3464](research/axis-20261229/logarea60.md)–[G3467](research/axis-20261229/arbitraryedge60.md) 用对数微分外积处理四面体顶点外的所有附加项都在同一条棱上的情况，四个顶点的根次数须两两不同。没有一般的生成元归约。

全卷 81 章，主体为手写推导。五份 Lean 源码通过 37 条局部定理，六份 Python 源码附精确输出。从仓库根运行 `python -B research/axis-20261229/replay60.py`。

## 第五十九卷 · 五项方程与无穷远初式

**二维雅可比猜想仍未解决。** 本卷讨论一个较窄的问题。对复平面 Keller 对 $P,Q$，什么样的方程 $F(P,Q,w)=0$ 可以迫使源有理函数 $w$ 已属于目标函数域？

[中文论文 · 66 页](research/five-terms-20261229/book.pdf) · [ctexbook](research/five-terms-20261229/book.tex) · [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) · [研究状态](research/STATUS.md) · [核验范围](research/VERIFICATION.md) · [继续研究](research/NEXT_TASK.md)

- [五项一般位置](research/five-terms-20261229/fiveindependent59.md) 按根次数的分布分别处理。计数包含 $w$ 的指数。[交数上界](research/five-terms-20261229/cubic59.md) 和 [另一条证明](research/five-terms-20261229/length59.md) 都计入非约化交点。
- [两端次数下界](research/five-terms-20261229/budgettheorem59.md) 不限项数。若首尾各一项、支撑满三维，且各项除以根变量的对数导数后都是多项式，则这些商的最高次数 $L$ 满足 $2L\ge\deg P+\deg Q$。[无穷远判据](research/five-terms-20261229/arbitrary59.md) 用二阶导数排除一类允许任意内部项的方程。
- [共面四点](research/five-terms-20261229/cross59.md) 允许四点在一个面上，要求根次数互异、无三点共线。[最后一步复核](research/five-terms-20261229/wronskian59.md) 给出使用两个正整数幂的具体条件。

上述为手写推导。三份 Lean 文件核对 35 条局部定理，三份 Python 脚本验证若干恒等式和有限输入。尚未证明任一非平凡 Keller 扩张必有可由这些判据排除的方程。

```text
python -B research/five-terms-20261229/replay59.py
```

## 第五十八卷 · 单项式关系与临界曲线

**二维雅可比猜想仍未解决。** 设复平面 Keller 对为 $P,Q$，源中的有理函数 $w$ 不属于 $\mathbb C(P,Q)$。本卷询问描述这样的 $w$ 至少需要怎样的方程。没有证明任意非平凡扩张都会产生可排除的稀疏方程。

[中文论文 · 154 页](research/contracted-lines-20261229/book.pdf)　[ctexbook 源文件](research/contracted-lines-20261229/book.tex)　[章节生成器](research/contracted-lines-20261229/make_chapters.py)　[验证记录](research/VERIFICATION.md)　[下一轮](research/NEXT_TASK.md)　[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)

|计数方式或问题|本卷的手写推导，尚待独立复核|
|---|---|
|只看 $P,Q$ 的指数，允许任意有理系数 $\mathbb C(w)$|[G3263](research/contracted-lines-20261229/signedtheorem58.md) 与 [G3265](research/contracted-lines-20261229/supportsize58.md) 处理三点及共线支撑。[G3308](research/contracted-lines-20261229/rectangles58.md) 处理任意轴平行整数矩形。一般四点仍未覆盖。|
|同时看 $P,Q,w$ 的三个指数|[G3325](research/contracted-lines-20261229/fourresult58.md) 要求非零关系至少有五个不同单项式，且指数仿射张成三维。[G3326](research/contracted-lines-20261229/flatdirect58.md) 另证共面限制。|
|不限制项数|[G3313](research/contracted-lines-20261229/tracedescent58.md) 说明每个非平凡中间覆盖的真实分歧都必须与一般环面切片相交。[G3316](research/contracted-lines-20261229/exactcongruence58.md) 给出最小方程的指数差格同余条件。|
|无穷远标记和多分量|[G3274](research/contracted-lines-20261229/terminaljoin58.md) 保留非零二阶修正。[G3281](research/contracted-lines-20261229/rankdefect58.md) 给出光滑轴上秩零点的条件。[G3285](research/contracted-lines-20261229/blockdeficit58.md) 计入其他分歧对跨块移动的贡献。|

第 58 卷含 G3184–3330 共 147 章。四份 Lean 文件共 132 条局部引理，12 组 Python 计算均可复算。详见[依赖表](research/PROOF_DEPENDENCIES.md)及[失败记录](research/FAILED_APPROACHES.md)。此前各卷与全部历史保留。

## 第五十七卷 · 开根纤维与切线方程

**二维雅可比猜想仍未解决。** 本卷从 PR #55 的 07a48ac 接续。可直接阅读[121 页中文论文](research/projection-gap-20261228/book.pdf)、[ctexbook 源文件](research/projection-gap-20261228/book.tex)和[重放程序](research/projection-gap-20261228/replay57.py)。见 [PR #56](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/56)、[验证记录](research/VERIFICATION.md)及[下一轮](research/NEXT_TASK.md)。

- 对任意复平面 Keller 对，[有理切线方程](research/projection-gap-20261228/twoexceptional57.md)排除非仿射有理函数 h 给出的 h(w) + PᵃQᵇw = PᶜQᵈ 在源函数域内的解，其中 ad − bc ≠ 0。证明使用非固有值曲线的参数化和次数比。
- [直线族判据](research/projection-gap-20261228/familytheorem57.md)另用外微分证明，若 1、P、Q 在有理一元子域上相关，生成元只能是两个仿射线性组合之比。[分别取正整次幂](research/projection-gap-20261228/parallelpencil57.md)后允许开幂例外，生成元仍在原目标域。
- 在矩形归约的公共分母三下，[排除 d=1](research/projection-gap-20261228/excludeone57.md)。单前缀另有[几何单值群分类](research/projection-gap-20261228/onegroup57.md)、[两标记相位排除](research/projection-gap-20261228/phasebound57.md)和[二重无穷坐标排除](research/projection-gap-20261228/parityaxis57.md)。这些单前缀假设尚未得到一般归约。

没有证明任意非平凡 Keller 扩张必含上述形状的元素。形式化和计算的范围见[卷末说明](research/projection-gap-20261228/finalaudit57.md)。

## 第五十六卷 · 局部纤维与分裂指数

**二维雅可比猜想仍未解决。** 从 PR #54 的 99d6a19 继续。假设存在反例，研究一个特殊底值邻域中的所有纤维片，以及相邻各层如何共同限制一对多项式。

- [局部连通数](research/local-fibres-20261227/localroot56.md)给出每个特殊底值的精确数目。[亏格公式](research/local-fibres-20261227/decomposition56.md)将各片内部的亏格与拼接产生的圈分开。
- [首面方程](research/local-fibres-20261227/signedode56.md)允许正负方向并存。给定整数而可选择根位置时，判据为两列次数除去公因数后的总和至少为 s。这个条件只处理一层。
- [分母乘积](research/local-fibres-20261227/patheproducts56.md)同时适用于不同底值上互不相同的指数。公共分母至少为三。分母三或四时，每个高重根只分裂一次。[十七行表](research/local-fibres-20261227/slopetable56.md)只涉及分母四且两种指定斜率并存的整数条件。[分母六的两层限制](research/local-fibres-20261227/sixwidth56.md)另要求第一边分子为一。

[中文论文，183 页](research/local-fibres-20261227/book.pdf) · [ctexbook 源文件](research/local-fibres-20261227/book.tex) · [重放程序](research/local-fibres-20261227/replay56.py) · [验证记录](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

## 第五十五卷 · Laurent 矩与终式边界

[中文论文，169 页](research/laurent-moments-20261227/book.pdf) · [结论范围](research/laurent-moments-20261227/scope55.md) · [复算入口](research/laurent-moments-20261227/replay55.py) · [下一轮](research/NEXT_TASK.md)

假设存在矩形平面反例。将所有外端按同一截断的旋转合组，记每组的首式次数为 pm、qm，权为 pL、qL。把全部 m 与每条边界轴的 U 次数除以 p 后所得的整数一起取最大公因数 D₀。[活动分量计数](research/laurent-moments-20261227/globalindex55.md)给出总数 pD₀，[逐端整除](research/laurent-moments-20261227/squaredegree55.md)表明每组都有 D₀ 整除 L，且 D₀² 整除该组对域次数的贡献。这里计入所有轴，允许不同轴同像和横截指数一。

另证明[单侧形式延拓](research/laurent-moments-20261227/jettheorem55.md)，并在柱面构造[多条像的高次伴随曲线](research/laurent-moments-20261227/simultaneous55.md)及[同一像的分裂实例](research/laurent-moments-20261227/three55.md)。[中间层排除](research/laurent-moments-20261227/obstruction55.md)说明这些柱面参数不能直接出现在平面反例的函数域内。上述推导均有适用条件，尚无一般证明或平面多项式反例。

## 第五十四卷 · 同步单值作用与分圆整除

[中文论文，167 页](research/synchronized-blocks-20261227/book.pdf) · [ctexbook 源文件](research/synchronized-blocks-20261227/book.tex) · [研究状态](research/STATUS.md) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [验证](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

- G2572–2637 对实际单轴块给出循环提升、相位拼接和同盘联合群。G2638–2668 对正规化传递作用的整轮换恢复自然标号，推出实际多轴组承担指定商时的首项重数下界及等号结构。G2669–2697 研究严格增量和局部代换，有理例子具有有限极点。
- G2698–2707 补全所有互异奇素数的 P²Q 分圆矩阵。G2708–2729 在两素数幂情形证明固定一侧幂或固定分组数的有限例外结论，并检验一千万以内的相应整数。G2730–2731 给出复核与范围。
- 九个常规程序与七十条 Lean 定理均有源码和日志。曲线、复分析和群分类仍含手证与外部引理。**二维雅可比猜想未解决，尚无经独立验证的一般证明或多项式反例。**

## 第五十三卷 · 仿射截面与多商亏格

[中文论文，135 页](research/affine-sections-20261227/book.pdf) · [129 章推导与源码](research/affine-sections-20261227/) · [验证记录](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 本卷分别处理两图方程和一般有限置换作用。

- 在 G317 的四次两图系统中，轴像上的普通仿射式 w=ct 全部排除，且在 1≤r≤128 也排除非零平移。见 [G2471](research/affine-sections-20261227/origin53.md)。对任意两图参数，由差商交数得 [G2521](research/affine-sections-20261227/height53.md) 的 nH₀≤M−n−1。另在固定 d,n,i,j 且 r 充分大时证明首式首个非常数项次数至多为 gcd(a,b)。
- 在同一个穿孔目标盘，若一条轨道同时承担两套异核的多次真分裂商，片数 m 至少为两个商的自然次数之积，且 [G2562](research/affine-sections-20261227/twokernels53.md) 给出补齐亏格 2g−2>3m/5。[G2566](research/affine-sections-20261227/charges53.md) 可按核合计外部轨道的分歧与亏格。
- 八个精确计算程序、扩展参数证书及 67 个 Lean 定理只验证所列范围。高次普通分量、同核块之间的位移关系和一般 Keller 对的统一排除仍未完成。

## 第五十二卷 · 远支次数与商曲面亏格

[中文论文，132 页](research/far-orbits-20261227/book.pdf) · [126 章推导与源码](research/far-orbits-20261227/) · [复算](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 本卷有两项主要的条件性结论。

- 在 G317 的两图模型中，固定 d,n,i,j 后让 r 增大。对任意预先固定的次数上界，另一像 E 的普通分量中至多一条仍在界内，若存在只能是有非零平移的一次分量。见 [G2396](research/far-orbits-20261227/large52.md)。允许随 r 增长的高次分量，尚无统一的有效阈值。
- 在一般局部图中，[G2400](research/far-orbits-20261227/path52.md) 给出多轴树的选择路径。单轴有至少两次真分裂时，任何承担指定单值商的补集轨道，补齐后亏格都不低于商曲面的亏格，见 [G2422](research/far-orbits-20261227/compare52.md)。[同亏格情形](research/far-orbits-20261227/samegenus52.md) 除亏格一的无分歧覆盖外必须同步。

本轮复核修正了 [G2360 的行列式估计](research/far-orbits-20261227/correction52.md)。六个精算程序和 64 条 Lean 定理只覆盖标明的步骤。[依赖图](research/PROOF_DEPENDENCIES.md) 列明前卷结果及外部定理。

## 第五十一卷 · 首式本原性与单轴覆盖

[中文论文，106 页](research/mixed-traces-20261227/book.pdf) · [一百章推导与源码](research/mixed-traces-20261227/) · [重放入口](research/mixed-traces-20261227/replay51.py) · [下一轮](research/NEXT_TASK.md)

- 在 G317 两图假设下，比较混合分量的近支和远支，排除首式的非平凡公共旋转。[G2269](research/mixed-traces-20261227/theorem51.md) 给出证明依赖，[G2276](research/mixed-traces-20261227/alternating51.md) 确定首式有理函数的几何单值群为交错群。
- 在三类局部图上，[G2284](research/mixed-traces-20261227/transfer51.md) 逐层恢复轴点系数，[G2293](research/mixed-traces-20261227/shortest51.md) 在整除条件下给出最短旋转轨道，[G2306](research/mixed-traces-20261227/localgroup51.md) 计算单原始轴块的完整单值群。
- [Lean](research/mixed-traces-20261227/MixedTraces.lean) 验证 53 条定理，包括一元积分多项式不可分解性。六个程序与日志重放通过。尚无一般二维雅可比猜想的完整证明或真实反例。

## 第五十卷 · 无穷远端点与伴随分量

[中文论文，106 页](research/boundary-orders-20261226/book.pdf) · [一百章推导与计算](research/boundary-orders-20261226/) · [验证记录](research/VERIFICATION.md) · [下一轮起点](research/NEXT_TASK.md)

**一般二维雅可比猜想仍未解决。** 本卷接续 [PR #48](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/48) 的 db41d90。主要进展有两项。

1. 在 [G317 两图模型](research/contact-20261220/cover20.md) 中，删去两条指定像的已知解后，[每条不可约分量都必须有远支](research/boundary-orders-20261226/both50.md)。临界像上的每一普通分量还须有[至少 r+1 的次数](research/boundary-orders-20261226/degrees50.md)。没有假定普通分量的次数上界。尚未排除该模型，也没有得到任意潜在反例到它的归约。
2. 在一般局部图中，计算[普通原像数](research/boundary-orders-20261226/numbers50.md)与[回到原图的周期](research/boundary-orders-20261226/descent50.md)，并证明[首次分裂迫使不同目标像出现的两个充分条件](research/boundary-orders-20261226/distinct50.md)。这里的像可能包括原平面直线的像。

验证包含六项精确计算及 51 条 Lean 声明。几何论证的主体仍为手证。

## 第四十九卷 · 正规化后的交长与二阶变分

[中文论文，100 页](research/axis-defect-20261226/book.pdf) · [九十五节推导与计算](research/axis-defect-20261226/) · [验证记录](research/VERIFICATION.md) · [下一轮起点](research/NEXT_TASK.md)

**一般二维雅可比猜想仍未解决。** 本卷接续 [PR #47](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/47) 的 7f36040，保留原研究分支与历史。

- 在光滑曲面之间的有限映射芽上，按全部重数分成两块。目标正规化前后的交长差等于各块基变换后的挠长。对奇异临界像支，[G2036](research/axis-defect-20261226/parameter49.md) 只用厚轴上的第一坐标计算删轴交长。给出六重及七重延后型的显式值。
- 由远支共同标号修正有限交数，求出伴随分量的分歧与余长约束。用根树求平面接触，再在图上作分块。对六重延后型的每个奇数 3≤g≤101，[G2095–2098](research/axis-defect-20261226/allblocks49.md) 通过根群证书得到所有分组的公式。更大 g 的一般判据带有假设。
- 对固定的素数幂 pᵉ，p≥7，P 为充分大的素数，[G2108](research/axis-defect-20261226/general49.md) 证明总次数 D=pᵉP 的一元参数集合有限当且仅当 gcd(m,D)≤s，适用于任意 1≤s<D。尚不能排除孤立正参数。

仓库根运行 python -B research/axis-defect-20261226/replay49.py。七组程序和 55 条 Lean 局部声明已重放。

## 第四十八卷 · 切片差与提升支的分歧

[中文论文，95 页](research/slice-differences-20261226/book.pdf) · [排版源](research/slice-differences-20261226/book.tex) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [验证记录](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

**一般二维雅可比猜想仍未解决。** 本卷从两个独立问题推进。

- 在[一元方程](research/slice-differences-20261226/input48.md)中，若总次数有三个素因子，按重数排列且都至少为七，则公共截断 s 达到中间素数时，参数集有限当且仅当 gcd(m,D)≤s。见 [G2006](research/slice-differences-20261226/lastrow48.md)。三个不同素数中固定较小两者，第三个充分大时，判据对所有 s≥1 成立。另有[九组直接证书](research/slice-differences-20261226/certificates48.md)。在指定双底值图上，[G1960](research/slice-differences-20261226/geometry48.md) 证明三因子以内的每个固定高度只剩有限个宽度参数。仍可能有孤立正参数。
- 对有限曲面上的参数曲线，[G1964](research/slice-differences-20261226/conductor48.md) 与 [G1968](research/slice-differences-20261226/quotient48.md) 给出逐支与全局分歧等式，计入被删的厚分量与商点。[G1992](research/slice-differences-20261226/recover48.md) 从无标号根树恢复普通提升的周期和轴交数。不同环路如何共同作用于同一批片仍须解决。

当前分支 research/20261226-slice-differences 接续 PR #46。在仓库根运行 python -B research/slice-differences-20261226/replay48.py。

## 第四十七卷 · 终点分离与反演参数

[中文论文，95 页](research/terminal-pairs-20261223/book.pdf) · [排版源](research/terminal-pairs-20261223/book.tex) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [复算](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

**一般二维雅可比猜想仍未解决。** 本卷在两个高重底值均首次分裂为 (1,2c−1)、没有低重根的图上得到以下必要条件。

- 严格宽度下，L>1 或 4≤c≤2000000 或 c 充分大时，反演参数 η 必为一。分别见 [G1889](research/terminal-pairs-20261223/two47.md)、[G1901](research/terminal-pairs-20261223/twomillion47.md)、[G1900](research/terminal-pairs-20261223/finite47.md)。渐近起点未知。
- 对每个固定 c，若 2(c−1)²−1 有大于 2c−1 的素因子，则所有反演下宽度参数 r₀ 只有有限种可能。满足宽度参数有限性的高度集合的下自然密度至少为一半，见 [G1884](research/terminal-pairs-20261223/both47.md)、[G1880](research/terminal-pairs-20261223/density47.md)。还有[次数比较](research/terminal-pairs-20261223/explicit47.md)和[按素因子分解](research/terminal-pairs-20261223/threefactors47.md)的判据。仍允许孤立正参数。
- 脱离双底值图，[G1917](research/terminal-pairs-20261223/criterion47.md) 给出一元方程族在指定次数、长度范围的充要条件。[G1920](research/terminal-pairs-20261223/touch47.md) 给出一阶变化无法分开的两组子集，[G1929](research/terminal-pairs-20261223/residue47.md) 以二阶变化排除一类素数周期。

当前分支 research/20261223-terminal-pairs 接续 PR #45。在仓库根运行 python -B research/terminal-pairs-20261223/replay47.py。

## 第四十六卷 · 端点共振与分圆特化

[中文论文，92 页](research/critical-axis-20261223/book.pdf) · [排版源](research/critical-axis-20261223/book.tex) · [依赖](research/PROOF_DEPENDENCIES.md) · [验证](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 本卷研究两高重底值、各自首次分拆为 (1,2c−1)、无低重根的图。主要进展如下。

- 严格宽度下，二、三、五的幂次及固定附加因子的充分大指数有对称端点，见 [G1787](research/critical-axis-20261223/uniform46.md)。宽度取等时，[G1792](research/critical-axis-20261223/exclude46.md) 与 [G1795](research/critical-axis-20261223/fifthcase46.md) 排除两族小次数。
- 对称且 C=2 时，[G1804](research/critical-axis-20261223/unavoidable46.md) 强迫严格宽度下出现分数次共振。对每个 6≤c≤1000000 及所有充分大的 c，宽度参数只有有限种可能，分别见 [G1824](research/critical-axis-20261223/million46.md) 与 [G1825](research/critical-axis-20261223/asymptotic46.md)。渐近起点未知，两个范围之间未证明衔接。另在 6≤c≤10 的严格宽度中排除次数和为素数，见 [G1838](research/critical-axis-20261223/fivebyfive46.md)。
- 独立的 [G1819](research/critical-axis-20261223/polygon46.md)、[G1820](research/critical-axis-20261223/squareaction46.md) 证明奇数阶单位根的两个等势子集若大小至多为 2s 且前 s 个幂和相同，则不同部分只能是两个正多边形。[G1839](research/critical-axis-20261223/criterion46.md) 给出相应一元方程族的有限性判据。

从仓库根运行 python -B research/critical-axis-20261223/replay46.py。当前工作分支 research/20261223-critical-axis，接续 PR #44。

## 第四十五卷 · 奇矩、临界分裂与局部体积方程

[中文论文，78 页](research/odd-moments-20261222/book.pdf) · [排版源](research/odd-moments-20261222/book.tex) · [证明依赖](research/odd-moments-20261222/logic45.md) · [复算说明](research/odd-moments-20261222/replayguide45.md) · [下一轮](research/NEXT_TASK.md)

- 在[双底值分拆](research/odd-moments-20261222/strict45.md)和严格宽度下，若 c 是三的至少二次幂，必有[端点对称](research/odd-moments-20261222/powers45.md)。[两种二项式条件](research/odd-moments-20261222/exclude45.md)和[长空缺条件](research/odd-moments-20261222/interval45.md)另覆盖无界的 c。
- 端点对称时必有 [A≥3、C≥2](research/odd-moments-20261222/two45.md)。若 C=2 且 c−1 的最小素因子至少为 23，必有[平方首式](research/odd-moments-20261222/onefamily45.md)，相关例外点的临界根在[两次伸缩内读完](research/odd-moments-20261222/stop45.md)。
- [局部体积方程](research/odd-moments-20261222/criterion45.md)给出可变单位下的充要条件。固定体积时另有[完整线性判据](research/odd-moments-20261222/complete45.md)。[两个算例](research/odd-moments-20261222/residue45.md)说明二者为何必须区分。
- 已逐字核对 [10 项精确计算](research/odd-moments-20261222/verify.log)和 [47 条 Lean 辅助声明](research/odd-moments-20261222/lean.log)。局部模型的雅可比在轴上消失。

**一般二维雅可比猜想仍未解决。**

## 第四十四卷 · 三层变形与逐点留数

[中文论文，82 页](research/linear-center-20261222/book.pdf) · [排版源](research/linear-center-20261222/book.tex) · [证明依赖](research/linear-center-20261222/logic44.md) · [复算说明](research/linear-center-20261222/replayguide44.md) · [下一轮](research/NEXT_TASK.md)

- 在所列矩形归约、几何引理和精确计算下，假定复平面 Keller 对不可逆。任意源多项式坐标中，每个非常数目标多项式拉回的[总次数至少 100，两个偏次数均至少 18](research/linear-center-20261222/hundred44.md)。偏次数部分沿用 G1569。
- [三层变形](research/linear-center-20261222/fourleading44.md) 排除[指定首边族](research/linear-center-20261222/entireedge44.md)中余下的 K=1，合并前卷覆盖 K≥1、N≥3、p=K(N−2)−1≥3 为奇数、q=2 的整个该族。
- [七次方关系](research/linear-center-20261222/seventhpower44.md) 同时约束不同三重根。[逐点留数](research/linear-center-20261222/eachresidue44.md) 和[两种九次域表示](research/linear-center-20261222/twofields44.md)用于多中心和七重根消元。
- 已重放 [16 项计算](research/linear-center-20261222/verify.log)及 [45 条 Lean 辅助声明](research/linear-center-20261222/lean.log)。整体几何归约和枚举完备性仍需审查手证。

**一般二维雅可比猜想仍未解决。**

## 第四十三卷 · 根组、余式与两层变形

[中文论文，77 页](research/remainders-20261222/book.pdf) · [排版源](research/remainders-20261222/book.tex) · [证明依赖](research/remainders-20261222/logic43.md) · [复算说明](research/remainders-20261222/replayguide43.md) · [下一步](research/NEXT_TASK.md)

- 在本仓库矩形归约、几何引理和精确候选表下，假定复平面 Keller 对不可逆。任意源多项式坐标中，每个非常数目标多项式的拉回均须满足[两个偏次数至少 18](research/remainders-20261222/eighteen43.md)、[总次数至少 90](research/remainders-20261222/ninety43.md)。
- [分离根组公式](research/remainders-20261222/moments43.md)适用于任意多个分离组。[三层变形](research/remainders-20261222/threeorders43.md)和[相邻递推](research/remainders-20261222/sevendistinct43.md)排除[指定的两参数首边](research/remainders-20261222/arbitraryorbit43.md)中 K≥2、p=K(N−2)−1 是大于一的奇数、q=2 的全部情形。
- [9 项程序](research/remainders-20261222/verify.log)及 [49 条 Lean 辅助声明](research/remainders-20261222/lean.log)已重放。几何归约、候选完备性和跨卷组合仍依赖手证。

**一般二维雅可比猜想仍未解决。**

## 第四十二卷 · 纤维上的迹与根组估计

[中文论文，90 页](research/traces-20261222/book.pdf) · [排版源](research/traces-20261222/book.tex) · [证明依赖](research/traces-20261222/logic42.md) · [复算入口](research/traces-20261222/replayguide42.md) · [下一步](research/NEXT_TASK.md)

- 在仓库矩形归约、几何引理和列出的精确计算下，若复平面 Keller 对不可逆，任意源多项式坐标中[每个非常数目标多项式的拉回](research/traces-20261222/seventy42.md)都满足两偏次数至少 16、总次数至少 72。
- [三比二](research/traces-20261222/span42.md)的矩形短边至少 10，[所有小次数为二的情形](research/traces-20261222/integral42.md)短边至少 8。前卷指定的[七重轨道](research/traces-20261222/exclusion42.md)已排除。
- 独立的[最高迹系数引理](research/traces-20261222/toptrace42.md)和[平方根余式下界](research/traces-20261222/ygap42.md)保留适用前提。[十项程序](research/traces-20261222/verify.log)和 [48 条 Lean 辅助声明](research/traces-20261222/lean.log)已重放。[另一套递推](research/traces-20261222/crosscheck.log)逐行核对候选表。

**一般二维雅可比猜想仍未解决。** 本卷没有给出一般证明或真实反例，完整几何推导尚未形式化。

## 第四十一卷 · 高度投影与特征指数

[中文论文，120 页](research/heights-20261222/book.pdf) · [排版源](research/heights-20261222/book.tex) · [证明依赖](research/heights-20261222/audit41.md) · [核查范围](research/heights-20261222/checks41.md) · [下一步](research/NEXT_TASK.md)

- 若复平面 Keller 对不可逆，则在任意源多项式坐标中，[每个非常数目标多项式的拉回](research/heights-20261222/fiftysix41.md)的两偏次数都至少为 12，总次数至少为 56。用到[各级真正分裂的共同特征指数](research/heights-20261222/gcdlist41.md)、既有几何归约、有限整数筛查及有理数消元。
- 在[固定次数比且矩形周长最小](research/heights-20261222/monodromy41.md)的额外假设下，唯一跨组分量到两个高度的[投影次数至少为 1074](research/heights-20261222/stronger41.md)。它与原映射的覆盖次数不同。
- 在 G905 的特定分拆下，两个底值的[首次反演差](research/heights-20261222/shortage41.md)给出全参数限制。[十项精确计算和九十条 Lean 声明](research/heights-20261222/replay.log)已复算，未形式化全部几何推导。

**一般二维雅可比猜想仍未解决。**

## 第四十卷 · 径向分歧与高重底值

[中文论文，85 页](research/action-20261222/book.pdf) · [排版源](research/action-20261222/book.tex) · [依赖审查](research/action-20261222/audit40.md) · [证据范围](research/action-20261222/checks40.md) · [下一步](research/NEXT_TASK.md)

取同一目标值的两个源点，以两点的高度为底。[三次投影](research/action-20261222/classify40.md)只可能给有理自对应。对矩形最小反例中有多个对应点的分量，[一般径向曲线在两端外必分歧](research/action-20261222/recheck40.md)。若另有零极限，或纵首系数只有一个不同根，[高度投影次数至少六](research/action-20261222/fifth40.md)。

在 [G905 指定的同时分拆模型](research/single-20261221/many35.md)下，用[二进赋值](research/action-20261222/modtwo40.md)排除四个高重底值，[仅余两个](research/action-20261222/two40.md)。对两个底值只得到[附条件的有限参数排除](research/action-20261222/finite40.md)。

**一般二维雅可比猜想仍未解决。** 八个程序和 60 条 Lean 声明只核查所列范围。

## 第三十九卷 · 同像曲线与水平投影

[中文论文，98 页](research/critical-20261221/book.pdf) · [排版源](research/critical-20261221/book.tex) · [依赖审查](research/critical-20261221/audit39.md) · [复算范围](research/critical-20261221/checks39.md) · [下一步](research/NEXT_TASK.md)

对矩形归约后的常雅可比映射，若两条同像参数曲线的四个坐标具有[共同的非空极点集](research/critical-20261221/coincident39.md)，则两条曲线相等。[无降阶版本](research/critical-20261221/unbroken39.md)允许部分坐标保持有限。

对每个非对角分量，取两点的纵坐标作投影。求出[可能逃逸的射线](research/critical-20261221/top39.md)，构造[首一势函数方程](research/critical-20261221/potential39.md)，把[二次情形](research/critical-20261221/birational39.md)限制到一种有理对应。

在 [G905 指定的多底值模型](research/single-20261221/many35.md)下，得到[开根阶为二，高重底值仅余二或四个](research/critical-20261221/between39.md)，另有[四点的必要等式](research/critical-20261221/roots39.md)。

**一般二维雅可比猜想仍未解决。** 九个程序与 50 条 Lean 声明只核查所列局部结论。

## 第三十八卷 · 矩曲线的逃逸与连通分量

[中文论文，82 页](research/moments-20261221/book.pdf) · [排版源](research/moments-20261221/book.tex) · [验证范围](research/moments-20261221/audit38.md) · [复算说明](research/VERIFICATION.md) · [后续问题](research/NEXT_TASK.md)

对[给定低矩的仿射代数集](research/moments-20261221/surface38.md)，二维雅可比猜想等价于[连通分量的相交问题](research/moments-20261221/idempotent38.md)。还可对[任一固定的参数次数](research/moments-20261221/back38.md)提出等价问题。若有反例，其对应分量的自由矩投影次数由[顶点方向和 Catalan 数](research/moments-20261221/catalan38.md)决定。**相交问题未解决，尚无一般证明或真实反例。**

对于有限高度的系数逃逸，最大根极阶严格小于分歧指数的一半，[常数最优](research/moments-20261221/sharp38.md)。在一个八次模型中，给出[运动部分的整条方程](research/moments-20261221/kummer38.md)，证明投影的[单值群为十九次对称群](research/moments-20261221/monodromy38.md)。

## 第三十七卷 · 局部实现与矩曲线

[中文论文，85 页](research/germs-20261221/book.pdf) · [排版源](research/germs-20261221/book.tex) · [与第三至五卷对照](research/germs-20261221/earlier37.md) · [复算说明](research/VERIFICATION.md) · [后续问题](research/NEXT_TASK.md)

对首一中心化的纵多项式，[局部无极点定理](research/germs-20261221/rational37.md)说明雅可比只依赖底参数且为正则单位时，两个坐标的 Laurent 系数都正则。由此，[矩曲线](research/germs-20261221/curve37.md)对最后一个矩的[一次运动分量](research/germs-20261221/section37.md)自动给多项式截面。对于纵次数 m>n≥2 且 n 不整除 m，存在这种分量就等价于存在反例。**尚未判断这种分量是否存在，二维雅可比猜想仍未解决。**

另得[整轴实现](research/germs-20261221/entire37.md)、[局部长度乘法](research/germs-20261221/multiplicity37.md)和[四重投影的长度公式](research/germs-20261221/fourmass37.md)。在 G905 的多底值假设下，证明[无穷轴参数本原](research/germs-20261221/transverse37.md)。若另有 q=2、e 为素数，则两纵导数[至少有一处公共三重根](research/germs-20261221/triple37.md)。

## 第三十六卷 · 分离尺度与双端消元

[中文论文，79 页](research/lines-20261221/book.pdf) · [排版源](research/lines-20261221/book.tex) · [独立核查入口](research/lines-20261221/audit36.md) · [复算说明](research/VERIFICATION.md) · [后续问题](research/NEXT_TASK.md)

在 G660、G716 的几何输入下，首系数基式只有一个根，且首次分成一个单根和一个重根时，较小的互素目标次数参数 [q 至少为三](research/lines-20261221/lowerbound36.md)。若有两个高重底值、无低重根、各处同为上述分拆且水平开根阶大于一，也有[相同次数下界](research/lines-20261221/several36.md)。两者均无须预设重根大小的上界。

另得[无穷轴两导数的结式阶](research/lines-20261221/resultant36.md)和[单临界根的整除定理](research/lines-20261221/local36.md)。给出[重根分裂的局部反例](research/lines-20261221/collision36.md)。后者的雅可比有零点。**二维雅可比猜想仍未解决。**

## 第三十五卷 · 重根中心与三点排除

[中文论文，74 页](research/single-20261221/book.pdf) · [排版源](research/single-20261221/book.tex) · [审查入口](research/single-20261221/review35.md) · [复算范围](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md)

本卷讨论首次分离为一单根和一重根的中间域情形。水平开根阶为一时给出[可独立核查的反例充分条件](research/single-20261221/inverse35.md)，并排除较小次数参数 [q=2](research/single-20261221/small35.md)。开根阶大于一时，用[分组留数](research/single-20261221/split35.md)限制无穷中心。若无低重根且多个高重底值均为上述分拆，则重根中心满足[一次插值](research/single-20261221/affine35.md)，从而[高重底值恰有三个不可能](research/single-20261221/exclude35.md)。

另在四次纤维参数分支，[第八阶满秩](research/single-20261221/rank35.md)将下界提高到 q≥17、p≥25。上述结论均有限定前提。**二维雅可比猜想仍未解决。**

## 第三十四卷 · 普通线之间的对称性

[中文论文，65 页](research/six-20261221/book.pdf) · [排版源](research/six-20261221/book.tex) · [审查入口](research/six-20261221/review34.md) · [验证范围](research/VERIFICATION.md) · [下一步](research/NEXT_TASK.md)

在 G660、G716 的中间域归约下，五次纤维参数的四种分拆中只剩 [(4,1)](research/six-20261221/factor34.md)。六次参数有[七行初表](research/six-20261221/lines34.md)。多底值截面引理和两组插值排除一行并限制高重底值数。对两条普通线，形式展开给出[同时对称性](research/six-20261221/symmetry34.md)及[指数二子域](research/six-20261221/subfield34.md)。

[二次与五次判据](research/six-20261221/inverse34.md)和[三次与四次判据](research/six-20261221/build34.md)给出两种反向构造。特定参数的[次数界](research/six-20261221/eight34.md)和[二次换底](research/six-20261221/basechange34.md)仍留下无限多个候选。未找到完整一般证明或真实反例。

## 第三十三卷 · 分离树的轨道与水平系数

[中文论文，57 页](research/rotation-20261221/book.pdf) · [排版源](research/rotation-20261221/book.tex) · [独立复核次序](research/rotation-20261221/audit33.md) · [验证](research/VERIFICATION.md) · [下一轮起点](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 在 G660、G716 的中间域与仿射直线纤维化下，[分支乘积](research/rotation-20261221/product33.md)把每个非终点对应到同一水平展开中的非零系数。由此得到[深度界](research/rotation-20261221/depth33.md)和[固定纤维参数后的有限直线族](research/rotation-20261221/lines33.md)。排除三次参数。四次参数必须满足[单变量微分恒等式](research/rotation-20261221/equation33.md)，五次参数保留[四种分拆](research/rotation-20261221/five33.md)。两个反向构造均有尚未解决的多项式存在性条件。

## 第三十二卷 · 补点解消树与负分离阶

[中文论文，65 页](research/trees-20261221/book.pdf) · [排版源](research/trees-20261221/book.tex) · [三条复核路径](research/trees-20261221/audit32.md) · [验证](research/VERIFICATION.md) · [下一轮起点](research/NEXT_TASK.md)

**一般二维雅可比猜想仍未解决。** 在 G660 的中间域与仿射直线纤维化条件下，不限制余式投影次数，得到[高重底值必分叉](research/trees-20261221/high32.md)、[一般纤维亏格分解](research/trees-20261221/genus32.md)和[负分离阶的逐底值严格上界](research/trees-20261221/strict32.md)。另外，对二次情形 II 用[负权判别式](research/trees-20261221/bound32.md)排除两份变化提升有相同截断的分支。[整数树定理](research/trees-20261221/gcd32.md)有两种证明，第二种已在 Lean 中验证。

## 第三十一卷 · 分裂二次投影的唯一高重底值

[中文论文，40 页](research/split-20261221/book.pdf) · [排版源](research/split-20261221/book.tex) · [依赖审查](research/split-20261221/audit31.md) · [验证](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 本卷证明一项必要条件。在二次投影的[情形 II](research/split-20261221/points31.md) 中，即使最高部的两个因子相同，所有极组也只能落在[同一个高重底值](research/split-20261221/unique31.md)。对留下的[三种首项](research/split-20261221/triple31.md)分别检查根的提升与特殊纤维的收缩重数。另有不限定投影次数的[原源极组引理](research/split-20261221/constant31.md)和[逐底值次数公式](research/split-20261221/deficit31.md)。

## 第三十卷 · 判别式与多分量坐标

[中文论文，45 页](research/discriminant-20261220/book.pdf) · [排版源](research/discriminant-20261220/book.tex) · [审查顺序](research/discriminant-20261220/audit30.md) · [验证](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

二维雅可比猜想仍未解决。在第二十八卷二次关系的**情形 I** 下，[根差与接触矩阵](research/discriminant-20261220/matrix30.md)及[平移平方和](research/discriminant-20261220/oddend30.md)给出 B=mr+1。[同轴判别式](research/discriminant-20261220/shares30.md)确定每条轴的次数。有限次坐标变换后得到[反向行列式判据](research/discriminant-20261220/criterion30.md)，尚未找到解或证明无解。另有[特征三消元证书](research/discriminant-20261220/certificates30.md)和更高次数的[剩余域解](research/discriminant-20261220/frobenius30.md)。

## 第二十九卷 · 反向构造与系数估值

[中文论文，50 页](research/reconstruction-20261220/book.pdf) · [排版源](research/reconstruction-20261220/book.tex) · [验证](research/VERIFICATION.md) · [下一轮起点](research/NEXT_TASK.md)

二维雅可比猜想仍未解决。第二十九卷从行列式方程反向恢复平面映射，给出允许多个不同根的[充分条件](research/reconstruction-20261220/general29.md)，尚无满足条件的实例。三次伴随的特定分支排除了所有 [q 模六余一](research/reconstruction-20261220/polygon29.md) 的次数。在不限特殊分量条数的二次关系情形 I 中，[结式与平方和](research/reconstruction-20261220/squares29.md) 给出 B ≥ mr+1，[等号分析](research/reconstruction-20261220/escape29.md) 给出删去真轴后的仿射平面。

## 第二十八卷 · 两条特殊分量与循环图

[中文论文，40 页](research/vertical-20261220/book.pdf) · [排版源](research/vertical-20261220/book.tex) · [证据范围](research/vertical-20261220/end28.md) · [下一轮起点](research/NEXT_TASK.md)

- 复核前卷的伸缩计数与中间正规化。在投影次数为二且小于 q、最高部为一个二次因子的情形，证明[真分歧轴的交数分配](research/vertical-20261220/allocation28.md)和[节点接触阶约束](research/vertical-20261220/nodes28.md)。
- 若特殊纤维恰有两条分量，证明删去真轴后为平面，给出[新矩形与极阶](research/vertical-20261220/poles28.md)、[首面整除](research/vertical-20261220/divisor28.md)及[循环图特征标限制](research/vertical-20261220/character28.md)。在 C=1 时得到[幂次行列式](research/vertical-20261220/power28.md)和[留数约束](research/vertical-20261220/residue28.md)。
- 在上述两分量及 r=1 的条件下，只可能 m=3 或 m=5。排除 m=3 且 q 属于 3、5、7、9、11、13 的各行，以及 m=5 且 q=3。[精确秩证书](research/vertical-20261220/rank28.md)仅覆盖列明的次数。

**一般猜想尚未解决。** 六项 Python 核对及 46 条 Lean 声明覆盖部分算术和代数步骤。

## 第二十七卷 · 终式曲线与二次关系

[中文论文，42 页](research/relations-20261220/book.pdf) · [排版源](research/relations-20261220/book.tex) · [核验范围](research/relations-20261220/end27.md) · [继续研究](research/NEXT_TASK.md)

- G517–526 对第二十六卷的辅助多项式 H 复查有理表示障碍，得到[全局最高权因子的重数公式](research/relations-20261220/product27.md)。若 V 对 C(U,H) 的次数小于 q 或 U 对 C(V,H) 的次数小于 p，则所有根组上的常数项有界性自动成立，最高部保留两个投影次数。
- G527–539 在 V 对 C(U,H) 二次且 q≥3 时，分开一个二次因子与两个一次因子。证明[判别式的限制](research/relations-20261220/genus27.md)并[排除常数首系数](research/relations-20261220/higher27.md)。单个二次因子还要求 m 为至少三的奇数，(qm−1)/2 整除 p。
- G540–544 给单因子剩余情形的[中间正规化](research/relations-20261220/surface27.md)及[局部自交例](research/relations-20261220/collision27.md)。五项精确计算、59 条 Lean 声明。书面论证仍需独立核查。

**一般猜想尚未解决。** 这些条件仍允许部分二次扩张与更高次情形。

## 第二十六卷 · 矩形余式与辅助多项式

[中文论文，51 页](research/remainders-20261220/book.pdf) · [排版源](research/remainders-20261220/book.tex) · [核验](research/VERIFICATION.md) · [未决问题](research/OPEN_PROBLEMS.md)

- G490–501 复核首次归零判据。假设有归约矩形对，低次坐标为 U，顶点为 q(A,B)，高次坐标 V 的顶点为 p(A,B)。证明[每层余式的梯形支撑](research/remainders-20261220/edges26.md)，加入[逐根主部和逐行维数限制](research/remainders-20261220/flags26.md)。
- G502–511 取 Np−Mq=1，证明 V 的 N 次幂除以 (U−s) 的 M 次幂所得的 [x 多项式部分 H](research/remainders-20261220/power26.md) 无分母，并计算[移动中心的局部商](research/remainders-20261220/quotients26.md)。
- G512–515 在上述假设下推出 [V 不属于 C(U,H)，U 不属于 C(V,H)](research/remainders-20261220/exclude26.md)。记 h 为源函数域对 C(U,V,H) 的次数，得到 [2h(p+q)<qA 及更强的整数界](research/remainders-20261220/uniform26.md)。若 B≤p+q，再得总映射次数至少 2ph。更高次的代数扩张仍未排除。
- [一般右端的长链](research/remainders-20261220/limits26.md)和局部商例子均不构成反例。一般猜想未解决。

## 第二十五卷 · 多孔覆盖与伴随分量的递推

[中文论文，56 页](research/widths-20261220/book.pdf) · [排版源](research/widths-20261220/book.tex) · [复算](research/VERIFICATION.md) · [未决问题](research/OPEN_PROBLEMS.md)

- 从任意无临界点的首坐标出发，用[单条纤维的次数界](research/widths-20261220/interpolate25.md)构造[一次矩阵](research/widths-20261220/pencil25.md)。固定一个满列秩底值，由[常数矩阵递推](research/widths-20261220/iteration25.md)区分无解、只能清分母和存在多项式伴随解。猜想等价于[到达零时是否必在第一步](research/widths-20261220/length25.md)。后者尚未证明。
- 对多个高重根的补集，按[逐孔连通数与亏格](research/widths-20261220/whole25.md)计片。在无序片对传递时，用[固定陪集](research/widths-20261220/fixed25.md)改进交数估计。
- 回查 C6–7、C16–17，给出指数六的[七列局部构造](research/widths-20261220/model25.md)及[两项式首坐标的存在判据](research/widths-20261220/testcase25.md)。局部单位条件不足以给出全局反例。

一般二维雅可比猜想仍未解决。

## 第二十四卷 · 极轴分层与临界轴的参数次数

[中文论文，57 页](research/layers-20261220/book.pdf) · [排版源](research/layers-20261220/book.tex) · [复算](research/VERIFICATION.md) · [未决问题](research/OPEN_PROBLEMS.md)

- 二重极轴按极阶逐层求首差，在独根及无序片对传递等条件下给出[分层交矩阵](research/layers-20261220/integral24.md)。高惯性时保留[循环同余类](research/layers-20261220/kernel24.md)。
- 允许首系数有多个根，计算[外盘连通部分与亏格](research/layers-20261220/genus24.md)，建立[逐节点的循环曲线](research/layers-20261220/kummer24.md)。当极轴全部真分歧且外盘次数至多三，得到[五行必要数据](research/layers-20261220/small24.md)。
- 对横截指数二至五的全局光滑轴图，推出[多项式参数的幂形](research/layers-20261220/limit24.md)。指数六时给出[局部芽](research/layers-20261220/later24.md)与[全轴形式解](research/layers-20261220/formal24.md)，说明仅靠局部条件不能作同样推广。

一般二维雅可比猜想仍未解决。

## 第二十三卷 · 无穷远截断与多条分歧像

[中文论文，48 页](research/packets-20261220/book.pdf) · [排版源](research/packets-20261220/book.tex) · [证据范围](research/packets-20261220/end23.md) · [复算](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 本卷沿一般纤维复核无穷端计数。首系数只有一个不同根时，给出[共同截断上的片数](research/packets-20261220/packet23.md)。对多条分歧像，按各轴自己的截断位置计算[交矩阵](research/packets-20261220/contact23.md)。

- 商上有二至四条长边极轴且全为二重、其余方向无真分歧、单值群在无序片对上传递时，推导至少一个有限像支不光滑。极阶和像允许不同。见[条件与初筛](research/packets-20261220/few23.md)及[八行手算](research/packets-20261220/manually23.md)。
- 在独根、零纤维无分歧的条件下，[低重根与零线对应](research/packets-20261220/low23.md)，进而排除正整数差整除当前归一重数的情形。另从首面微分方程得[有理函数次数限制](research/packets-20261220/weights23.md)。这些手证、程序和局部形式化尚不能排除一般映射。

## 第二十二卷 · 分歧轴与无穷远交数

[中文论文，69 页](research/ramification-20261220/book.pdf) · [排版源](research/ramification-20261220/book.tex) · [证据范围](research/ramification-20261220/end22.md) · [复算](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 本卷研究有限正规化上分歧轴的交数，按同一套片标号比较多条轴。另给出一个[本原覆盖的临界纤维判据](research/ramification-20261220/pencil22.md)，其证明不要求唯一分歧像。

固定目标次数比使矩形两边之和最小，再除去函数域的自同构群。如果余下的覆盖只有一条真分歧像，且经线只含换位和不动点，则本卷推导其本原参数两个导数的公因子次数至少为三。详见 [G393](research/ramification-20261220/single22.md)、[G405](research/ramification-20261220/unique22.md)、[G412](research/ramification-20261220/polygon22.md)。下界针对有限参数处切向消失的总阶。证明含几何手证和有界枚举，仍须独立复核。多像、高阶惯性及更大切向消失均未排除。

## 第二十一卷 · 极轴分离与本原单值群

[中文论文，66 页](research/orbits-20261220/book.pdf) · [排版源](research/orbits-20261220/book.tex) · [结论与证据范围](research/orbits-20261220/end21.md) · [复算记录](research/VERIFICATION.md) · [下一轮起点](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 本卷给出一条针对任一本原中间覆盖的手证，推导其单值群应含交错群。关键是找到共同局部标号下两个支撑不交的非恒等经线，结合群分类与指标定理排除例外。见 [G368](research/orbits-20261220/crossing21.md) 至 [G371](research/orbits-20261220/giant21.md)。群的限制仍容许自然交错群和对称群，论证尚待独立复查。

另推导两类无穷方向的边界不会支配同一目标分量，给出二重提升时端点与配对的联合交数检验。见 [G365](research/orbits-20261220/separate21.md)、[G376](research/orbits-20261220/hodge21.md)。[Lean 文件](research/orbits-20261220/Orbits.lean) 核验了部分代数步骤。以下按历史倒序保存各卷入口。

## 第二十卷 · 中间覆盖与矩形下降

[中文论文，72 页](research/contact-20261220/book.pdf) · [排版源](research/contact-20261220/book.tex) · [本卷结论与审查边界](research/contact-20261220/end20.md) · [验证](research/VERIFICATION.md) · [下一轮起点](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 设矩形归约后两目标的顶点为 $p(A,B),q(A,B)$，$p>q>1$ 互素，$A>B>0$。

- [矩形下降](research/contact-20261220/shrink20.md) 表明，固定 $p,q$ 后选 $A+B$ 最小的假想反例，每个真中间域上方必为[循环扩张](research/contact-20261220/cyclic20.md)。证明依赖第十八卷的纤维化，仍需独立复核。[自同构判据](research/contact-20261220/symmetry20.md) 则不需最小性。
- 对一般反例，按[中间域的两类边界](research/contact-20261220/intermediate20.md) 建立[整数矩阵与秩公式](research/contact-20261220/transfer20.md)。从源向下次数三的真中间层须有未分歧的第二类原边界，见[尖点商排除](research/contact-20261220/pole20.md)。
- 对[两图系统](research/contact-20261220/cover20.md)，求出置换群、开根后的中间域和[伴随分量的交数](research/contact-20261220/balance20.md)。[单位根引理](research/contact-20261220/unity20.md) 有 [Lean 验证](research/contact-20261220/Contacts.lean)。
- 短边六、长边三十的甲行[排除前八个整数参数](research/contact-20261220/finite20.md)。其余无限族仍开放。各章有分立假设，局部反例和有限秩证书均不能单独决定原猜想。

## 第十九卷 · 接触阶与一元多项式系统

[中文论文，96 页](research/square-20261219/book.pdf) · [排版源](research/square-20261219/book.tex) · [结论与复核范围](research/square-20261219/end19.md) · [验证说明](research/VERIFICATION.md) · [下一轮起点](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 在第十八卷矩形归约及本卷所列手证下，记两顶点为 $p(A,B),q(A,B)$，其中 $A>B>0$、$p>q>1$ 互素。

- 短边指数五的两行平方系统归约到给定首项及一个多项式的逐层判定。[特征零秩检验](research/square-20261219/ranks19.md) 排除十组整数参数，两行均须 $r\ge8$，低向一般纤维亏格至少二十四。
- 短边六经[多分量审查](research/square-20261219/strict19.md)后只余 $A=15$ 或三十，均只有一个高重根。十五可化为[一条标量恒等式](research/square-20261219/scalar19.md)，前七个整数参数[不相容](research/square-20261219/fifteen19.md)。三十有[四行方程](research/square-20261219/systems19.md)及[直接反向构造](research/square-20261219/residue19.md)。未取得满足全部条件的解。
- 任意短边可用[分组投影](research/square-20261219/discs19.md)、[余式估计](research/square-20261219/valuation19.md)、[取等条件](research/square-20261219/equal19.md)和[最优局部插值](research/square-20261219/best19.md)。高重根上各组的极阶仍须另查。

历史卷、原始材料、早期试算和失败记录均保留。

## 第十八卷 · 2026-12-19

**二维雅可比猜想仍未解决。** 本卷沿 research/20261219-rulings 续研。[中文论文 PDF](research/rulings-20261219/book.pdf) · [ctexbook 源码](research/rulings-20261219/book.tex) · [验证记录](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)。

以常数非零雅可比多项式对的两个矩形顶点 $(pA,pB),(qA,qB)$ 为记号，$A>B>0$，$p>q>1$ 且 $p,q$ 互素。第十八卷的手证给出以下分层结论。

| 范围 | 所得结果 |
|---|---|
| 光滑仿射曲面 | [G241](research/rulings-20261219/ruling18.md) 在平面支配及无零正合二形式下给出到底仿射直线的纤维化 |
| 一般归约 | [G250](research/rulings-20261219/cost18.md) 给函数域次数界，[G254](research/rulings-20261219/count18.md) 按长短轨道分摊端点和片数 |
| 短边 $B=4$ | [G257](research/rulings-20261219/four18.md) 接回 G150 的 Abel 方程 |
| 短边 $B=5$ | [G259](research/rulings-20261219/approx18.md)、[G260](research/rulings-20261219/quadratic18.md) 排查全部多根分拆，[G261](research/rulings-20261219/square18.md) 留下两组平方行列式系统 |
| 独立检查 | [G262](research/rulings-20261219/independent18.md) 从一般纤维重新构造坐标图。[G263](research/rulings-20261219/audit18.md) 说明审查边界 |

尚无满足所有条件的多项式解。五个 Python 验证程序和 46 条 Lean 局部引理只核验各自列明的命题。

## 第十七卷 · 边界极阶与亏格六

**一般二维雅可比猜想仍未解决。** 2026-12-19，分支 research/20261219-tails。[中文论文](research/tails-20261219/book.pdf) · [ctexbook 源文件](research/tails-20261219/book.tex) · [结论与前提](research/tails-20261219/end17.md) · [验证](research/VERIFICATION.md) · [继续研究](research/NEXT_TASK.md)

对复平面 Keller 映射及其对目标次数 $m\ge6$ 的中间正规化，在所列几何输入和逐项排除成立时，复合次数较高的目标坐标的一般紧纤维亏格至少为七。等次时两方都适用。没有给出统一上界。新证明链从亏格二至六逐表检查，并以加权射影闭包比较整幂消项前后的亏格。

[全负自交边界](research/tails-20261219/negative17.md)、[多接点判据](research/tails-20261219/many17.md)、[交叉重算](research/tails-20261219/audit17.md)和[不固定曲线的极点障碍](research/tails-20261219/cycle17.md)可分开核对。另有[二进初值](research/tails-20261219/local17.md)，只适用于 G150 特殊恒等式的指定分支。

## 第十六卷 · 相切截面与亏格五的余表

**一般二维雅可比猜想仍未解决。** 2026-12-19，分支 research/20261219-pencils。[中文论文](research/pencils-20261219/book.pdf) · [ctexbook 源文件](research/pencils-20261219/book.tex) · [结论与范围](research/pencils-20261219/end16.md) · [复算](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

在复平面 Keller 映射、复合次数比 $q/p$ 既约且 $1<q<p$、中间正规化对目标次数 $m\ge6$ 及 G208 的全部前提下，给出亏格五最后四条单片的排除论证。若依赖链成立，结合 G139a 可将较高方向一般紧纤维的亏格下界提高到六。该结果仍需全链独立复审，未给出一般性的亏格上界。

亏格六初筛输出 183 条记录，应用多分量条件后保留 71 条单片、80 条双片。[尾树草案](research/pencils-20261219/tail16.md)另讨论其中四条，暂未扣除。一般初值路线另有纯奇临界分支的余式草案。

## 第十五卷 · 双片排除与主线消元

**一般二维雅可比猜想仍未解决。** 2026-12-16，分支 research/20261215-forks。参阅[中文论文](research/forks-20261215/book.pdf)、[源文件](research/forks-20261215/book.tex)、[完整余表](research/forks-20261215/end15.md)和[下一轮任务](research/NEXT_TASK.md)。

从第十四卷的六行八条极阶分配出发。在复平面 Keller 映射、复合次数既约比 $q/p<1$、$q>1$、中间正规化对目标次数 $m\ge6$、较高方向的一般紧纤维亏格为五及前卷几何输入下，排除三条双片和第 16 行单片。剩第 9、13、29、34 行各一条单片。未断言这些数据可实现。

- [第 1 行](research/forks-20261215/first15.md)按桥长与有限解消秩分别归约。[第 13 行双片](research/forks-20261215/conic15.md)化到平面二次曲线。[第 16 行单片](research/forks-20261215/grid15.md)借三截面归约到[六次数域](research/forks-20261215/second15.md)及[满秩证书](research/forks-20261215/quarter15.md)。
- [圆周数界](research/forks-20261215/scale15.md)不固定亏格。另有[一般初值](research/forks-20261215/initial15.md)及两类临界约化的待审推导。
- 见[状态与证据边界](research/STATUS.md)、[命题依赖](research/PROOF_DEPENDENCIES.md)、[验证方式](research/VERIFICATION.md)和[失败记录](research/FAILED_APPROACHES.md)。以下旧卷记录保留当时的余表。

## 第十四卷 · 极线连通与分叉障碍

**二维雅可比猜想仍未解决。** 2026-12-15，分支 research/20261215-triples。阅读[中文论文](research/triples-20261215/book.pdf)、[状态](research/STATUS.md)、[依赖图](research/PROOF_DEPENDENCIES.md)、[验证](research/VERIFICATION.md)与[下一轮任务](research/NEXT_TASK.md)。

- [G198](research/triples-20261215/polar14.md) 在 G138 的中间正规化前提下得到特殊圆周总数上界。外片数 $k\ge2$ 时，$k\le\sum n_i\le2K+2$。允许任意横向指数。$K$ 只计内片和回路的亏格贡献。故 $K=0$ 时至多两片。
- [G202](research/triples-20261215/end14.md) 在 $p>q>1$、$m\ge6$、较高方向一般紧纤维亏格五的条件余表内，将九行二十条缩至六行八条。仍有五条单片和三条双片。余表既不代表一般情形，也不代表已构造的多项式。
- [G196](research/triples-20261215/graded14.md) 约束 G150 初值，另查[纯奇折点](research/triples-20261215/contact14c.md)与[临界尺度](research/triples-20261215/gap14c.md)。G150 并未覆盖全部潜在反例。

## 第十三卷 · 双片节点与平面分歧轴

**二维雅可比猜想仍未解决。** 2026-12-15，分支 research/20261215-nodes。阅读[中文论文](research/nodes-20261215/book.pdf)、[本卷余表](research/nodes-20261215/end13.md)、[证明依赖](research/PROOF_DEPENDENCIES.md)、[复算方法](research/VERIFICATION.md)与[下一轮任务](research/NEXT_TASK.md)。

在第十卷 G139b 的亏格五范围和既有几何前提下，上一卷的四十一条片分配中，本卷条件排除二十条双片和一条单片。剩九行二十条，三片十条全部保留。对特定两片分组另有[无亏格上界的必要条件](research/nodes-20261215/plane13.md)。[纯奇多项式](research/nodes-20261215/odd13.md)的次数与支集限制以 G150 初值为前提，一般映射的次数仍无此界。

以下各卷记录保留当时的行号、结论和待审状态。以有父链的最新卷及其明确列出的修正为准。

## 第十二卷 · 尖点、接触阶与边界收缩

[中文论文 PDF](research/contact-20261215/book.pdf) · [ctexbook 源码](research/contact-20261215/book.tex) · [推导与计算](research/contact-20261215) · [条件余表](research/contact-20261215/final12.md) · [复算](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 取中间正规化对目标次数 $m\ge6$，固定目标坐标使复合次数比 $q/p<1$ 既约。若较高方向一般紧纤维亏格为五，在第十卷 G139 及本卷手证等输入成立时，60 条必要分配剩 41 条，均有 $(p,q)=(3,2)$ 或 $(4,3)$，且 $m\le12$。这不说明余下数据可实现，也不对任意亏格给出上界。

- [第一百二十一行](research/contact-20261215/last12.md) 中，单支要求接触阶 27，至第九阶已矛盾。[双片节点族](research/contact-20261215/next12.md) 的排除对所述分组下任意 $q\ge3$ 成立。
- [两种极阶](research/contact-20261215/syzygy12.md) 给出一类 Laurent 多项式对的嵌入障碍。另在 [Abel 初值系统](research/seven-20261215/lift10.md) 中得到[偶下标系数](research/contact-20261215/free12.md)和[正奇次项](research/contact-20261215/rescue12.md)的二进必要条件。
- 复算入口为 [replay12.py](research/contact-20261215/replay12.py)。本卷十三项计算、十一条 Lean 声明只覆盖明列的步骤。[依赖表](research/PROOF_DEPENDENCIES.md)标明各项手证与外部输入。

## 第十一卷 · 临界轨道与 Abel 方程

[中文论文 PDF](research/abel-20261215/book.pdf) · [ctexbook](research/abel-20261215/book.tex) · [源码与证书](research/abel-20261215) · [状态](research/STATUS.md) · [下一轮](research/NEXT_TASK.md)

**一般二维雅可比猜想仍未解决。** 本卷有三项可单独核查的进展。

- [第六行的节点](research/abel-20261215/loop11.md)经立方障碍及三次曲面两种末端推导，在 G73、G137–139 等输入下排除。亏格五粗筛相应余 28 行、59 条记录。另在[横向一次的记录](research/abel-20261215/nef11.md)中排除两种首层，第三十一行剩余情形有[精确的共轭差阶](research/abel-20261215/contact11.md)。
- [次数换元](research/abel-20261215/bridge11.md)把已有排除转回 G150，要求 $n=\deg E\ge11$。在 $n=11$，三份[模 41 证书](research/abel-20261215/power11.md)把临界约化次数限制为十。[二进](research/abel-20261215/adic11.md)及[三进](research/abel-20261215/three11.md)论证给出不限次数的必要条件。没有得到实际解。
- [多种子变形](research/abel-20261215/mixed11.md)可同时使用不同横次数。以[完整标签连通性](research/abel-20261215/labels11.md)处理指数一的漏片，保留共同标记盘及共同接入条件。

以下为历史各卷。依赖条件和检验范围以[命题表](research/PROOF_DEPENDENCIES.md)和[复算记录](research/VERIFICATION.md)为准。

## 第十卷 · 七片余表与无穷接入点

[中文论文 PDF](research/seven-20261215/book.pdf) · [ctexbook 主文件](research/seven-20261215/book.tex) · [本卷目录](research/seven-20261215) · [当前状态](research/STATUS.md) · [下一轮](research/NEXT_TASK.md)

**二维雅可比猜想仍未解决。** 本卷从第九卷的六项数值出发，在所列前置结论下逐项得到矛盾。对相对目标次数 $m\ge6$ 的中间域，在指定互素次数比 $q/p<1$ 下，较高次数坐标的一般紧纤维亏格条件下界提高到五。完整证明链仍待独立审查。亏格五有二十九行初筛数据，见 [G139](research/seven-20261215/fifth10.md)。

- **可独立复查的代数问题。** [单个 Abel 方程](research/seven-20261215/completed10.md)若有满足 [G150](research/seven-20261215/lift10.md) 全部初值的复多项式解，即可按 [G148](research/seven-20261215/reverse10.md) 得到二维反例。[初值及文献核对](research/seven-20261215/abel10.md)解释了为何保留较弱的局部条件。[结式](research/seven-20261215/b2root10.md)和[齐次矩阵](research/seven-20261215/ranks10.md)排除了 $\deg E\le7$。尚无实际解，未证明所有潜在反例都能化成这一方程。
- 对不限亏格的情形，研究[真分歧轴的唯一无穷接点](research/seven-20261215/point10.md)及[特殊圆周数](research/seven-20261215/circle10.md)。单条二重真轴另见[本原截断和纤维化](research/seven-20261215/pencil10.md)及[增长限制](research/seven-20261215/growth10.md)。
- 对固定曲线，构造[不同次数的有限截断链](research/seven-20261215/tube10.md)和[同层多分量](research/seven-20261215/split10.md)。排除须保留单支、共同生成和固定内组条件。
- [十六个程序的日志](research/seven-20261215/verify.log)、[十一条 Lean 引理](research/seven-20261215/Jets.lean)及[复算说明](research/VERIFICATION.md)分别标明核验范围。

## 第九卷 · 亏格四的分歧与边界

**尚无一般证明或真实反例。** [第九卷中文研究稿，101 页](research/fibers-20261215/book.pdf) · [手证与计算](research/fibers-20261215/) · [六组未决数据](research/fibers-20261215/remaining9.md) · [依赖表](research/PROOF_DEPENDENCIES.md) · [复算](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

取 Keller 映射函数域扩张的任一中间域，包括原源函数域。相对目标次数记为 $m$。在目标坐标 $X,Y$ 下，假设消项后的次数比 $\deg(Y\circ F)/\deg(X\circ F)=q/p<1$，且 $p,q$ 互素。记一般 $X$ 纤维光滑完备模型的亏格为 $G$。

- [G118–119](research/fibers-20261215/genus9.md) 在 $m\ge6,G=4$ 时给三十七行必要数据，分片后余二十行。[G126](research/fibers-20261215/mass9.md) 从解消后的交数限制每个分歧组。[G132](research/fibers-20261215/remaining9.md) 汇合各条手证与计算，在所列输入成立时只剩 $m=7,(p,q)=(3,2)$ 的三种双片、六组数值。尚待复核，未构造相应映射。尤其要再查 [G120n–p](research/fibers-20261215/crown9.md) 和 [G121h–p](research/fibers-20261215/pair9.md)。
- [A69–71](research/fibers-20261215/trace9.md) 给出参数九的原方程行组合。[标准库验证器](research/fibers-20261215/verify_rows9.py) 在模三十七下重建 $b_9^{75}$，独立于原消元算法。特征零提升另有前提。
- [B6-20–28](research/fibers-20261215/even9.md) 处理固定六次曲线及共用截断的若干无限族，区分种子认证、变形、共同生成和整组删除。[G131](research/fibers-20261215/graphs9.md) 用有理函数复合限制两条图像的局部交数。

[常规复算日志](research/fibers-20261215/verify.log) · [最大恒等式](research/fibers-20261215/large.log) · [六条 Lean 引理](research/fibers-20261215/lean.log) · [研究状态](research/STATUS.md) · [风险记录](research/FAILED_APPROACHES.md)。

## 第八卷 · 纵纤维的亏格与六片覆盖

**一般二维雅可比猜想仍未解决。** [中文研究稿，101 页](research/boundary-20261215/book.pdf) · [全部材料](research/boundary-20261215/) · [研究状态](research/STATUS.md) · [依赖](research/PROOF_DEPENDENCIES.md) · [复算](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

本卷研究任意中间函数域，也允许取整个原源函数域。$m$ 为对目标的次数。固定目标坐标 $x$，将配套坐标 $y$ 消项，使 $\deg(y\circ F)/\deg(x\circ F)=q/p$ 为既约非整数。记 $g_x$ 为一般 $x$ 纤维的光滑完备模型的亏格。

- [纵无穷截面](research/boundary-20261215/vertical8.md)、[外部旋转](research/boundary-20261215/outer8.md)与[微分估计](research/boundary-20261215/stable8.md)给出 $m>1$ 时 $g_x\ge1$，若 $q<p$ 则 $g_x\ge2$ 的手证稿。
- **在前卷和本卷所列几何输入成立时，若 $m\ge6$ 且 $q<p$，则 $g_x\ge4$。** 亏格二只剩的[六片数值行](research/boundary-20261215/model8.md)由三次临界方程排除。亏格三的[十三行](research/boundary-20261215/next8.md)逐项分析了单外片和双外片，见 [G116b 汇总](research/boundary-20261215/third8.md)。尚无对任意亏格的排除。
- [五片独立复核](research/boundary-20261215/audit8.md)、[多条分歧曲线](research/boundary-20261215/general8.md)、[固定表五伴随](research/boundary-20261215/bend8.md)与[公因数十六分支的参数九](research/boundary-20261215/lift8.md)另有推导和可复算脚本。最大矩阵待独立完整复验。

[十五个常规脚本](research/boundary-20261215/verify.log) · [十九项 Lean 引理](research/boundary-20261215/lean.log) · [整数运算](research/boundary-20261215/native.log) · [参数九最大矩阵](research/boundary-20261215/nine.log)。

## 第七卷 · 五片覆盖与一元递推

**二维雅可比猜想仍未解决。** [中文论文，43 页](research/recurrence-20261214/book.pdf) · [本卷全部材料](research/recurrence-20261214/) · [状态](research/STATUS.md) · [依赖](research/PROOF_DEPENDENCIES.md) · [验证](research/VERIFICATION.md) · [继续研究](research/NEXT_TASK.md)

- [五次中间域](research/recurrence-20261214/checkgeo7.md)有一份待审排除稿。单真像从 18 行降至 5 行，顺逆两向独立计算[两个边界](research/recurrence-20261214/link7.md)，再用[交叉形式](research/recurrence-20261214/form7.md)排除。结论依赖前卷几何手证，不适用于仅知五整除的情形。
- [一元系统](research/recurrence-20261214/checkpivot7.md)在参数 $1\le j\le8$ 有满秩排除证书，含[权 62 的混合单项式](research/recurrence-20261214/mixed7.md)。若采用第六卷已约化且总次数公因数恰为 16 的归约，余下两总次数分别至少为 304、448。另得[素数约化下的次数界](research/recurrence-20261214/strict7.md)及[一般留数检验](research/recurrence-20261214/residue7.md)。
- 在指定曲线与前卷输入下，[两次平移](research/recurrence-20261214/checkbend7.md)补足四伴随表末余 560 组，另覆盖[五伴随中的 672 组](research/recurrence-20261214/checkbend_extra7.md)。高次数情形仍开放。

[常规复算](research/recurrence-20261214/verify.log) · [前七个参数](research/recurrence-20261214/pivot.log) · [参数八](research/recurrence-20261214/eight.log) · [十六项 Lean 检查](research/recurrence-20261214/lean.log)。主命题没有全部形式化。

## 第六卷 · 中间覆盖与无穷远的根簇

**一般二维雅可比猜想仍未解决。** [中文论文，共 47 页](research/levels-20261214/book.pdf) · [第六卷推导与源码](research/levels-20261214/) · [状态](research/STATUS.md) · [依赖](research/PROOF_DEPENDENCIES.md) · [验证](research/VERIFICATION.md) · [下一轮起点](research/NEXT_TASK.md)

- [一般 Keller 对](research/levels-20261214/lower6.md)的根簇按符号分开计算。总次数已约化且最大公因数恰为 16 时，得到[特殊纤维](research/levels-20261214/section6.md)和[四条一元恒等式](research/levels-20261214/basis6.md)。[满秩证书](research/levels-20261214/rank6.md)排除该系统的前五个参数。无界参数仍未解决。
- [中间覆盖](research/levels-20261214/budget6.md)给出仿射交点限制。[四次情形](research/levels-20261214/quarter6.md)和[两条非平行浸入分量](research/levels-20261214/audit6.md)各有待复审的排除手证，使用的曲面和单值群不同。
- [指定六次曲线的七阶表](research/levels-20261214/more6.md)在既有分类与拼合假设下累计处理 14,891,066 组四伴随选择。另有 560 组。[失败证书](research/levels-20261214/block6.md)记录了其中一条接入路径的实际阻挡。

[九个计算脚本](research/levels-20261214/verify.log)和十五项 Lean 检查（[第一组](research/levels-20261214/lean.log)、[第二组](research/levels-20261214/ends.log)）只覆盖文中注明的步骤。旧卷、原稿和历史记录保留。

## 第五卷 · 双覆盖、边界树与解析规范形

**一般二维雅可比猜想仍未解决。** [47 页中文论文](research/bounds-20261214/book.pdf) · [手稿和源码](research/bounds-20261214/) · [现状](research/STATUS.md) · [证明依赖](research/PROOF_DEPENDENCIES.md) · [复算](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

- [一般曲线](research/bounds-20261214/singular5.md)。任取两条非平行非固有值分量，其方程给出次数等于仿射交数的有限映射。交数为二时有双覆盖描述，允许奇异支。
- [两分量界](research/bounds-20261214/uniform5.md)。在完整集合恰有两条非平行浸入分量的假设下，本卷手证给出 $N\le\max(\delta_1,\delta_2)$，其中 $\delta_i$ 为仿射自交数。新末端论证尚需复审。
- [解析右等价](research/bounds-20261214/normal5.md)与[有限 Laurent 系数](research/bounds-20261214/gap5.md)。前者针对光滑源解析芽。后者给一般 Keller 对的一组可逆充分条件，并说明为何不能反用。
- [固定曲线](research/bounds-20261214/seven5.md)。在前卷分类、群作用及拼合输入下，六次七阶表的 437,989 组三伴随选择均有条件排除。高次数与四条及以上尚有遗漏。

第四卷 A16 末段有重复且前两份外和错误，见[第五卷 A20 勘误](research/bounds-20261214/audit5.md)。

## 第四卷 · 漏片权、消失环与根簇分裂

**一般二维雅可比猜想仍未解决。** [87 页中文论文](research/seven-20261214/book.pdf) · [32 章证明与计算](research/seven-20261214/) · [状态](research/STATUS.md) · [依赖](research/PROOF_DEPENDENCIES.md) · [核验](research/VERIFICATION.md) · [下一轮](research/NEXT_TASK.md)

- 对有限处正规化浸入的非固有值分量，本卷给出漏片权严格小于几何次数一半的手证。若完整集合恰有两条浸入分量，证明稿推出次数为奇数，单值群含交错群。进一步研究平行纤维的消失环与非平行时的次数上界。
- 在光滑解析芽上提出任意根簇树的实现判据。用分裂面、留数积分和整数分拆处理指定循环作用，闭式分类到横向指数八。局部实现到全局多项式映射的推理仍有缺口。
- 固定曲线的六次七阶表中，全部 9,591 个双伴随选择已给出条件性排除。原分类和有限区域拼合仍是输入。程序只认证部分代数与路径条件。

从仓库根运行 `python -B research/seven-20261214/verify.py`。本卷包含独立手审、有限核验和局部 Lean 证明，均按命题分别记录。

本仓库汇集二维雅可比猜想的三路研究材料，包括论文、计算源码、核验记录和续作工程。

## 第三卷 · 分歧支的局部实现与根分裂

**一般二维雅可比猜想仍未解决。** [37 页中文论文](research/slices-20261214/book.pdf) · [分章证明、TeX 和程序](research/slices-20261214/) · [研究状态](research/STATUS.md) · [下一轮起点](research/NEXT_TASK.md)

- 在给定局部解析条件下，提取有限个 Laurent 系数即可判定第二坐标是否存在。给出两类秩一切片的逐支实现和横向指数不超过六的局部分类。
- 手写证明将每个根簇的分裂与目标的特征指数联系起来。固定目标重数及横向指数后，即使未知边界标记次数，也得到有限上界。应用到全局次数另需前卷的边界几何与求和输入。
- 独立复核十二次解证书，处理同轨道四个相位的共同经线。指定曲线及完整分量表等条件见[依赖表](research/PROOF_DEPENDENCIES.md)。拓扑论证仍需要独立复核。

按[验证说明](research/VERIFICATION.md)在根目录运行 `python -B research/slices-20261214/verify.py`。原卷、第二卷和第三卷的证据分别保留。

## 第二卷 · 接近方程与局部切片

**二维雅可比猜想仍未解决。** 本轮从 2026-12-14 原卷出发，保留原稿及全部历史。

[24 页中文续卷](research/contact-20261214/book.pdf) · [TeX 与证书](research/contact-20261214/) · [当前结论](research/STATUS.md) · [下一轮起点](research/NEXT_TASK.md)

- 复核比较引理及接近阶界，证明固定完整截断及横次数后，归一化本原参数只有有限多组，包括非浸入情形。
- 对指定曲线的十二次接近方程，以区间证书构造至少 352 条十三阶曲线。十一阶的非零首系数固定在一般值时，至少有 704 条。这些是代数候选，尚未证明它们能出现在 Keller 映射中。
- 给出多条六次伴随分量的条件排除论证，并建立不指定目标曲线的局部 Milnor 数限制。给出秩一情形下一族有限解析芽的多项式实现。拓扑与局部输入的复核范围见[依赖表](research/PROOF_DEPENDENCIES.md)。

用下文环境执行 `python -B research/contact-20261214/verify.py`。另见[验证记录](research/VERIFICATION.md)、[进展](research/PROGRESS.md)、[未决问题](research/OPEN_PROBLEMS.md)和[失败记录](research/FAILED_APPROACHES.md)。

## 2026 年 12 月 14 日续卷

[阅读 32 页中文研究稿](baseline/JC-plane-contact-20261214.pdf) · [查看可编辑原稿和核验程序](baseline/) · [查看续研记录](research/STATUS.md)

本卷研究固定曲线 `B(s) = (s⁶+s², s⁹+3s⁵/5)` 出现在非固有值集中的必要条件，讨论无穷远展开、四阶候选分类和次数限制。第六章的次数下界依赖外部分类。一般二维雅可比猜想仍未解决。

### 从仓库继续研究

直接在仓库根目录打开项目，按 [启动说明](START.md) 和 [研究约定](AGENTS.md) 继续。论文、逐章原稿和复算程序已展开，程序会自动读取随附的前卷，无须另行上传续研包。

用 Python 3.12 在独立环境中安装依赖并复算本卷。

```sh
python -m pip install -r requirements.txt
python -B baseline/verify_project.py
```

需要复建前卷的 5,115 段辫证书时，运行 `python -B baseline/verify_project.py --rebuild-braids`。程序只核验所列计算，几何与拓扑推导仍需独立审查。

## 历史研究与发布

- [独立研究文件](research/) 可直接查阅报告、笔记和源码。
- [历史工程归档](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/releases/tag/research-archive-2026-11-24) 收录 372 份文件。解压后按 `START-HERE.md` 验证或提取所需文件。
- [历史归档公开清单](research/PUBLICATION-2026-11-24.tsv) 列出原件与公开副本的 SHA-256。
- [2026-11-25 研究增量](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/releases/tag/research-updates-2026-11-25) 收录截至第 607 次的 10 份工程 ZIP 和 1 份笔记，另附 [公开校验清单](research/PUBLICATION-2026-11-25.tsv)。
- [全部发布](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/releases) 提供历史工程和后续研究检查点。

各文档的阶段结论及其适用条件以文件正文为准。
