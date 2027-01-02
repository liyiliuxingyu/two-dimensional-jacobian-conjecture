# 续研记录

## 第一百一十四卷 · 2027 年 1 月 2 日

[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 已至 [G7807](./resonance-20270102/continued114.md)。二维雅可比猜想未解决。

| 类型 | 结论与边界 |
| --- | --- |
| 形式证明 | [G7736](./resonance-20270102/nogap114.md) 的低层兼容性含指定正特征。[G7804](./resonance-20270102/residuesfree114.md) 的全层结论限于特征零。[G7806](./resonance-20270102/chartborder114.md) 固定最高列后，剩余列未必终止。 |
| 精确计算 | [G7754](./resonance-20270102/rootnormalize114.md) 在三十一特征下归一九十九类首式，[G7773](./resonance-20270102/recompute114.md) 比对两种算法，[G7777](./resonance-20270102/repetitions114.md) 核内检查 670 个不同的非零证书。 |
| 代数排除 | [G7780](./resonance-20270102/weightedzero114.md) 的权十一矩阵迫使 $C=0$，[G7782](./resonance-20270102/targetcondition114.md) 因此排除 [G7748](./resonance-20270102/caseform114.md) 的复多项式输入。 |
| 有条件的几何排除 | [G7784](./resonance-20270102/conditionk3114.md) 的 $a_0\ge3$ 限于 [G7408](./mixed-primitives-20270102/mixedinput110.md) 所列分支及短边九。早先的无穷远归约还需独立审查。 |
| 其他图 | [G7791](./resonance-20270102/partialjac114.md)、[G7795](./resonance-20270102/secondtarget114.md) 给出一侧正则性足以传递的条件，均使用完整雅可比等式。 |
| 核验 | 四份默认脚本、44 条局部 Lean 定理与 [86 页论文](./resonance-20270102/book.pdf)。几何推论与程序构造之间仍有手写步骤。 |

## 第一百一十三卷 · 2027 年 1 月 2 日

[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 已至 [G7727](./six-layers-20270102/generalnext113.md)。二维雅可比猜想未解决。

| 类型 | 结论与边界 |
| --- | --- |
| 有限域恒等式 | [G7659](./six-layers-20270102/allclasses113.md) 的一次归一商环为 $\mathbb F_{29}[T]/(H)$，无重根且维数 99。[G7688](./six-layers-20270102/unitalgebra113.md)、[G7694](./six-layers-20270102/normdet113.md) 的七个行列式全部可逆。 |
| 由证书支持的代数排除 | [G7697](./six-layers-20270102/impossible113.md) 排除 [G7667](./six-layers-20270102/nextlow113.md) 的输入。自由量在复数域取值，未对所有未知量作整性假设。 |
| 有条件的几何排除 | [G7700](./six-layers-20270102/geometryresult113.md) 与 [G7526](./quadratic-edge-20270102/specialexclude111.md) 在 [G7408](./mixed-primitives-20270102/mixedinput110.md) 的几何限定及短边九下推出 $a_0\ge2$。仍需独立复核早先的无穷远归约。 |
| 一般线性结论 | [G7719](./six-layers-20270102/kernelbasis113.md)、[G7722](./six-layers-20270102/omitfirst113.md) 在 [G7712](./six-layers-20270102/generaljac113.md) 的域和 $1\le i<v$ 范围给出齐次核与余维一关系。图的整性并非线性算子方程的自动推论。 |
| 已核对 | 五份精确脚本、59 条局部 Lean 定理和 [86 页论文](./six-layers-20270102/book.pdf)。坐标输入与程序生成矩阵的对应仍含手写证明。 |
| 待做 | [G7727](./six-layers-20270102/generalnext113.md) 的一般非齐次条件、$(19,12)$ 的层间约束和 [G7444](./mixed-primitives-20270102/refinelow110.md) 的其他混合根等一般分支。 |

## 第一百一十二卷 · 2027 年 1 月 2 日

[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 已至 [G7647](./edge-reduction-20270102/nextscope112.md)。二维雅可比猜想未解决。

| 层次 | 当前结论 |
| --- | --- |
| 一元证明 | [G7587](./edge-reduction-20270102/algebraicexit112.md) 对线性右端证明大素数下可保持两个一次系数。[G7582](./edge-reduction-20270102/totaldegree112.md) 的反例说明高阶原点共振不可忽略。 |
| 计算支持的代数排除 | [G7605](./edge-reduction-20270102/singlefour112.md) 排除 $f^3\equiv g^4\bmod t^{19}$、次数十一和八、两者常数项一且六阶矩阵奇异。[G7600](./edge-reduction-20270102/powerbound112.md) 在模三十七的输入理想中得到 $x_8^{33}$。 |
| 条件性几何应用 | [G7606](./edge-reduction-20270102/conditionalfour112.md) 排除 [G7448](./mixed-primitives-20270102/singlechart110.md) 一高一低中 $k=4,a_0=0$。这个应用与 [G7526](./quadratic-edge-20270102/specialexclude111.md) 的短边九情形依赖不同的根集假设。 |
| 一般零参数 | [G7627](./edge-reduction-20270102/conditionals112.md) 给前两次修正的判定，未排除全部 $k$。 |
| 正参数 | [G7635](./edge-reduction-20270102/freescale112.md) 按共同缩放计首一式的类数。$(11,7)$ 有 99 类。[G7644](./edge-reduction-20270102/weightend112.md) 中五次项归一后为 495 个点，尚未处理全部低层。 |

已按 [验证记录](./edge-reduction-20270102/verify.log)重放四份脚本和 52 条局部形式定理。正文的几何输入、紧致性论证和赋值环构造尚未全程形式化。

## 第一百一十一卷 · 2027 年 1 月 2 日

[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 上的 [第 111 卷](./quadratic-edge-20270102/book.pdf) 至 [G7567](./quadratic-edge-20270102/valuationnext111.md)。二维雅可比猜想未解决。

| 结论 | 范围与证据 |
| --- | --- |
| 已给出代数排除 | [G7525](./quadratic-edge-20270102/firstblock111.md) 的两环次数、两个常数项和三层行列式系数不能共存。[G7497](./quadratic-edge-20270102/certificate111.md)、[G7517](./quadratic-edge-20270102/consistency111.md)、[G7538](./quadratic-edge-20270102/minors111.md) 有精确证书或逐项脚本。 |
| 有条件的几何应用 | [G7437](./mixed-primitives-20270102/mixedresult110.md) 的短边九与指定多首根、局部取等前提下，[G7526](./quadratic-edge-20270102/specialexclude111.md) 排除 $(3,2)$。从原矩形推得输入的步骤待独立复查。 |
| 已导出的必要条件 | 在 [G7566](./quadratic-edge-20270102/conditionalgeneral111.md) 列出的前提下，[G7563](./quadratic-edge-20270102/translatecurve111.md) 的六阶矩阵必须奇异。适用于 $a_0=0$ 的一高一低。 |
| 仍开放 | [G7567](./quadratic-edge-20270102/valuationnext111.md) 的 $k=4$、[G7526](./quadratic-edge-20270102/specialexclude111.md) 的 $(11,7)$、其余混合根集、单首根、非取等、多条分量及一般情形。 |

四份脚本与 49 条局部 Lean 定理的记录匹配。[G7542](./quadratic-edge-20270102/matrixproof111.md) 核验两张具体左逆。没有把坐标环的全部推导形式化。

## 第一百一十卷 · G7408–G7487

[论文](./mixed-primitives-20270102/book.pdf) 与 [默认重放](./mixed-primitives-20270102/replay.log) 已提交 `40f8f0a9`。没有一般证明或实际反例。

- **条件性结论**　[G7422](./mixed-primitives-20270102/singlelow110.md) 至 [G7424](./mixed-primitives-20270102/lowequality110.md) 在 $B=9$ 的混合等号情形把低重根固定为一个。[G7434](./mixed-primitives-20270102/degreeeight110.md)、[G7435](./mixed-primitives-20270102/extraquartic110.md) 排除四高一低。加上 [G7404](./root-jets-20270102/costbound109.md) 的无低重情形，[G7437](./mixed-primitives-20270102/mixedresult110.md) 仅余一高一低，尚未排除。
- **一般混合估计**　[G7442](./mixed-primitives-20270102/residueineq110.md)、[G7443](./mixed-primitives-20270102/exactatlow110.md) 得到 $D\ge-1$。[G7444](./mixed-primitives-20270102/refinelow110.md) 改进平方误差的极点计数。[G7446](./mixed-primitives-20270102/boundedmix110.md)、[G7447](./mixed-primitives-20270102/comparisons110.md) 构造在低重组有界且在每一正组有简单极的原平面多项式。
- **一高一低**　[G7448](./mixed-primitives-20270102/singlechart110.md)、[G7455](./mixed-primitives-20270102/lowchart110.md)、[G7471](./mixed-primitives-20270102/inverseratio110.md) 的三张图与 [G7473](./mixed-primitives-20270102/thirdjac110.md) 的行列式给出固定 $k,a_0$ 的系数方程。[G7482](./mixed-primitives-20270102/smallweight110.md) 说明什么样的实际解可以独立验证。[G7485](./mixed-primitives-20270102/doubleproof110.md) 的维数尚未加入非线性条件。

## 第一百零九卷 · G7328–G7407

本卷已核验的论文和默认重放提交为 `de331983`，见 [PDF](./root-jets-20270102/book.pdf)、[本卷日志](./root-jets-20270102/verify.log) 及 [重放](./root-jets-20270102/replay.log)。未获得一般性证明或真实反例。

- **手写的条件结论**　在 [G7328](./root-jets-20270102/hypothesis109.md) 的无低重、多根、每处模数三取等假设下，[G7377](./root-jets-20270102/totalderivative109.md) 只留 $(k,D)=(3,1),(4,1),(3,2)$。[G7365](./root-jets-20270102/cubicconclusion109.md)、[G7345](./root-jets-20270102/smallestquartic109.md) 和 [G7403](./root-jets-20270102/rotationsix109.md) 分别排除。撤去每处取等的假设后，[G7405](./root-jets-20270102/consistency109.md) 仍给无低重多根时 $2\delta-2\ge(R-2)B_0+R+1$。
- **形式化与计算**　[G7363](./root-jets-20270102/integeridentity109.md) 在特征零交换环中核验三个明确多项式不相容，[G7386](./root-jets-20270102/formalspan109.md) 对插值与常数行列式的多项式部分作了形式证明。[G7393](./root-jets-20270102/testfortynine109.md) 用整数表、[G7395](./root-jets-20270102/exactbasis109.md) 用有理 Gröbner 基分别验证六次式的一个必要条件。几何推导尚未全部形式化。
- **继续复核**　[G7406](./root-jets-20270102/dependencies109.md) 标明共享输入。[G7407](./root-jets-20270102/finale109.md) 先查高低混合时各原像的极点。[G257](./rulings-20261219/four18.md) 的短边四及 [G7246](./balanced-disks-20270101/gluingclass107.md) 的粘合问题未排除。

## 第一百零八卷 · G7248–G7327

论文和默认重放已到 `474a1c37`，见 [论文](./local-quotients-20270102/book.pdf)、[本卷核验](./local-quotients-20270102/verify.log) 和 [重放](./local-quotients-20270102/replay.log)。以下结论属于指定矩形假设下的手写推导，需复核前提和推理。

- [G7259](./local-quotients-20270102/threedivision108.md) 与 [G7263](./local-quotients-20270102/terminalfive108.md) 给高重根 $n=B/(g_0b_c)\ge4$，$n=4$ 要求实际 $B=4$。[G7276](./local-quotients-20270102/divisibilityexit108.md) 和 [G7285](./local-quotients-20270102/highthree108.md) 给 $L_c>B_0$ 及两处以上高重根的 $\delta\ge3$。
- [G7294](./local-quotients-20270102/sumdrops108.md) 至 [G7299](./local-quotients-20270102/unramifiedchild108.md) 不逐点识别两种树，改用总量和下降值。局部取等时尺度大于一的分裂排成一条严格约去的路径。模数三的参数见 [G7303](./local-quotients-20270102/modulusthree108.md)。一高一低的特例见 [G7306](./local-quotients-20270102/lowthree108.md)。
- [G7314](./local-quotients-20270102/highratio108.md) 至 [G7326](./local-quotients-20270102/centeredjets108.md) 给同类多根条件下的次数及原函数限制。四次偶式上的中心反射尚不能直接给目标反射。$R=k=3$ 和 $R>k$ 仍待研究。

无一般性解答或真实反例。[本卷检查](./local-quotients-20270102/verify.py)覆盖四个脚本和 72 条局部定理，未形式化全部几何论证。

## 2027 年 1 月 2 日 · 第一百零七卷

**开放**　[本卷论文](./balanced-disks-20270101/book.pdf) 覆盖 G7168 至 G7247。已完成一轮条件推导和局部复算，尚无一般证明或实际反例。

**分歧差**　[G7172](./balanced-disks-20270101/normalizeddefect107.md) 证明 [G7061](./paired-branches-20270101/indexdefects105.md) 的 $\Delta$ 被 $g_0$ 整除。记 $\delta=\Delta/g_0$。[G7217](./balanced-disks-20270101/graphformula107.md) 按曲面极支撑树给非负分解，[G7240](./balanced-disks-20270101/regional107.md) 给每个底值单独的亏格和回路贡献。令 $R_+$ 为 $A_c>B$ 的不同高重根数，$R$ 为全部不同有限根数。[G7242](./balanced-disks-20270101/additive107.md) 得
$$
  \delta\ge1+(R-3)B_0/3+R_+B_0/24,\qquad B_0=B/g_0.
$$
[G7229](./balanced-disks-20270101/heavier107.md) 给 $B_0\ge3$，[G7237](./balanced-disks-20270101/smalllast107.md) 给 $B_0=3$ 时 $\delta\ge\max(2,R)$。所以 $\delta\le1$ 要求 $B_0\ge4$ 且 $R\le2$。

**有界多项式**　[G7183](./balanced-disks-20270101/firstlevel107.md) 给常数或单生成元的二分，[G7184](./balanced-disks-20270101/residualgenus107.md) 给生成元一般纤维的亏格 $\delta$。[G7191](./balanced-disks-20270101/cokernel107.md) 精确记录原盘与新盘条件的余核。[G7201](./balanced-disks-20270101/genusone107.md) 在差一、所有 $Z=1$ 且 $N\ge s$ 时给第一层原盘满纵次，[G7203](./balanced-disks-20270101/exactsplit107.md) 给实际亏格。两套盘的存在性不可混用。

**验证**　[核验](./balanced-disks-20270101/verify.log) 和 [本卷重放](./balanced-disks-20270101/replay.log) 的范围见[验证记录](VERIFICATION.md)。几何整性、赋值中心、交数和线丛提升仍按手写证明管理。

## 2027 年 1 月 1 日 · 第一百零六卷

**开放**　[本卷论文](./graded-sections-20270101/book.pdf) 覆盖 G7088 至 G7167，无一般证明或真实反例。下述全局结果为手写条件推导。

**分歧取等**　设 [G7061](./paired-branches-20270101/indexdefects105.md) 的 $\Delta=0$。[G7149](./graded-sections-20270101/straightlift106.md) 在高度 $1/g_0$ 逐次消去 $Zj<nN$ 的位置，[G7150](./graded-sections-20270101/shrunken106.md) 给每条正中心轨道上的点数 $f_O=\gcd(m_O/g_0,z_O/g_0)$，[G7151](./graded-sections-20270101/universalpencil106.md) 得特选多项式的有理一般纤维。[G7161](./graded-sections-20270101/twoprimitive106.md) 证明 $f_O=1$ 的正轨道至多两个，[G7164](./graded-sections-20270101/everyroot106.md) 证明 $a(x)$ 至多有两个不同根。因此任一计数达到三便有 $\Delta\ge1$。尚未排除取等。

**独立路线**　[G7091](./graded-sections-20270101/polesbasis106.md)、[G7095](./graded-sections-20270101/parameterplane106.md) 从一个简单极取得双有理参数。[G7112](./graded-sections-20270101/detplane106.md) 对缺失曲线给二形式的完整因式分解。[G7136](./graded-sections-20270101/zerodifference106.md) 在额外假设 $z_O=g_0,\ D>0$ 下另证轨道数上界。[G7140](./graded-sections-20270101/nonintegral106.md) 的根处整数留数障碍不使用 $\Delta=0$。

**验证**　[局部核验](./graded-sections-20270101/verify.log)、[本卷重放](./graded-sections-20270101/replay.log) 均已通过。第 10 至 98 卷历史整链和第 99 至 103 卷分段重放按[实际区间](VERIFICATION.md)保留。

## 2027 年 1 月 1 日 · 第一百零五卷

**开放**　[本卷](./paired-branches-20270101/book.pdf) 覆盖 G7008 至 G7087，尚无完整证明或真实反例。

**普通矩形**　[G7032](./paired-branches-20270101/diskspace105.md) 用所有末组定义局部条件。[G7052](./paired-branches-20270101/rationalweight105.md) 从这些上界推出纵次至多 $tB$，[G7053](./paired-branches-20270101/extension105.md) 在 $0\le t<u$ 时得到限制同构。在 $t=u$ 时恰多一维核。[G7061](./paired-branches-20270101/indexdefects105.md) 推导 $H-J-G_*+2g_0$ 为非负偶数，[G7078](./paired-branches-20270101/genusidentity105.md) 给达到纵次上界的元素的亏格式。[G7086](./paired-branches-20270101/rationalpencil105.md) 进一步使用分歧等号和每条正轨道的归一单位条件。尚未证明它们总成立。

**仿射对称分支**　[G7006](./conjugate-differences-20270101/largefour104.md) 的五次并列由 [G7011](./paired-branches-20270101/tiearithmetic105.md) 和 [G7016](./paired-branches-20270101/areaexact105.md) 排除，[G7007](./conjugate-differences-20270101/splitfour104.md) 的双重方向由 [G7022](./paired-branches-20270101/paireddivided105.md) 排除，[G7029](./paired-branches-20270101/centralinteger105.md) 不假定唯一底值即排除阶三。[G7031](./paired-branches-20270101/thirdconclusion105.md) 推至 $B\ge2e+5$，仍有实际对称的前提。

**验证**　[本卷核验](./paired-branches-20270101/verify.log) 和 [本卷重放](./paired-branches-20270101/replay.log) 已通过。第 10 至 98 卷整链与第 99 至 103 卷分段运行仍按[原始范围](VERIFICATION.md)记录。

## 2027 年 1 月 1 日 · 第一百零四卷

**开放**　[本卷](./conjugate-differences-20270101/book.pdf) 覆盖 G6928 至 G7007。没有完整证明或真实反例。

**一般情形的手写推导**　[G6928](./conjugate-differences-20270101/traceaudit104.md) 至 [G6929](./conjugate-differences-20270101/derivativeaudit104.md) 直接核对中间域迹。[G6943](./conjugate-differences-20270101/finitecriterion104.md) 给一元逆根相位的有限检验。[G6979](./conjugate-differences-20270101/triplerange104.md) 由实际极阶与分歧项合算，在矩形 $B\le3(u+v)$ 时得到 $2g_F-2+2uB\le2(uB-1)m/v$，其中 $(u,v)$ 可交换。更大的短边仍有 [G6975](./conjugate-differences-20270101/losscoefficient104.md) 的损失项。

**对称情形**　[G6994](./conjugate-differences-20270101/rotationplusfour104.md) 在 [G6847](./rotating-centers-20270101/nextrotation102.md) 的条件下推出 $B\ge2e+4$，偶数阶时至少 $2e+5$。等号在 $e\ge5$ 时只余大中心简单轨道和半数原线根的双重轨道。$e=3$ 尚未完成归约。

**验证范围**　本卷复算通过。前面的第 10 至 98 卷整链及第 99 至 103 卷逐卷记录可查。两次更新后的整链尝试中断，详见[验证记录](VERIFICATION.md)。

## 2027 年 1 月 1 日 · 第一百零三卷

**开放**　尚无一般证明或真实反例。[本卷](./simple-directions-20270101/book.pdf) 覆盖 G6848 至 G6927。

**条件性手写结果**　[G6842](./rotating-centers-20270101/nextfamilies102.md) 的四种首面在等号 $B=2e+2$ 下均导出矛盾。最后排除的第一行所需的双层根组提供两个低次数函数，用小次数与亏格冲突。见 [G6906](./simple-directions-20270101/firstgone103.md)。这里必须有直线上的实际仿射对称。

**一般性手写结果**　[G6911](./simple-directions-20270101/anyaux103.md) 在 $N\nmid M$ 时给出辅助有理函数的纵次充分条件 $\gcd(N,b)\mid M$。[G6922](./simple-directions-20270101/shortplus103.md) 在矩形归约中把 $d_F\le m/v$ 推到 $B\le p+q+2$。[G6924](./simple-directions-20270101/allsizes103.md) 在更大短边保留显式损失系数。没有推出所有整数参数均矛盾。

**核对范围**　[G6907](./simple-directions-20270101/warncases103.md) 记录一次符号错误及改正。[G6926](./simple-directions-20270101/tracetrials103.md) 区分乘法矩阵、斜率样本与一般证明。见[验证日志](VERIFICATION.md)。第十至一百零二卷全递归本次另行运行，结论按实际退出及摘要登记。

## 2027 年 1 月 1 日 · 第一百零二卷

- **现状**　二维雅可比猜想开放。本卷只在 [G6769](./rotating-centers-20270101/rotationsetup102.md) 的非平凡仿射对称存在时对一般潜在反例加以限制。
- **手写推导**　[G6771](./rotating-centers-20270101/eigenmate102.md) 通过目标剪切使伴随坐标为同一旋转的特征向量。中心有极时必须沿长底，[G6784](./rotating-centers-20270101/globalorders102.md) 迫出首次次数比改变。[G6790](./rotating-centers-20270101/branchnotsmooth102.md) 得奇异像支，[G6806](./rotating-centers-20270101/globalmatching102.md) 给最深匹配端所在分量的两项下界。
- **条件界**　[G6812](./rotating-centers-20270101/sumorbit102.md) 在目标极点改进覆盖次数上界。[G6837](./rotating-centers-20270101/twobound102.md) 至 [G6839](./rotating-centers-20270101/nextresidue102.md) 给 $B\ge2e+2$，证明独立于最深端的个数。[G6842](./rotating-centers-20270101/nextfamilies102.md) 的四行属于待处理的必要数据。
- **可复核范围**　[论文](./rotating-centers-20270101/book.pdf)共 86 页。四份精确脚本及 45 条局部 Lean 定理重放相符，几何推导未整体形式化。第十至九十八卷原生递归退出零，历史与新增验证分列于[验证记录](VERIFICATION.md)。

## 第一百零一卷状态 · G6767

**无一般证明或真实反例。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 开放。[本卷中文论文](./quadratic-bases-20261231/book.pdf) 86 页。以下是需继续独立复核的手证。

* [G6691](./quadratic-bases-20261231/bracketorder101.md) 更正左括号导数的符号，保留 [G6667](./vertical-centers-20261231/gapbetween100.md) 的次数界。[G6692](./quadratic-bases-20261231/centertrace101.md) 至 [G6696](./quadratic-bases-20261231/chartchoice101.md) 给任意底次数至少二时的去迹、留数和可见平面图。
* [G6717](./quadratic-bases-20261231/excludedtwo101.md) 排除最大无分歧开集为平面时的二次独立底。[G6718](./quadratic-bases-20261231/gapthree101.md) 把全轴真分歧、有真中间域时的下界提高到 $3A_I-2B_I$。[G6740](./quadratic-bases-20261231/onecritical101.md) 排除任意次数下的一般纤维单临界点。
* [G6741](./quadratic-bases-20261231/directpair101.md) 至 [G6745](./quadratic-bases-20261231/integralshortcut101.md) 直接处理原多项式对，不用中间域。结果要求一般纤维上的导数只有一个不同根，因而未解决多临界点情形。
* [G6749](./quadratic-bases-20261231/manydegrees101.md) 从已给无分歧补轴实现任意单临界次数。[G6757](./quadratic-bases-20261231/monodromyformula101.md)、[G6760](./quadratic-bases-20261231/fixedgroup101.md) 算出相应模型的群。只有函数域数据不能说明反例存在。

## 第一百卷状态 · G6687

**没有一般证明或真实反例。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 保持开放。[论文](./vertical-centers-20261231/book.pdf)共 86 页。本卷主要结论均为有明确假设的手证，尚未完整形式化。

* [G6609](./vertical-centers-20261231/regularcenter100.md) 判定双图模型中心线的正则性。[G6611](./vertical-centers-20261231/addedline100.md) 至 [G6618](./vertical-centers-20261231/signedcenter100.md) 在不能正则延拓时追踪新增直线。
* [G6645](./vertical-centers-20261231/intrinsic100.md) 给定纯换底扩张的平面图分类，[G6656](./vertical-centers-20261231/badsemigroup100.md) 与 [G6658](./vertical-centers-20261231/nobad100.md) 给可能次数的两类判据。
* [G6664](./vertical-centers-20261231/descentaffine100.md) 在任意非平凡层得到仿射无分歧开集。底相关时短边相等，独立时短边至少达到下层长边。[G6677](./vertical-centers-20261231/shortequiv100.md) 的一次情形等价允许更换反例。
* [G6683](./vertical-centers-20261231/chooseany100.md) 把各层短边与平面反例的最小短边比较。全部补轴均真分歧时有 $B_L\ge2A_I-B_I$，须有 $K\subsetneq I\subsetneq L$。本原情形未排除。

## 第九十九卷状态 · G6607

**仍无一般证明或实际反例。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 保持开放。[本卷论文](./double-origin-20261231/book.pdf)共 86 页。以下是条件手证，关键几何论证未全部形式化。

* [G6533](./double-origin-20261231/residuezero99.md) 用正合性排除简单极项。[G6542](./double-origin-20261231/excludedouble99.md) 证明重根模型的辅助多项式 $R$ 一次。[G6546](./double-origin-20261231/conicsecond99.md) 的二次曲线模型中非零平移给 $\deg R>1$，[G6548](./double-origin-20261231/onenode99.md)–[G6553](./double-origin-20261231/polebranch99.md) 求出一个横截二重点及任意亏格伴随方程的原函数。
* [G6567](./double-origin-20261231/poleequiv99.md)、[G6569](./double-origin-20261231/ratioboundary99.md) 双向核实二阶补轴的存在性及次数比。[G6570](./double-origin-20261231/literature99.md) 标明已有三次映射的文献出处。
* [G6571](./double-origin-20261231/higher99.md)–[G6585](./double-origin-20261231/highrectangle99.md) 在额外的纵向二次、两种符号条件下确定域嵌入标准式和反向平面映射。[G6591](./double-origin-20261231/starcoeff99.md)–[G6593](./double-origin-20261231/primitiveclass99.md) 得 $c_F=2m$ 与 $\sigma_F=r_F=2m-2$。
* [G6597](./double-origin-20261231/evenonly99.md)–[G6600](./double-origin-20261231/evenrealize99.md) 的严格有限下降只能为偶 $m$ 的对合商。[G6604](./double-origin-20261231/rotations99.md)、[G6606](./double-origin-20261231/blocklattice99.md) 的单值群与域列表不涵盖任意中间域塔。

本卷五份精确脚本、五份 Lean 文件共 42 条局部定理复算一致。历史重放另见[验证](VERIFICATION.md)。

## 第九十八卷状态 · G6527

**暂无一般证明或真实反例。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 保持开放，[中文论文](./conjugate-intersections-20261231/book.pdf)共 86 页。以下均为条件手证，整体尚待独立审查。

* [G6451](./conjugate-intersections-20261231/sumrow98.md)、[G6454](./conjugate-intersections-20261231/centers98.md) 用交数行和及正交投影比较不同子域，[G6462](./conjugate-intersections-20261231/fourfields98.md) 的四域式要求相应子群可交换相乘。[G6465](./conjugate-intersections-20261231/pairtypes98.md) 另按有限参数相交计数。
* [G6473](./conjugate-intersections-20261231/maxnormal98.md) 给每个下层域在原域内的最大正规上层。[G6485](./conjugate-intersections-20261231/boundarycompare98.md) 至 [G6491](./conjugate-intersections-20261231/ranksmall98.md) 区分两种取等。[G6496](./conjugate-intersections-20261231/lineargraph98.md) 的三类解消图为必要条件。
* [G6504](./conjugate-intersections-20261231/wholeplane98.md)、[G6515](./conjugate-intersections-20261231/exactshift98.md) 从假想无分歧输入得到多项式三次模型及唯一例外平移。[G6518](./conjugate-intersections-20261231/ringcondition98.md) 把该类存在性归到两个环的交，[G6521](./conjugate-intersections-20261231/leadingprice98.md) 给首项整除。[G6526](./conjugate-intersections-20261231/symmetrytest98.md) 中的换片可能只存在于新映射上。

5 份精确脚本、30 条局部 Lean 声明和本卷重放均已核对。第 10 至 94 卷有递归记录，第 95 至 97 卷有独立衔接记录，详见[验证](VERIFICATION.md)。

## 第九十七卷状态 · G6447

**仍无一般证明或真实反例。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 保持开放。[论文](./companion-contacts-20261231/book.pdf)含 80 章。以下为待独立复核的手证。

1. [G6368](./companion-contacts-20261231/valuationaudit97.md) 至 [G6371](./companion-contacts-20261231/cutreview97.md) 回查上卷的四个输入。[G6375](./companion-contacts-20261231/orientedgerm97.md) 在光滑着落支按有向参数对分配局部次数。原函数可在有限参数有极点。
2. [G6377](./companion-contacts-20261231/coefficientimage97.md) 至 [G6386](./companion-contacts-20261231/selfdegree97.md) 对没有一元不变量的中间域构造极化曲面。[G6393](./companion-contacts-20261231/threeweights97.md) 给出解消上相邻极阶总和三。[G6404](./companion-contacts-20261231/twosingular97.md) 将奇点限制到两处，[G6408](./companion-contacts-20261231/matrixmod97.md) 对原目标给出一个行列式同余。
3. [G6410](./companion-contacts-20261231/degreeinequality97.md) 给纵次数增长下界。[G6416](./companion-contacts-20261231/firstnormal97.md) 给首一式的一次尾系数消失。[G6427](./companion-contacts-20261231/pairindex97.md) 用二重平面和导子排除只新增一对横截参数的下降，要求辅助多项式非一次且上层 $[L:F]>E$。
4. [G6435](./companion-contacts-20261231/cusppolynomial97.md) 仍允许二次分量、二次分母有重根和多项式三次。后一种由 [G6440](./companion-contacts-20261231/uniqueroot97.md) 至 [G6445](./companion-contacts-20261231/excludeone97.md) 得 $k=3a,m=E=2a,a\ge2$，另有平移项限制。未断言这些条件可实现。
5. [验证](VERIFICATION.md)列出三份精确脚本、二十条局部 Lean 定理和历史重放状态。曲面、覆盖及几何等号分析尚未形式化。

## 第九十六卷状态 · G6367

**一般证明和真实反例均未取得。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 保持开放，[本卷论文](./conjugate-traces-20261231/book.pdf)含 80 章。以下为待独立复核的手证。

1. [G6298](./conjugate-traces-20261231/firstcorner96.md)、[G6303](./conjugate-traces-20261231/firstnonconstant96.md) 在辅助多项式非一次时给出两种相同的局部次数 $\min(k,E)$，$k$ 是原域在中间域上的次数，$E$ 为长边横截指数。[G6310](./conjugate-traces-20261231/norational96.md) 强化一元底判据，[G6312](./conjugate-traces-20261231/criticalcyclic96.md) 排除最小反例中的 $k=E$。一次情形只得到 [G6317](./conjugate-traces-20261231/linearinvariant96.md) 的自同构交。
2. [G6322](./conjugate-traces-20261231/retainedfine96.md) 说明下层保留完整细前缀时 $m=k$。[G6325](./conjugate-traces-20261231/lossformula96.md) 另处理更早省项。[G6331](./conjugate-traces-20261231/paramends96.md) 按指定片逐支区分高重常数与普通极限。
3. [G6335](./conjugate-traces-20261231/evenconductor96.md) 将分母的纵次数写成有限正规化余长的两倍，[G6338](./conjugate-traces-20261231/noverticalline96.md) 排除竖线。[G6343](./conjugate-traces-20261231/incidentorder96.md) 的有序对应只在角点固定域以下。[G6350](./conjugate-traces-20261231/generatedsubgroup96.md) 给出稳定子的生成元。
4. [G6358](./conjugate-traces-20261231/fourcycle96.md) 的二阶零点在所选的三倍增长节点给出四轮换。[G6361](./conjugate-traces-20261231/arithmeticlimit96.md) 保留 $3:2$ 时两组通过的整数。[G6364](./conjugate-traces-20261231/highcharge96.md) 由有理微分得到逐因子高重根，[G6366](./conjugate-traces-20261231/rankordinary96.md) 的更强次数界需要较低层没有高重常数片。
5. [验证](VERIFICATION.md)列出 4 份精确脚本、30 条 Lean 局部定理及历史重放状态。整体覆盖、赋值和解析手证未形式化。

## 第九十五卷状态 · G6287

**一般情形开放。** [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 仍是独立分支。[本卷论文](./omitted-exponents-20261231/book.pdf)含 80 章。以下为待整体复核的手证结果。

1. [G6212](./omitted-exponents-20261231/orbitm95.md) 得到每个盘外轨道的整数在非平凡商层逐一保留。[G6214](./omitted-exponents-20261231/uniqueprimitive95.md) 的最小域对给定的函数域扩张唯一，没有把所有中间域排成链。
2. [G6227](./omitted-exponents-20261231/cutformula95.md)、[G6228](./omitted-exponents-20261231/annularlabels95.md) 以正宽度树给出活动片数和整轮换。[G6230](./omitted-exponents-20261231/deficit95.md) 的四项非负差排除省项处普通单零、空零方向、普通负组及未分裂的穿过段。短边临界情况另用 [G6232](./omitted-exponents-20261231/rootlevel95.md)。
3. [G6256](./omitted-exponents-20261231/markedcount95.md) 指定一个可能无分歧的点，[G6257](./omitted-exponents-20261231/markedimage95.md) 得到多项式分解。[G6266](./omitted-exponents-20261231/genuine95.md) 只恢复局部首面。[G6274](./omitted-exponents-20261231/largeroot95.md)、[G6275](./omitted-exponents-20261231/retainedtest95.md) 使所有保留的增长均为二时不能再提前停止。其他增长尚未排尽。
4. [G6282](./omitted-exponents-20261231/polynomialfield95.md)、[G6283](./omitted-exponents-20261231/tracepair95.md) 给一元多项式底与显式迹坐标。辅助多项式非一次时，[G6284](./omitted-exponents-20261231/uniqueaxis95.md)、[G6285](./omitted-exponents-20261231/firstpole95.md) 分清次数等于或超过长边横截指数时的情形。[G6286](./omitted-exponents-20261231/lowestlost95.md) 还未把临界有理函数提升到整个中间域。
5. [验证](VERIFICATION.md)记录 4 份精确计算、39 条 Lean 局部定理及历史重放。完整的曲面、覆盖和赋值论证尚未整体形式化。

## 第九十四卷状态 · G6207

**开放问题。** 已在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 续写[第九十四卷](./residual-sheets-20261231/book.pdf)，不合并。当前主要成果为假想反例的必要条件。

1. [G6129](./residual-sheets-20261231/finitecost94.md)、[G6130](./residual-sheets-20261231/sharedcubic94.md) 分别限制多共轭和单共轭的同层补充行。[G6137](./residual-sheets-20261231/rultwo94.md) 至 [G6138](./residual-sheets-20261231/rulall94.md) 在 [G6112](./corner-valuations-20261231/matrixbase93.md) 的片对传递等假设下把所选行的下界加强为 $M\ge a+4$。
2. [G6143](./residual-sheets-20261231/allcritical94.md) 的伴随下界和 [G6154](./residual-sheets-20261231/strictboundary94.md) 的严格交数投影适用于一般中间层。[G6186](./residual-sheets-20261231/zeroalso94.md) 进一步包含自交取零情形，[G6188](./residual-sheets-20261231/suffixtransport94.md) 由此追踪各前缀盘的活动轨道。
3. [G6183](./residual-sheets-20261231/fractional94.md) 的整指数排除使用全部三类原层局部图。[G6184](./residual-sheets-20261231/fracnormal94.md) 是对高次伴随分量的群论要求，不能由此推出某个指定高次分量单独传递。
4. [G6190](./residual-sheets-20261231/lastorbit94.md) 的末盘返回是一个整轮换。[G6195](./residual-sheets-20261231/lastbound94.md) 给最后分母与盘外整数之间的严格界。[G6199](./residual-sheets-20261231/periodtypes94.md) 的共同周期只处理单次增长。[G6204](./residual-sheets-20261231/noequal94.md) 的重叠还要求无早层。须另研究多次增长和有零中心真像的情形。
5. [验证](VERIFICATION.md)列出 4 份精确计算及 37 条局部 Lean 定理。完整的曲面交数、无穷端图和单值论证均未整体形式化。

## 第九十三卷状态 · G6127

**一般问题开放。** 在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 原分支上续研，未合并。主文为[第九十三卷](./corner-valuations-20261231/book.pdf)。

1. **一般代数手证。** [G6060](./corner-valuations-20261231/cornerbasis93.md) 在角点权 $0\le\rho\le1$ 计算所有目标多项式的次数。[G6066](./corner-valuations-20261231/layerpolar93.md) 至 [G6071](./corner-valuations-20261231/once93.md) 读出正幂部分、负次首差和提升盘。进入三次短式需要最小层整数或另行给定该短式。
2. **局部曲线及拓扑。** [G6080](./corner-valuations-20261231/fifthmodel93.md) 的本原模型有次数十、十五及四次余式。[G6094](./corner-valuations-20261231/noright93.md)、[G6099](./corner-valuations-20261231/outside93.md) 和 [G6100](./corner-valuations-20261231/applylayers93.md) 排除两种分别固定图线的真分歧集合。[G6101](./corner-valuations-20261231/normalclosure93.md) 约束额外经线的正规闭包，多个图线同时出现尚未排除。
3. **复核与新范围。** [G6104](./corner-valuations-20261231/tailcompare93.md) 补足非整倍数比较中的尾项。[G6108](./corner-valuations-20261231/positiveproof93.md) 给出覆盖连续参数区间的正系数证书。[G6111](./corner-valuations-20261231/quarticresult93.md) 直接恢复一个低次例外。
4. **两组交数。** [G6117](./corner-valuations-20261231/diagonal93.md) 和 [G6124](./corner-valuations-20261231/vertexproof93.md) 分别用片对和单片。[G6125](./corner-valuations-20261231/saturatedcost93.md) 处理用尽剩余片的补充行。[G6126](./corner-valuations-20261231/cubictail93.md) 当 $a=3,5$ 时，分别给多共轭伴随分量至少十九和七十七的共轭数下界。仍缺少普遍上界。
5. [核验记录](VERIFICATION.md)区分七份精确脚本、49 条 Lean 局部定理与待独立复核的整体手证。

## 第九十二卷状态 · G6047

**一般问题开放。** 当前分支延续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，未合并。主文为 [第九十二卷](./critical-products-20261231/book.pdf)。

1. **手证完成，待继续独立核对。** [G5988](./critical-products-20261231/minimalring92.md) 在 $q\ge3$ 排除高倍数上的 $q$ 次元。[G5997](./critical-products-20261231/linearq292.md) 和 [G6004](./critical-products-20261231/firstwrongclass92.md) 处理 $q=2$。[G6006](./critical-products-20261231/quadraticresult92.md) 合并并给出唯一高倍数模型。该命题针对复数域、本原参数及约简次数两端大于一。
2. **一般必要条件和有限排除。** [G6018](./critical-products-20261231/criticalid92.md) 的恒等式要求坐标环含 $m$ 次元且 $d=2$。[G6026](./critical-products-20261231/nearupper92.md) 的 $qh<m\le(q+2)h+1$ 来自最高层的微分算子，另有 $(2,3)$ 情形。有限计算到 [G6030](./critical-products-20261231/fortycases92.md)，不能外推至任意 $q$。
3. **复查及条件性提升。** [G6031](./critical-products-20261231/insideoutside92.md) 至 [G6037](./critical-products-20261231/overlapquotient92.md) 重建上卷绕数和标记。[G6039](./critical-products-20261231/entirequot92.md) 保留单轴盘全部临界值。[G6043](./critical-products-20261231/cosetbalance92.md) 约束同一轴的其他上层原像。[G6046](./critical-products-20261231/allfirstnegative92.md) 使一个盘的指数二条件延伸到同截断共轭。
4. 四份精确计算和 44 条 Lean 局部定理的边界见[验证](VERIFICATION.md)。历史递归和本卷默认重放分别记录。

## 第九十一卷 · G5888–5967

**尚无一般证明或反例。** [中文论文](./triangle-families-20261231/book.pdf) · [结论范围](./triangle-families-20261231/scope91.md) · [依赖](PROOF_DEPENDENCIES.md) · [下一步](NEXT_TASK.md)

| 手证结论 | 必须保留的假设 |
|---|---|
| [G5893](./triangle-families-20261231/repeated91.md) 的三斜率模型唯一，[G5917](./triangle-families-20261231/nobranch91.md) 的表示平凡 | 三次投影与四次高度，后者要求结点处两支经线支撑不交，且只删去三角形。 |
| [G5906](./triangle-families-20261231/twomembers91.md) 的五次族至多两成员 | 改变 $y^3-3P(x)y-Q(x)$ 的斜率和截距，$\deg Q=5,\ \deg P\le3$。含相同斜率。 |
| [G5952](./triangle-families-20261231/fineblock91.md) 在 $o(|x|^{1/n-1})$ 内有不交换经线 | [G5938](./triangle-families-20261231/markedcycle91.md) 指定浸入分量、有自交、单值群本原。一般传递层通过检验时得到块系。 |
| [G5955](./triangle-families-20261231/realdouble91.md) 原层每个相关覆盖部分至少有两个临界值 | 指定浸入像在本原商所有真像中层号最大。[G5957](./triangle-families-20261231/primitivefilter91.md) 要求第二轴点本身也投到分歧点。 |
| [G5958](./triangle-families-20261231/largesplit91.md) 在 $o(|x|^{1/n})$ 内逐轴有不交换经线 | 同样的浸入和相遇条件，允许单值群非本原。 |
| [G5966](./triangle-families-20261231/seventhvector91.md) 七个向量不可能都在六维空间内 | [G5961](./triangle-families-20261231/previousbasis91.md) 至 [G5967](./triangle-families-20261231/scope91.md) 的次数、非常混合项及环生成条件。 |

整卷重放通过。Lean 核验局部恒等式、置换与有限集推理，未形式化联合补群、指标定理或全部近似根论证。

## 第九十卷 · G5808–5887

**尚无一般证明或反例。** [中文论文](./cubic-minors-20261231/book.pdf) · [范围](./cubic-minors-20261231/scope90.md) · [依赖](PROOF_DEPENDENCIES.md) · [下一步](NEXT_TASK.md)

| 结论 | 适用条件和状态 |
|---|---|
| 迹对偶精确给出导子 | [G5810](./cubic-minors-20261231/conductor90.md) 从两组幂基直接证明，[G5811](./cubic-minors-20261231/lengthcheck90.md) 给出整除逆命题的反例。 |
| 临界曲线上 $R(T)-x$ 至多两个简单零点迫使 $\deg R\le6$ | [G5822](./cubic-minors-20261231/sixbound90.md) 要求 $P$ 非常数、无重根，且 $3\deg P<2m$。不要求次数为奇数。 |
| 三次取值时只可能有一次图 | [G5839](./cubic-minors-20261231/generaldegree90.md) 保留 $m>3,\ 3\nmid m$，允许 $P$ 有重根或退化成常数。 |
| 约简低次数为三时的坐标环定理 | [G5867](./cubic-minors-20261231/semigroupthree90.md) 的手证适用于任意倍数，使用 [G5876](./cubic-minors-20261231/leastdegree90.md)、[G5877](./cubic-minors-20261231/baseverify90.md) 的本原性和近似根输入。 |
| 交数三图的非孤立顶点均为倍数一，每个连通分支至多三个顶点 | [G5868](./cubic-minors-20261231/threeedge90.md)、[G5882](./cubic-minors-20261231/threecurves90.md)、[G5883](./cubic-minors-20261231/zeropencil90.md)。[G5884](./cubic-minors-20261231/smallcliques90.md) 进一步排除三顶点路径时用到 [G5433](./extra-meridians-20261231/classification85.md) 的不交对分类。 |
| 三角形的实现 | [G5884](./cubic-minors-20261231/smallcliques90.md) 给出实际参数，只实现平面曲线的相交关系。 |

本卷手证与精确复算分别记录。形式化限于局部代数和次数检查，未形式化整套分类。

## 第八十九卷 · G5728–5807

**未获一般证明或反例。** [中文论文](./trace-interpolation-20261231/book.pdf) · [范围说明](./trace-interpolation-20261231/scope89.md) · [验证](VERIFICATION.md) · [待办](NEXT_TASK.md)

| 结论 | 依据和限制 |
|---|---|
| 真实偶次模型中普通部分不可约 | [G5756](./trace-interpolation-20261231/auditresult89.md) 复核了两种指标区间和边界阶数。仍用指定中心分离和两条迹输入。 |
| 两个固定方程上最小正次数的取等分类 | [G5793](./trace-interpolation-20261231/sharpclassification89.md) 手证结合精确代数检验，已讨论任意参数倍数。[G5794](./trace-interpolation-20261231/polarreview89.md) 说明哪些推导仍共用。 |
| 中间层经线恒等时至少有 $\lceil S_C/L\rceil$ 条截面 | [G5795](./trace-interpolation-20261231/onebranch89.md) 至 [G5796](./trace-interpolation-20261231/fixedsections89.md) 用原边界和有限正规化。一般经线恒等本身不足。 |
| 有不交对时的一般亏格和普通部分亏格 | [G5798](./trace-interpolation-20261231/endswithpunctures89.md)、[G5802](./trace-interpolation-20261231/ordinarygenera89.md) 保留接触修正。奇异支只用乘积给出的不等式。 |
| 所有第二类经线消失时的必要条件 | [G5805](./trace-interpolation-20261231/commonword89.md) 另用三次模型和共同指数。所得置换幂可以有共同固定片，尚未排除。 |
| 混合中心小交数 | [G5806](./trace-interpolation-20261231/mixedgap89.md) 先由缺数给一般限制，再用两个特殊方程的分类加强。 |

精确重放核对输出。Lean 文件只覆盖局部代数、算术和群恒等式，未形式化全体几何推理。

## 第八十八卷状态 · G5648–G5727

截至本卷，没有二维雅可比猜想的一般证明或反例。沿 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 继续，见 [论文](./outer-parity-20261231/book.pdf) 和 [下一步](NEXT_TASK.md)。

| 状态 | 结果 | 适用范围 |
|---|---|---|
| 手证候选，待独立复审 | [G5680](./outer-parity-20261231/evenresult88.md) 普通部分不可约 | 仅限 [G5248](./branch-moments-20261231/slopes83.md) 的真实偶次模型 |
| 已推导 | [G5690](./outer-parity-20261231/weightmetric88.md) 与 [G5691](./outer-parity-20261231/lowdistance88.md) 的归一交数间隙 | 双方半群含 $q$，同一约简次数比 |
| 已推导 | [G5714](./outer-parity-20261231/monoidinclusion88.md) 和 [G5715](./outer-parity-20261231/secondprimitive88.md) 的次数限制 | 任意给定次数比的本原多项式参数 |
| 手证和精确代数核验 | [G5702](./outer-parity-20261231/conicresultant88.md)、[G5711](./outer-parity-20261231/eightexclude88.md)、[G5716](./outer-parity-20261231/positivebound88.md) 排除低次方程值 | 两个明确给定的三次模型，正次数且 $x$ 非常数 |
| 已分类并验算 | [G5723](./outer-parity-20261231/transversefive88.md) 的五条和 [G5724](./outer-parity-20261231/goodprime88.md) 的七条曲线 | 互素次数，严格满足 [G5718](./outer-parity-20261231/smallthreshold88.md) 的阈值，含两个原水平 |
| 未决 | [G5717](./outer-parity-20261231/highercompanion88.md) 高倍数等号、[G5725](./outer-parity-20261231/layercost88.md) 额外分量、[G5726](./outer-parity-20261231/generaltrace88.md) 一般三迹条件 | 仍需独立的几何和拓扑论证 |

八份 Python 脚本和 44 条局部 Lean 定理的实跑见 [验证](VERIFICATION.md)。不将局部形式化范围扩大到整条证明。

## 至第八十七卷 G5647

[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 保持开放。研究结论按适用范围区分。

* **手写候选。** [G5590](./split-centers-20261231/allexact87.md) 排除无外侧支分量并在中心处部分取舍。[G5598](./split-centers-20261231/everyouter87.md) 再由互补因子排除这样的分量。[G5626](./split-centers-20261231/invariant87.md) 在 $\nu_2(t)<\nu_2(s)+3$ 时给出普通部分不可约。
* **条件缩小。** 在另一二进范围，[G5639](./split-centers-20261231/smallall87.md) 处理 $a\ge3,\ s<2\mu$，[G5647](./split-centers-20261231/endquarter87.md) 再处理 $a\ge3,\ s>2\mu,\ K\ne0$。$K$ 是首个参数变化的两个贡献之差。$a=1$ 及真正退化的 $K=0$ 待查。
* **实算。** [整卷核验](./split-centers-20261231/verify.log)和[单卷重放](./split-centers-20261231/replay.log)均通过。[论文](./split-centers-20261231/book.pdf)共 86 页。历史进度另见[验证记录](VERIFICATION.md)。

尚无普遍归约将全部潜在反例化成此模型。即使普通部分不可约，也仍要另找矛盾。

## 当前断点 · G5567

**未解决。** 第八十六卷[分离高度与交数下界](./separated-heights-20261231/book.pdf)在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 的同一独立分支上。以下几何和无界分类均按手写证明候选保存，精确脚本、Lean 核验的具体范围见[验证记录](VERIFICATION.md)。

* 路线 A 复核了 [G5552](./separated-heights-20261231/onecone86.md)–[G5555](./separated-heights-20261231/exceptionals86.md) 的锥点等距、接面中心斜率和负定例外交矩阵。未发现这几处需要更改结论。相交树的来源、纽结分解和覆盖假设仍须保留。
* 路线 B 对正幂已分开的临界像，[G5509](./separated-heights-20261231/ordinarycontact86.md) 得普通像的交数 $tf(2\delta-1)-(n-1)$。[G5566](./separated-heights-20261231/narrowresult86.md) 另证真实偶次模型 $j\ge z+2$ 时，无外侧支的非空普通分量并必须拆开非单位中心。分取的完整排除和多循环分量的不可约性仍未知。
* 路线 C 由 [G5524](./separated-heights-20261231/leastintersection86.md)–[G5535](./separated-heights-20261231/integrallayer86.md) 得同约简比曲线相交时的交数下界及极小交数的共同子环。[G5546](./separated-heights-20261231/allquadratics86.md) 的二次差方程分类不要求预先指定图形或参数倍数。应用于不交的非固有值对时，[G5547](./separated-heights-20261231/samekeller86.md) 还需要第八十五卷的上界和额外极轴结论。

下一轮优先复核 [G5546](./separated-heights-20261231/allquadratics86.md) 和 [G5566](./separated-heights-20261231/narrowresult86.md)，研究可分中心的扰动及三次投影。详见[下一轮任务](NEXT_TASK.md)。

## 第八十五卷后 · 结论和适用范围

**总问题仍开放。** [G5487](./extra-meridians-20261231/nextdirection85.md)为本卷断点。[论文](./extra-meridians-20261231/book.pdf)的几何部分是手写证明候选。程序输出和局部形式化的边界见[验证记录](VERIFICATION.md)。

* [G5433](./extra-meridians-20261231/classification85.md)将不交的奇异多项式参数曲线对约至奇数路径和两种三次投影。[G5435](./extra-meridians-20261231/abelianone85.md)给单个成员的补群，[G5438](./extra-meridians-20261231/fiberclosure85.md)得到额外穿孔经线在纤维群像内的正规闭包传递。
* [G5443](./extra-meridians-20261231/extrapoles85.md)在路径型中给随倍数增大的交数下界。[G5446](./extra-meridians-20261231/minimalcontacts85.md)用勒让德导数找到全部二次投影的极小参数，[G5451](./extra-meridians-20261231/allnodes85.md)给结点判定。[G5460](./extra-meridians-20261231/fourlow85.md)、[G5462](./extra-meridians-20261231/uniqueeight85.md)分别有三条、唯一一条极小候选。
* [G5467](./extra-meridians-20261231/integercap85.md)先在完整原边界重核共同截断，[G5468](./extra-meridians-20261231/lonelypair85.md)推出仿射相交图至多缺一条边。若有缺边，还须有[G5470](./extra-meridians-20261231/bigmandatory85.md)的高倍数真分歧像。未排除这样的一条缺边。
* [G5478](./extra-meridians-20261231/cutoff85.md)至[G5483](./extra-meridians-20261231/fromcurves85.md)不要求存在互素次数分量或不交对，给约简矩形中的正幂截断、跨层交数及单条曲线的余长修正。依赖第五十六卷的切口估计，尚未据此排除全部分量同时存在。

## 第八十四卷后 · 结论与边界

**总问题仍开放。** 当前检查点为[G5407](./translated-contacts-20261231/continue84.md)。[本卷论文](./translated-contacts-20261231/book.pdf)中的几何论证是待独立复核的手证。局部形式定理及精确计算见[验证记录](VERIFICATION.md)。

* [G5334](./translated-contacts-20261231/jointidentity84.md)复核 G5115，并允许多个无穷点和非零竖直平移。[G5337](./translated-contacts-20261231/uniformlower84.md)给非零平移的加权相交下界。
* [G5345](./translated-contacts-20261231/onlynodes84.md)得到两个不交的多项式参数分量只能有同样数目的普通结点。结合 Keller 像不能同构于仿射直线的输入，[G5349](./translated-contacts-20261231/matchinggraph84.md)得到非相交对没有公共端点。
* [G5391](./translated-contacts-20261231/connectedbranch84.md)由有限正规化的原边界、消失圈及片集推导各非平凡中间层真分歧像连通，且非空非固有值集连通。[G5404](./translated-contacts-20261231/comparison84.md)区分了第四卷已处理的奇数次数情形与此处的扩展。
* [G5401](./translated-contacts-20261231/equalthm84.md)给出无欧拉上界时一类覆盖的条件分类，[G5405](./translated-contacts-20261231/unitobstruction84.md)另用单位排除其开平面来源。[G5406](./translated-contacts-20261231/withdrawal84.md)记录一处不能使用的文献推论。

尚未排除有相交分量或只有一个分量的一般情形。若真分歧像有三条或更多曲线，取其中两条做不交对时，其余曲线不能略去。第八十三卷的多中心问题仍未解决。

## G5327 · 第八十三卷的结论范围

**未找到一般证明或真实反例。** [G5248](./branch-moments-20261231/slopes83.md)的假设下，[G5251](./branch-moments-20261231/exact83.md)给出斜率差分子次数，[G5301](./branch-moments-20261231/onecenter83.md)合并宽窄两段，给出不限制 $j$ 上界的单中心不可约性手证。真实模型的存在、一般反例到模型的归约以及多中心问题均未解决。

[G5310](./branch-moments-20261231/crossdisc83.md)由不同于第八十一卷的普通曲线迹对偶复得 G5097。设 $c=e-1$，互逆权 $a,-a$ 的迹行列式阶为 $2k(e-1)\delta+k-\mathbf1_{a=0}-\lambda_{c-a}-\lambda_{c+a}$。[G5312](./branch-moments-20261231/onedirection83.md)的单个权公式用稳定子和轴方程的阶区分 $a$ 和 $-a$。这里的 $j$ 是循环商阶。

[G5323](./branch-moments-20261231/orderedpairs83.md)给出一般有限正规曲面模型中原曲线的分歧加两倍正规化余长。[G5325](./branch-moments-20261231/globaldegree83.md)、[G5326](./branch-moments-20261231/missingpoint83.md)还假设开平面补集为指定的全部轴。若同一全局像在一点至多一支，该条件对每条像都成立时，开平面内至少有一个原像。尚不能排除某一全局像多支相遇，也未推出单射。

## G5247 · 第八十二卷的结论范围

**没有得到一般证明或已验证的反例。** [G5205](./quartic-descent-20261231/input82.md)至[G5213](./quartic-descent-20261231/pairlean82.md)验证从四个一元多项式满足指定条件到不可逆常行列式对的蕴含，也给出特殊模型内的反向参数化。不能从蕴含本身推出存在性。[G5215](./quartic-descent-20261231/gcdcondition82.md)说明整除条件不能简单地用清分母后的公共根取值代替。

[G5218](./quartic-descent-20261231/rankcount82.md)给出线性方程的秩及核维数。[G5203](./quartic-descent-20261231/seventhexclusion82.md)、[G5244](./quartic-descent-20261231/sevenend82.md)的精确计算机辅助结果如下，$A$ 是 $V$ 的二次项系数，$z$ 是 $D/A$ 在无穷的极阶。

| $\deg A$ | 已排除的中心次数 | 仍需检查 | $\deg G$ 下界 |
|---|---|---|---|
| 4 | 1 至 7 | $z\ge8$ | 20 |
| 8 | 1 至 7 | $z\ge8$ | 24 |

八次时[G5232](./quartic-descent-20261231/octreturn82.md)中的五个解仅满足首行。其他较高次数、一次首系数的标量问题和不受二次坐标限制的一般情形都未完成。[G5247](./quartic-descent-20261231/resmoments82.md)的分量留数判据还需复核，尚无由此直接排除一般分量选择的结论。

## 第八十一卷后 · 至 G5167

**二维雅可比猜想未解决。** 未得到一般证明或满足全部条件的反例。[中文论文](./outer-cycles-20261230/book.pdf)汇集以下工作。

- 在[G5088](./outer-cycles-20261230/exactquestion81.md)的循环商映射芽假设下，[G5097](./outer-cycles-20261230/exactdisc81.md)将自参数分歧的奇偶关系提升到判别式的整数阶。[G5098](./outer-cycles-20261230/globaldisc81.md)给出多轴版。两者仍需复核对偶和普通像环。
- [G5115](./outer-cycles-20261230/unionheight81.md)对本原多项式参数的并给出重数等式，要求第一投影非常数且两两没有指定的平移关系。[G5121](./outer-cycles-20261230/oneimproved81.md)、[G5122](./outer-cycles-20261230/evencoincidences81.md)在两种特殊模型上给同像无序参数对的条件下界。
- 二次坐标模型内，[G5153](./outer-cycles-20261230/cellcertificate81.md)与[G5155](./outer-cycles-20261230/unshiftrem81.md)用不同等式排除 $j=2,z=1$。[G5165](./outer-cycles-20261230/newthreshold81.md)在 $z\ge j-1,\ \gcd(j+z,5j-2)=1$ 时给出伴随曲线的条件不可约性手写证明。尚缺对模型本身及更一般坐标的排除。
- 七份精确计算和 69 条局部 Lean 定理已复跑，几何推导未整体形式化。见[验证记录](VERIFICATION.md)。

## 第八十卷末的状态

没有得到适用于所有潜在反例的证明，也没有找到常雅可比的真实反例。[G5087](./ramification-traces-20261230/auditnext80.md)汇总条件结论。[G5011](./ramification-traces-20261230/jointbound80.md)改进混合系数界，剩余稀疏配置仍需处理。

- [G5025](./ramification-traces-20261230/localformula80.md)和[G5037](./ramification-traces-20261230/discsquare80.md)分别给出局部分歧量和多轴判别式平方类。秩零处只有符号时不能恢复各循环长度。
- 在一次模型上，[G5047](./ramification-traces-20261230/scalarbudget80.md)计算伴随亏格，[G5058](./ramification-traces-20261230/manycoincidences80.md)证明若存在次数无界的实例，则同像参数对数 $H$ 满足 $\liminf H/q^2\ge(3-2\sqrt2)/2$。一个像点可以贡献许多对。
- 在偶次模型上，[G5072](./ramification-traces-20261230/fullcount80.md)计满 $d-2$ 个普通解。[G5085](./ramification-traces-20261230/outerforced80.md)要求 $z\ge 2j-1,\ \gcd(j+z,5j-2)=1$，此时分量数至多为 $\gcd(t,4N)$。

上述手写论证尚待独立复核。[论文](./ramification-traces-20261230/book.pdf)与[验证日志](./ramification-traces-20261230/verify.log)分别保存几何推导和程序实际核对的部分。

## 第七十九卷 · G4928–5007

开放。没有得到一般证明或实际反例。[论文](./shift-relations-20261230/book.pdf)及[结论](./shift-relations-20261230/overview79.md)随 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 保存。

- **手写论证待复核。** 在[G4956](./shift-relations-20261230/quadraticagain79.md)的模型中，$\deg A>1$ 时 $\deg A=2j$，$j$ 为正偶数，$z=\deg_\infty(D/A)\ge1$，$9j\le28z+18$。补回临界线后为有限映射，临界像有本原参数，一般单值群为 $S_d$。见[G4966](./shift-relations-20261230/thirddivdiff79.md)、[G4972](./shift-relations-20261230/primitive79.md)、[G4979](./shift-relations-20261230/properness79.md)、[G4984](./shift-relations-20261230/transpositions79.md)。
- **附加限制。** $A=w$，$q=\deg(D/A)$ 时，[G5002](./shift-relations-20261230/onecomponent79.md)推出唯一的伴随分量，正规化到参数直线次数为 $6q+1$，无穷上全不分歧。未确定其有限分歧型和单值群。稀疏极限的[G4941](./shift-relations-20261230/alternations79.md)、[G4955](./shift-relations-20261230/twoconstant79.md)仍留下三个或四个正平移量的分组。
- **机械核验。** [六份脚本与 71 条局部命题](./shift-relations-20261230/verify.log)和[单卷重放](./shift-relations-20261230/replay.log)通过。另见[G5005](./shift-relations-20261230/checkingtrace79.md)、[G5006](./shift-relations-20261230/auditpoints79.md)对验证边界的说明。

## 第七十八卷完成至 G4927

[G4848](./sparse-root-scales-20261230/sparsity78.md)的输入仍未知。手写推导提出三个可独立复核的结果。记 $q=\deg B$，$r$ 为非零项数，$D$ 为最高与最低次数之差，$g$ 为最高两项的次数差。

- [G4865](./sparse-root-scales-20261230/sparsebound78.md)对固定 $r$ 给出 $D/q$ 的正下界。
- [G4879](./sparse-root-scales-20261230/gaprate78.md)由缩放刚性给出 $g^{r-1}\le(\sqrt2(4q+1))^{r-2}$。
- [G4913](./sparse-root-scales-20261230/five78.md)对 $r\le5$ 给出非有效的次数有限性，固定 $c\ne0$ 后相应解集亦有限。

[G4925](./sparse-root-scales-20261230/sixsparse78.md)尚未穷尽六项输入。一般二维雅可比猜想和一元方程的存在性均未解决。[本卷](./sparse-root-scales-20261230/book.pdf)及单卷复算已保存，形式验证仅覆盖局部环节。

## G4847 后的状态

**总目标未解决。** 在[G4768](./adjacent-coefficients-20261230/criterion77.md)、[G4775](./adjacent-coefficients-20261230/leancriterion77.md)中，构造平面反例的条件蕴含已经 Lean 核验。没有找到满足条件的 $B,p,c$。即使一元方程被完全排除，也仅排除相应族。

| 范围 | 状态 |
|---|---|
| 固定第一坐标 | [G4780](./adjacent-coefficients-20261230/classification77.md)给出搭档存在的充要条件，必要性由正文证明 |
| 交环与二次坐标 | [G4782](./adjacent-coefficients-20261230/generator77.md)、[G4783](./adjacent-coefficients-20261230/weights77.md)、[G4799](./adjacent-coefficients-20261230/quadraticbound77.md)给出权限制和部分次数排除，六次用两份消去证书 |
| 低次序列 | [G4803](./adjacent-coefficients-20261230/positive77.md)、[G4804](./adjacent-coefficients-20261230/norecur77.md)的任意平移严格正定性与短递推障碍已形式核验，[G4805](./adjacent-coefficients-20261230/allminors77.md)推广到所有子式 |
| 三项有限范围 | [G4807](./adjacent-coefficients-20261230/adjcertificate77.md)排除 $8\le q\le106$ 的相邻情形，[G4829](./adjacent-coefficients-20261230/testcolumns77.md)另排除 15 个高次支撑 |
| 相邻三项无界次数 | [G4827](./adjacent-coefficients-20261230/gapproof77.md)、[G4842](./adjacent-coefficients-20261230/exponentiallim77.md)、[G4843](./adjacent-coefficients-20261230/fixedgap77.md)按相对间距、短段长段和固定间距分类。[G4846](./adjacent-coefficients-20261230/jointstatement77.md)为待独立复核的非有效有限性和聚点结论 |
| 其他分支 | 四项以上、一般交环映射、多匹配根和一般潜在反例均未排除 |

第七十七卷[中文论文](./adjacent-coefficients-20261230/book.pdf)及[验证](VERIFICATION.md)，下一步见[续研入口](NEXT_TASK.md)。

## 第七十六卷 · G4767

**一般情形未决，未找到反例。** 本卷在[G4688](./odd-obstructions-20261230/odelift76.md)的次数、常数项和 $c\ne0$ 下研究一元方程，见[论文](./odd-obstructions-20261230/book.pdf)。

| 问题 | 本轮结果 | 适用范围 |
|---|---|---|
| [G4694](./odd-obstructions-20261230/twoshapes76.md)、[G4700](./odd-obstructions-20261230/bottomrun76.md) | 两类首个非零约化与下降量半群的一段连续整数 | 约化次数可能降低 |
| [G4712](./odd-obstructions-20261230/binomial76.md)、[G4722](./odd-obstructions-20261230/secondbin76.md) | 全部二项式排除，有两条独立比较路线 | 特征零，多项式允许复系数 |
| [G4731](./odd-obstructions-20261230/fullrank76.md)、[G4732](./odd-obstructions-20261230/goodprime76.md) | 各次数仅有限个缩放轨道，大素数处归一化系数整 | 固定次数。整性要求 $p>N$ 且 $p\nmid 2N-1$ |
| [G4739](./odd-obstructions-20261230/secondranks76.md)、[G4763](./odd-obstructions-20261230/supportresult76.md) | $q\ge8$，至少三项。三项要求最高两项相邻 | 含有限秩、最大公因式和整数区间的计算机辅助推导 |
| [G4764](./odd-obstructions-20261230/freshcheck76.md)至[G4767](./odd-obstructions-20261230/nextadjacent76.md) | 负方向单支撑单匹配根分支须 $d\ge25,\ n\ge33$ | 依赖曲面归约。尚未排除相邻三项与四项以上 |

[形式验证](VERIFICATION.md)仅覆盖局部命题。高次数伴随分量、多匹配根与一般算术路线仍需推进。

## 第七十五卷 · G4687

**一般性证明及反例均未得到。** [论文](./residual-poles-20261230/book.pdf)的算术部分与几何部分使用不同输入。下表的全局推导尚待独立审查。

| 问题 | 本轮得到的结论 | 边界 |
|---|---|---|
| [G4610](./residual-poles-20261230/edgeinput75.md)至[G4623](./residual-poles-20261230/unbounded75.md) | 第一族的共同边需要 $\pi\equiv1\bmod4,\ i=l\le t,\ l\ge2$ 及中心二项式的幂条件 | 只在同时例外内。第二族需另作计算 |
| [G4624](./residual-poles-20261230/several75.md)至[G4638](./residual-poles-20261230/graphresult75.md) | 两条支撑中不允许任意平面坐标下一次于一个变量的图线 | 依赖 [G4373](./coordinate-support-20261230/open72.md) 等几何前提。未分类所有有理嵌入 |
| [G4640](./residual-poles-20261230/samebase75.md)至[G4655](./residual-poles-20261230/seventests75.md) | 同一补线上坐标阶成比例。单支撑时次数至少八 | 合并 [G4513](./digit-edges-20261230/sevenpair73.md) 后覆盖一条与两条。三个以上分量仍可能总次数七 |
| [G4656](./residual-poles-20261230/negativeunit75.md)至[G4663](./residual-poles-20261230/baseinteger75.md) | 负方向且 $J=q$ 时有 $Kd=q(K+e)+a+1,\ t\mid a+1,\ K\mid R$ | 包括多个匹配根。$J>q$ 不在此列 |
| [G4664](./residual-poles-20261230/integerline75.md)至[G4687](./residual-poles-20261230/nextproblem75.md) | 一个匹配根时 $K=R=e=m=1$，只余[G4685](./residual-poles-20261230/oddpart75.md)的方程和 $q\ge3$ | $q=2$ 只由计算机辅助的精确消元排除。高次数论证待完成 |

见[实测](VERIFICATION.md)。形式化覆盖局部算术、整除与外积恒等式。完备化、取阶、商面模型和全链推导没有完整形式化。

## 第七十四卷 · G4607

**一般证明和反例均未得到。** [本卷论文](./punctured-graphs-20261230/book.pdf)分别处理一类曲线与一类系数方程。两个结论的假设相互独立。

| 问题 | 当前手写推导 | 限制 |
|---|---|---|
| [G4528](./punctured-graphs-20261230/startgraph74.md)至[G4541](./punctured-graphs-20261230/twosigns74.md) | 在两条支撑间用真实外积的范数及特殊值的交数排除严格正行 | 投影图线系数只有一个不同零点，保留 [G4373](./coordinate-support-20261230/open72.md) 的几何前提 |
| [G4544](./punctured-graphs-20261230/negativez74.md)至[G4565](./punctured-graphs-20261230/swapcontradiction74.md) | 共同旋转、两张图的延拓与交换平面补点排除负的非对角项 | 交换图判据仍依赖 [G4036](./conjugate-axis-20261230/quotient67.md)、[G4384](./coordinate-support-20261230/twoends72.md) 至 [G4388](./coordinate-support-20261230/derivative72.md) |
| [G4568](./punctured-graphs-20261230/preserved74.md)至[G4582](./punctured-graphs-20261230/graphcomplete74.md) | 保持投影函数域时先强制固定轴，再用真实补点及反号奇偶给出次数矛盾 | 尚未排除系数有多个不同零点的一般图线 |
| [G4584](./punctured-graphs-20261230/deepedge74.md)至[G4601](./punctured-graphs-20261230/depthdegree74.md) | 在 [G4479](./digit-edges-20261230/smallbound73.md) 的同时例外内给出高位深度、符号和次数限制 | 必要条件，未排尽允许等号的下边 |
| [G4602](./punctured-graphs-20261230/halfdigit74.md)至[G4605](./punctured-graphs-20261230/excess74.md) | 半数数码的第一族分离和一族任意大下标的应用 | [G4270](./axis-contact-20261230/latesystem70.md) 的整数层、最后一层及一般情形尚待处理 |

本卷的[实测](VERIFICATION.md)覆盖四个 Python 程序及四份 Lean 文件中的 52 条局部命题。全部几何输入及所有数位上的递推未完整形式化。

## 第七十三卷 · G4527

**没有一般证明，也没有真实反例。** [论文](./digit-edges-20261230/book.pdf)中的几何结果沿用 [G4373](./coordinate-support-20261230/open72.md) 与 [G4288](./quartic-support-20261230/scope71.md) 的假设。

| 范围 | 已得到的手写论证 | 尚存边界 |
|---|---|---|
| [G4453](./digit-edges-20261230/closeunits73.md)、[G4454](./digit-edges-20261230/layer73.md) | 奇素数处分母有负赋值且参数差赋值更高时无共同复根。后段非整数层若有共同根则 $\gcd(q,i)=1$ | 不推广到素数二或整数列 |
| [G4457](./digit-edges-20261230/coefficients73.md)至[G4479](./digit-edges-20261230/smallbound73.md) | 任意下标的两类下边、步长约化后的单根性及受限的共同因子次数。$\pi\ge5$ 同时整除最简分母与下标时排除共同根 | [G4479](./digit-edges-20261230/smallbound73.md)的两个同余同时成立时尚须另查 |
| [G4482](./digit-edges-20261230/return73.md)至[G4503](./digit-edges-20261230/recheck73.md) | 复核原底、无穷分支和微分。三条中同时出现 $a$ 与 $a^r w+P(a)$ 的排除覆盖 $1+2+n$ | 恰有三条，$r\ge1,\ P(0)\ne0$，$a,w$ 是平面坐标 |
| [G4504](./digit-edges-20261230/twoandfive73.md)至[G4514](./digit-edges-20261230/graphreview73.md) | 两条时完成七次分拆的条件排除，得到总次数至少八 | 单条七次及其余多条分拆未由此排除 |
| [G4515](./digit-edges-20261230/anyhyperbola73.md)至[G4527](./digit-edges-20261230/hyperbolareview73.md) | 两条时用 $AB-1$ 与另一任意次数方程得到矛盾，包含 $2+n$ | 对一般嵌入的穿孔直线尚无此结论 |

[实测](VERIFICATION.md)覆盖六个 Python 程序和 73 条 Lean 局部命题。几何分类、正规曲面的局部取阶和任意下标的全部权估计仍是手写部分。

## 第七十二卷 · G4447

**一般证明与真实二维多项式反例均未得到。** 见[本卷论文](./coordinate-support-20261230/book.pdf)。

| 范围 | 新进展 | 边界 |
|---|---|---|
| [G4368](./coordinate-support-20261230/restart72.md)至[G4372](./coordinate-support-20261230/propagate72.md) | 以另一种行列式和反向差分核查 [G4187](./mixed-cubic-20261230/lastsign69.md) | 两个输入多项式仍共用前卷生成程序 |
| [G4373](./coordinate-support-20261230/open72.md)至[G4383](./coordinate-support-20261230/mixed72.md) | 加权余数微分区分每条支撑的无穷点 | 普通余微分的更强结论须检查矩阵符号 |
| [G4384](./coordinate-support-20261230/twoends72.md)至[G4407](./coordinate-support-20261230/consequence72.md) | 交换平面的两个补点排除与两条支撑的任意坐标排除 | 未推广到任意有理曲线 |
| [G4408](./coordinate-support-20261230/four72.md)至[G4431](./coordinate-support-20261230/scope72.md) | 三支撑指数、曲面的光滑性以及单条六次的七种首项。合并给出 $\sum n_i\ge7$ 的候选 | 仅在[G4373](./coordinate-support-20261230/open72.md)全部几何假设下 |
| [G4432](./coordinate-support-20261230/realreview72.md)至[G4447](./coordinate-support-20261230/handoff72.md) | 特定素数幂倍数下的两有理参数分离 | 未处理任意下标、整指数列或第 $q$ 层 |

单卷两轮重放通过。长测、局部形式化和复核的范围见[记录](VERIFICATION.md)。

## 第七十一卷 · G4367

**一般情形仍未解决，未发现真实的二维多项式反例。** 本卷[论文](./quartic-support-20261230/book.pdf)的结论分为以下几组。

| 范围 | 进展 | 限制 |
|---|---|---|
| [G4288](./quartic-support-20261230/scope71.md)至[G4304](./quartic-support-20261230/boundfive71.md) | 复核前卷多支撑四次排除，补单条四次 | 需要指定中间层和对合 |
| [G4305](./quartic-support-20261230/residue71.md)至[G4314](./quartic-support-20261230/onesix71.md) | 曲线微分的零阶限制与一般纤维比较 | 这里的除子计算依赖单支撑 |
| [G4316](./quartic-support-20261230/oneline71.md)至[G4345](./quartic-support-20261230/boundall71.md) | 投影范数处理一次图线，消元处理二次加三次。合并得 $\sum n_i\ge6$ 的候选 | 没有排除任意高次的支撑或两个根的另一张图 |
| [G4346](./quartic-support-20261230/energy71.md)至[G4366](./quartic-support-20261230/generalcheck71.md) | 奇次缺项、子环正则性、根间距及部分算术排除 | 正实根之外仍有未决参数，整数列与后续层未解 |

两轮单卷核验通过，详见[记录](VERIFICATION.md)。几何推导和无限参数命题仍须逐项检查。接续见[G4367](./quartic-support-20261230/handoff71.md)。

## 第七十卷 · 截至 G4287

**总问题未解。** 暂无覆盖一般情形的严格证明或真实反例。[论文](./axis-contact-20261230/book.pdf)中的结论分属不同假设。

| 范围 | 本卷进展 | 仍需核实 |
|---|---|---|
| 前卷三次证书 | [G4214](./axis-contact-20261230/compare70.md)至[G4217](./axis-contact-20261230/degree70.md)用仿射递推、另一组行列式构造及负向取点复算 | 输入的几何来源、次数 5999 的末端正性 |
| 任意光滑面上给定 Jacobian 零曲线 | [G4236](./axis-contact-20261230/modulus70.md)与[G4240](./axis-contact-20261230/separate70.md)按三项递推限制根的位置，[G4247](./axis-contact-20261230/table70.md)与[G4258](./axis-contact-20261230/forksummary70.md)给出两表 | 固定曲线上的高阶可解性与全局拼接 |
| 一次判别式的末端图 | [G4261](./axis-contact-20261230/uniqueness70.md)给多项式分解，[G4266](./axis-contact-20261230/regularity70.md)给条件整除。[G4270](./axis-contact-20261230/latesystem70.md)处理一般奇数的部分系数 | 共同零点、相容性和第 $q$ 层 |
| 单分歧短截面的一根非一次情形 | [G4287](./axis-contact-20261230/summary70.md)将多支撑总次数下界从四推进到五 | 需复查补点与临界值。单支撑仍只知至少四 |

所有几何结论均为依赖前提的手写推导。11 份精确程序与 45 条局部 Lean 定理的实测见[验证记录](VERIFICATION.md)。递归历史重放按实际完成的卷数另记。

## 第六十九卷 · 当前至 G4207

**总目标未解决。** 在第 66 卷 G3888、G3906、G3912 和 G3927 的假设下，结合上卷的非混合型，[G4188](./mixed-cubic-20261230/cubicclaim69.md)给出一次判别式中 $q=3$ 的条件排除。没有把该归约断言为任意二维 Keller 对均满足的假设。

| 范围 | 本卷结论 | 复核边界 |
|---|---|---|
| [G4129](./mixed-cubic-20261230/sign69.md)至[G4133](./mixed-cubic-20261230/gap69.md) | 从相邻边值、普通幂和有限和重建前卷的部分计算 | 不替代所有历史证明 |
| [G4134](./mixed-cubic-20261230/mixed69.md)至[G4158](./mixed-cubic-20261230/sign60669.md) | 混合型 $h\equiv1\bmod3$ 的排除 | 二次分母需要最高权边的第三项 |
| [G4159](./mixed-cubic-20261230/remainder69.md)至[G4175](./mixed-cubic-20261230/integergrid69.md) | 余二类 $a\ge2$ 的射影消元 | 两个分量方向都需保留，差分用于整数格点 |
| [G4176](./mixed-cubic-20261230/lastlinear69.md)至[G4188](./mixed-cubic-20261230/cubicclaim69.md) | 一次分母不假设第五层额外项为零 | 依赖两个额外因子不能同时为零及两个本原商的结果式 |
| [G4189](./mixed-cubic-20261230/axisratio69.md)至[G4207](./mixed-cubic-20261230/handoff69.md) | 极点总界、非退化临界点的接触阶和重根的平移限制 | 局部证明使用光滑点或明确的循环覆盖 |

[论文](./mixed-cubic-20261230/book.pdf)、[验证](VERIFICATION.md)、[下一步](NEXT_TASK.md)与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 给出复算和后续入口。

## 第六十八卷末 · G4127

[本卷论文](./punctured-chart-20261230/book.pdf)分开处理下列模型，均以 $2p<N<3p$ 的中间层为背景。结论为证明候选，尚未推出猜想的一般结论。

| 附加输入 | 当前结果 | 保留情形 |
|---|---|---|
| 第 67 卷 G3968、G4000 的分歧短截面、一根、非一次，分母仅一个支撑 | [G4096](./punctured-chart-20261230/summary68.md)排除 $b^k w+g(b)$ 型支撑 | 一般单条曲线、多支撑、第二个特殊值 |
| [G4108](./punctured-chart-20261230/branchcase68.md)的判别式一次、G3927 反向归约、$q=3,\beta=0$ | [G4116](./punctured-chart-20261230/rank1768.md)排除 $a=1$，[G4118](./punctured-chart-20261230/modthree68.md)至[G4125](./punctured-chart-20261230/strictbound68.md)排除 $a\ge2$ | 混合型 $\beta\ne0$ |
| 同一平移后的图已加权齐次，$\beta=0$ | [G4126](./punctured-chart-20261230/allodd68.md)排除所有奇数 $q\ge3$ | 含低权修正的 $q\ge5$ |

其他判别式次数、多短截面及 $N\ge3p$ 仍需独立研究。见[验证记录](VERIFICATION.md)和[问题表](OPEN_PROBLEMS.md)。

## 第六十七卷末 · G4047

[本卷论文](./conjugate-axis-20261230/book.pdf)使用 $2p<N<3p$ 的中间层和一条分歧短截面。下表均为手写证明候选。一般情形仍未决。

| 前提 | 本卷所得 | 未决处 |
|---|---|---|
| [G3968](./conjugate-axis-20261230/scope67.md)与第 66 卷的长边 | [G3992](./conjugate-axis-20261230/separation67.md)排除额外的普通根，[G3993](./conjugate-axis-20261230/forced67.md)给两种首系数，[G3998](./conjugate-axis-20261230/rminimum67.md)有 $r\ge2$ | 一次解和第二个特殊值 |
| 再加[G4000](./conjugate-axis-20261230/onepole67.md) | [G4008](./conjugate-axis-20261230/nonstable67.md)排除保持开平面，[G4044](./conjugate-axis-20261230/four67.md)给 $4\le\sum n_i\le N_T-r$ 及 $r\ge4m+2$ | 总次数至少四的分母 |
| 再加[G4043](./conjugate-axis-20261230/puncture67.md)的单支撑、幂次及线性式 | [G4046](./conjugate-axis-20261230/shortlist67.md)至[G4047](./conjugate-axis-20261230/exit67.md)只余 $B=1$ 的 $k=4,5$ | 共同漏线、固定集和两个方向的极阶 |

双短截面、非分歧情形及次数至少 $3p$ 的中间层仍需其他输入。单卷复算与递归历史链见[验证记录](VERIFICATION.md)。

## 第六十六卷末 · G3967

[本卷论文](./volume-form-20261230/book.pdf)的两组手写证明候选从 $2p<n<3p$ 的中间层出发。一般情形未决。

| 额外条件 | 当前推导 | 仍需证明 |
|---|---|---|
| 判别式关于 $V$ 次数 $b=1$ | [G3911](./volume-form-20261230/obstruction66.md)的奇偶障碍、[G3927](./volume-form-20261230/statement66.md)到反向判据的连接 | 临界值不同的行能否同时满足全部行列式系数 |
| 短截面零阶 $\rho=2$ | [G3930](./volume-form-20261230/product66.md)全局商面、[G3949](./volume-form-20261230/width66.md)交数下界、[G3953](./volume-form-20261230/distinct66.md)两底独立、[G3956](./volume-form-20261230/generator66.md)剩余域生成元 | 合并分歧像的各列、开根前缀和全局轴条件 |
| $\rho=2$ 且 $t$ 取长边 | [G3963](./volume-form-20261230/covercase66.md)的首系数形状、[G3964](./volume-form-20261230/polefactor66.md)至多一个退化值、[G3965](./volume-form-20261230/invariants66.md)不变函数的阶 | 各极点对应哪些真轴，第二个有限值能否在全局出现 |

程序核对见[验证](VERIFICATION.md)。$\rho=1$ 且 $b>1$、多条短截面、更高次数中间层及一般反例均未解决。

## 第六十五卷末 · G3887

一般问题未决。[本卷论文](./double-model-20261230/book.pdf)包含两组有条件的手写推导，尚待独立逐步复核。

| 输入 | 推导到的位置 | 仍有缺口 |
|---|---|---|
| 中间层次数 $2p<n<3p$，沿用第 64 卷各图 | [G3817](./double-model-20261230/cases65.md)的次数表、[G3878](./double-model-20261230/intrinsic65.md)的开根函数唯一性与[G3880](./double-model-20261230/firstjet65.md)的一阶系数 | 高次判别式，首项以外的系数 |
| 再假设 $\deg_V D=1$ | [G3824](./double-model-20261230/degreeone65.md)的整数关系，[G3883](./double-model-20261230/snormal65.md)的仿射环，[G3885](./double-model-20261230/sdegree65.md)的次数 | 在该环中认出全部真分歧轴和体积形式 |
| 从指定初始平面出发且反向方程有完整解 | [G3869](./double-model-20261230/undopairs65.md)排除多重参数及重合像，[G3872](./double-model-20261230/fullgroup65.md)得本原性和群的候选分类 | 是否存在这样的变换串和完整解 |

尚不能断言第二行满足第三行的前提。对 $n\ge3p$ 也无统一排除。三份精确程序和 39 条 Lean 局部命题的范围见[验证记录](VERIFICATION.md)。

## 第六十四卷 · G3728–G3807

**一般问题未决。** 本卷[中文论文](./split-scales-20261230/book.pdf)仍为研究稿。主结论均按手证候选登记。

| 命题 | 范围和状态 |
|---|---|
| [G3737](./split-scales-20261230/active64.md)、[G3752](./split-scales-20261230/lower64.md)、[G3760](./split-scales-20261230/matrixcheck64.md) | 三片假设下，一张分裂首面的活动片界及两轮次数筛。先得到至少 32，再得到至少 38 |
| [G3770](./split-scales-20261230/contradiction64.md)、[G3779](./split-scales-20261230/twop64.md)、[G3789](./split-scales-20261230/canonical64.md) | 积分法排除三片。对任意非平凡中间层尝试证明 $n>2p$，不需要前两轮次数筛 |
| [G3793](./split-scales-20261230/badexample64.md) | 反驳仅据两组盘不相交即断言根式截断有界。该多项式族未满足 Keller 假设 |
| [G3797](./split-scales-20261230/finitearc64.md)、[G3801](./split-scales-20261230/allwidths64.md)、[G3804](./split-scales-20261230/degreeexact64.md) | $2p<n<3p$ 时从有界弧和双图相位得到一般纤维二次函数 |
| [G3805](./split-scales-20261230/vertical64.md)至[G3807](./split-scales-20261230/oneend64.md) | 若区间内存在扩张，必有非零的竖直典范系数，且每个短截面给二次方程的一个平方特化。排除工作未完 |

本轮数学稿最后提交 `60002b0a`，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。复算范围见[验证记录](VERIFICATION.md)。下一项独立复核从长端与短端上同一有理二形式的阶开始。

## 第六十三卷 · 截至 G3727

**状态为未解决。** [论文](./intermediate-orbits-20261229/book.pdf)记录 G3648–3727。复平面 Keller 扩张的一般逆映射、真实反例及对全部情形的独立复核均缺失。

- **待复核手证。** 对每一非平凡中间域，外圈轨道给出总支撑式[G3656](./intermediate-orbits-20261229/summation63.md)。两片情形的有序根差和五片情形的末端树分别见[G3664](./intermediate-orbits-20261229/notwonow63.md)、[G3689](./intermediate-orbits-20261229/fiveexcluded63.md)。配合第 62 卷小次数结果，所得下界为 $[M:F]\ge6$。
- **带条件的手证。** 若盘内群共动三片，则一般真经线全为换位[G3702](./intermediate-orbits-20261229/notriples63.md)。多颜色交数与四点辫[G3711](./intermediate-orbits-20261229/ninegone63.md)排除九次及以下。再用旧卷仿射底结果和唯一终式倒推，[G3725](./intermediate-orbits-20261229/seventeencut63.md)将这一条件下的下界推至十八。
- **已执行。** 五份 Python 和七份 Lean 的输出在两次本卷验证中逐字相符。Lean 核对 35 条局部命题。整条几何论证未机械验证。
- **待推进。** [G3727](./intermediate-orbits-20261229/continued63.md)提出在每次分裂的首面分离盘内三片和其余固定片。盘外有多轨道时仍需另行计数。

## 第六十二卷 · G3647 · 2026-12-29 UTC

**未解决。** 在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 接续 `1a46a87`。[第 62 卷论文](./pencil-monodromy-20261229/book.pdf)共 80 章，两个主结论分别为[G3631](./pencil-monodromy-20261229/rationaldescent62.md)与[G3638](./pencil-monodromy-20261229/tworatios62.md)。完整手写论证已入库，尚待独立全文审查。

| 项目 | 已取得的结果和限制 |
|---|---|
| 逆支与盘边 | [G3574](./pencil-monodromy-20261229/normalreach62.md)对每个中间域看盘边在盘外群中的正规闭包。[G3578](./pencil-monodromy-20261229/polyclosed62.md)处理所有目标多项式，有[G3580](./pencil-monodromy-20261229/secondroute62.md)–[G3582](./pencil-monodromy-20261229/matchgerm62.md)的首项复核。 |
| 有理铅笔 | [G3584](./pencil-monodromy-20261229/primitivepencil62.md)先取相对代数闭的底参数。[G3594](./pencil-monodromy-20261229/euclidean62.md)、[G3608](./pencil-monodromy-20261229/tworemaining62.md)排除零、正亏量，[G3597](./pencil-monodromy-20261229/smallprofiles62.md)的五行由[G3620](./pencil-monodromy-20261229/threerows62.md)和[G3626](./pencil-monodromy-20261229/sphericalend62.md)排除。[G3627](./pencil-monodromy-20261229/noenumeration62.md)–[G3629](./pencil-monodromy-20261229/sixchart62.md)另走手算路径。 |
| 中间边界 | [G3611](./pencil-monodromy-20261229/affinenormal62.md)–[G3615](./pencil-monodromy-20261229/simpleaxis62.md)从原边界链复核局部费用。[G3619](./pencil-monodromy-20261229/contactagain62.md)只用先前的多项式降域。[G3624](./pencil-monodromy-20261229/vanishing62.md)用消失定理复核旧卷的线性等价。 |
| 一般代数根 | [G3633](./pencil-monodromy-20261229/smallmeridian62.md)–[G3638](./pencil-monodromy-20261229/tworatios62.md)由小支撑经线得到交比域必须二维。[G3639](./pencil-monodromy-20261229/riccati62.md)–[G3645](./pencil-monodromy-20261229/coordinate62.md)给 Riccati、矩阵、三项及源坐标推论。没有从这些条件推到一般可逆性。 |
| 实测 | [本卷验证](./pencil-monodromy-20261229/verify.log)与[默认重放](./pencil-monodromy-20261229/replay.log)通过。第 10–60 卷默认递归链也已实际跑通，见[实际输出](./terminal-covers-20261229/previous.log)。 |

下一轮保留任意中间域的底圈作用，按[G3647](./pencil-monodromy-20261229/limitations62.md)及[下一步](./NEXT_TASK.md) 接续。不得把有理铅笔的一元外层当作一般扩张必有的表示。

## 第六十一卷 · 2026-12-29 UTC

**未解决。** 在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 接续 `4f486ab` 至 G3567。[中文论文](./terminal-covers-20261229/book.pdf)、[本卷核验](./terminal-covers-20261229/verify.log) 和 [重放](./terminal-covers-20261229/replay.log) 已保存。下表列出手写结论的适用范围。

| 课题 | 进展 | 尚缺 |
|---|---|---|
| 多张终式图 | [G3475](./terminal-covers-20261229/primitive61.md) 得去旋转后的本原覆盖，[G3482](./terminal-covers-20261229/shiftorders61.md)、[G3497](./terminal-covers-20261229/redundant61.md) 计及底圈与相位。[G3495](./terminal-covers-20261229/singlechart61.md)、[G3566](./terminal-covers-20261229/fivechart61.md) 给出产生唯一最小非平凡中间域的充分条件，允许其等于源域。 | 当所有图均未达条件时，仍余 $(3,2),(4,3),(5,2)$ 中 [G3495](./terminal-covers-20261229/singlechart61.md)、[G3566](./terminal-covers-20261229/fivechart61.md) 列出的组合。其余情况下也未排除交错商。 |
| 内部作用 | [G3501](./terminal-covers-20261229/columncycles61.md)–[G3506](./terminal-covers-20261229/stabilizer61.md) 给行相位、平移、块内群和自同构约束。[G3567](./terminal-covers-20261229/twoverify61.md) 允许额外五标号图混用。 | 不能据同步平移判定整个内部作用交换，未排除同像和高次伴随。 |
| 任意 Keller 对 | [G3511](./terminal-covers-20261229/closure61.md) 给部分目标有理函数在源域内的相对代数闭包。[G3559](./terminal-covers-20261229/edgecombined61.md) 合并一条棱上任意附加项的四面体，允许重根与顶点次数重复。 | 多棱、面内、体内的一般支撑与一般有理铅笔。 |
| 复核 | [G3560](./terminal-covers-20261229/axisaudit61.md)–[G3562](./terminal-covers-20261229/supportaudit61.md) 回查前卷五个输入。[G3559](./terminal-covers-20261229/edgecombined61.md) 标明选向勘误。 | 形式验证只覆盖局部公式、有限集合与算术，几何前提仍需复核。 |

复算命令与范围见 [VERIFICATION](./VERIFICATION.md)。恢复先读 [NEXT_TASK](./NEXT_TASK.md)。

## 第六十卷之后 · 2026-12-29

**未解决。** 在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 的 `research/20261229-contracted-lines` 接续 `508aed3` 至 G3472。[论文](./axis-20261229/book.pdf)和[验证记录](./axis-20261229/verify.log)已保存。下列为有适用条件的手写成果，需继续独立复核。

| 范围 | 本轮得到 | 尚缺 |
|---|---|---|
| 单前缀且 $W=3$ | [G3402](./axis-20261229/twomarks60.md) 排除 $n=2$，包括 $r=2$ 的三组旧例外。[G3409](./axis-20261229/twoorbits60.md) 排除两个完整旋转轨道。 | 其余标记、非单前缀及小差值。 |
| 公共分母三 | [G3421](./axis-20261229/blocks60.md) 给块大小整除终式图数，[G3422](./axis-20261229/crossing60.md) 在 $W=6$ 时迫使其他来源跨块。[G3444](./axis-20261229/largest60.md)–[G3454](./axis-20261229/smallkernel60.md) 给出最小非平凡中间域及内部群约束。 | 排除本原情形、非正规内部层及可能的三阶作用。 |
| 普通伴随 | [G3425](./axis-20261229/manysections60.md) 对多像给出整盘远支。[G3435](./axis-20261229/companion60.md) 在单前缀、$W=3,r>3$ 下排除一次普通伴随。 | 更高次数、混合分量和未分类无穷支。 |
| 一般路线 | [G3463](./axis-20261229/lineconclusion60.md)、[G3467](./axis-20261229/arbitraryedge60.md) 补上共线分支并处理四面体一条棱上的任意重根。 | 顶点根次数重复、更多支撑和从任意候选域到方程的归约。 |
| 复核 | [G3469](./axis-20261229/axisreview60.md)–[G3472](./axis-20261229/phasereview60.md) 复查端点取值、Hessian、齐次校正和相位比较。 | 未将几何、赋值和积分论证全部形式化。 |

所有图阶数、目标总次数和支撑指数均按各节原文的记号使用。本卷前后两部分 $p,q$ 的归一化不同。

## 第五十九卷之后 · 2026-12-29

**未解决。** 第 59 卷从 `cc056e9` 推进到 G3391。[论文](./five-terms-20261229/book.pdf)与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 已保留。以下结论都有手写推导，尚待从全部前提独立复核。

- 路线 A 将 [G3345](./five-terms-20261229/boundary59.md) 的内部交数至少四同 [G3346](./five-terms-20261229/cubic59.md) 的交点代数长度至多三对照。[G3348](./five-terms-20261229/length59.md) 独立处理有零因子的代数。[G3357](./five-terms-20261229/endpair59.md) 修正了端点二项式的轴外零因子处理。[G3374](./five-terms-20261229/auditdegrees59.md) 去掉最后整数估计对本原系数的依赖。
- 路线 B 在 [G3334](./five-terms-20261229/facecritical59.md)–[G3337](./five-terms-20261229/chain59.md) 中对每个三角形面的全部初值提升使用非固有值曲线的首项。[G3341](./five-terms-20261229/twoends59.md) 仅在同一目标分量的无穷地方比较两个分支。[G3351](./five-terms-20261229/secondlayer59.md) 允许第二层方程有重根。前卷 [G3281](./contracted-lines-20261229/rankdefect58.md)、[G3285](./contracted-lines-20261229/blockdeficit58.md) 的多分量和高次伴随问题仍开放。
- 路线 C 得到 [复合映射的分裂必要条件](./five-terms-20261229/composition59.md)、[五项一般位置结论](./five-terms-20261229/fiveindependent59.md)、[不限项数的非退化边界判据](./five-terms-20261229/arbitrary59.md)，以及 [次数互异时四点共面且无三点共线的结论](./five-terms-20261229/cross59.md)。没有得到任意反例到这些模型的归约。
- 已运行第 10–58 卷默认递归链及第 59 卷默认入口，详见[核验](./VERIFICATION.md)。程序通过不等于整篇证明经形式化。

## 第五十八卷之后 · 2026-12-29

**未解决。** 尚无经严格验证的一般证明或真实反例。[论文](./contracted-lines-20261229/book.pdf)和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 收录 G3184–3330。下列是有逐步手写推导的阶段性命题，整体均未在 Lean 中形式化。

- 路线 A 从 [G3328](./contracted-lines-20261229/auditderivative58.md) 两张参数图反算 (3178)，在 [G3329](./contracted-lines-20261229/auditscope58.md) 核对最低项并列时的负贡献及两个同权分支。[G3208](./contracted-lines-20261229/smallwedge58.md) 与 [G3236](./contracted-lines-20261229/monicsecond58.md) 已保留改正后的次数。G3275 更正为[四次曲面与三次纤维](./contracted-lines-20261229/nextcoefficient58.md)。
- 路线 B 在 $W=3,n=2,r=2$ 的单前缀条件下得到 [一次系数非零](./contracted-lines-20261229/nonzerocorrection58.md)、[一般纤维的两个无穷点](./contracted-lines-20261229/twoplaces58.md)及[额外秩零点的必要条件](./contracted-lines-20261229/rankdefect58.md)。在多方向条件下，[G3284](./contracted-lines-20261229/movesupport58.md) 需要指定支撑条件，[G3285](./contracted-lines-20261229/blockdeficit58.md) 说明取消条件后须由其他轮换补足多少跨块原片。单分歧像及单换位的结论不可推广到所有分量。
- 路线 C 的两种项数分别见 [G3265](./contracted-lines-20261229/supportsize58.md)、[G3308](./contracted-lines-20261229/rectangles58.md) 与 [G3325](./contracted-lines-20261229/fourresult58.md)。对一般中间域，[真实分歧](./contracted-lines-20261229/normalbranch58.md)、[两端分歧的排除](./contracted-lines-20261229/tracedescent58.md)及[对角变换限制](./contracted-lines-20261229/diagonalaction58.md) 不预设固定的非固有值曲线。五项及更多项的普遍处理仍开放。

[验证记录](./VERIFICATION.md) 区分精算、有限样本、Lean 局部引理和几何输入。[下一步](./NEXT_TASK.md) 以五个三维指数点、矩形论证的独立复核和多分量缺口为起点。

## 第五十七卷之后 · 2026-12-29

**一般问题未解决。** 新增 G3069–3183 共 115 章。没有找到经验证的平面反例。下列为本卷手写结论及其适用范围，仍接受独立复核。

- [G3079](./projection-gap-20261228/excludeone57.md) 排除分母三中的 d=1。d=2 由 [G3097](./projection-gap-20261228/balancedend57.md) 分成一处正方向数至少多三，或 (A,B)=(15,6) 两支。没有证明后一系统可实现。
- [G3112](./projection-gap-20261228/onecenter57.md) 在 P(x) 仅一个不同根、无穷仅一有限值末组时给出 t=1。[G3131](./projection-gap-20261228/pointsemigroup57.md) 在 W=3、r>3 时给出单点极阶半群，[G3137](./projection-gap-20261228/modelequivalence57.md) 给出三次曲面的有条件反向构造。
- 在上述单前缀且公共分母为三时，[G3149](./projection-gap-20261228/onegroup57.md) 得几何单值群为交错群或对称群。[G3156](./projection-gap-20261228/phasebound57.md) 排除 W=3、n=2、r>3，[G3157](./projection-gap-20261228/parityaxis57.md) 排除 W=6、K=2。保留 r=2 的二阶修正及多个正方向。
- [G3172](./projection-gap-20261228/twoexceptional57.md) 和 [G3180](./projection-gap-20261228/parallelpencil57.md) 从任意 Keller 对出发，分别限制一类切线方程和任意有理直线族。后者允许各自取正整次幂。没有建立一般非平凡扩张到上述情形的桥梁。

## 第五十六卷之后 · 2026-12-28

一般情形未解决。未得到二维多项式反例。第五十六卷 G2894–3068 研究假设平面反例经 G247 归约后的必要条件，另有若干只针对单个首面方程的存在性结果。

- 已给出特殊底值的活动连通数 pβ，证明局部部分均接到外圈，并核对亏格及各轴同像标号的分配。见 [G2897](./local-fibres-20261227/localroot56.md)、[G2904](./local-fibres-20261227/decomposition56.md)、[G2913](./local-fibres-20261227/axiscosets56.md)。
- 已把开根、切口与终式贡献沿分裂树递推。[G3027](./local-fibres-20261227/depthbound56.md)判定给定节点以下是否还有真分裂。[G3038](./local-fibres-20261227/sufficiency56.md)的充分性允许选取根的位置。
- 已推出全局公共分母 b 至少为三。b 为三或四时各高重根只有一层真分裂。b 为六且第一边分子为一时，下一层的非零轨道重数只能是 4 与 1 或单独 5。
- 仍需同时满足全局截断、根位置、相邻层和有限多项式支撑。单独的首面、覆盖和整数数据均未给出平面反例。详见 [G3068](./local-fibres-20261227/twostepaudit56.md)。

## 第五十五卷 · 2026-12-27

**未解决。** 目前进展是条件定理、局部构造及必要条件。单个终式延拓的全部自由度已在一侧次数界下描述。多个终式的留数不能独立选取。同一对目标限定它们来自同一列高项，见 [G2857](./laurent-moments-20261227/coefficients55.md)、[G2858](./laurent-moments-20261227/support55.md)。

- A 已复核前卷的传递性、绕数及整点输入。新发现的计数风险见 [G2882](./laurent-moments-20261227/twoloops55.md)。两个绕行操作给出的置换不同。
- B 对任意两根的柱面模型给出普通伴随的不可约性与单值群。一般多根有同时不可约开集，特殊三根可分为两条高次伴随。柱面上的实际曲线并非平面反例。
- C 对一般矩形反例，在充分大的 U 上给出覆盖全体边界的共同圆盘。全部活动部分的分量数、次数及 Euler 特征见 [G2885](./laurent-moments-20261227/activedegree55.md) 至 [G2891](./laurent-moments-20261227/squaredegree55.md)。核查 G2887 各根组能否按特殊底值进一步分开，是下轮起点。

## 第五十四卷 · 2026-12-27

从 PR #52 的 6135681 接续至 research/20261227-synchronized-blocks。本文使用的证明分为可独立阅读的几组。

- 单轴块上给定自然标号双射后，[G2583](./synchronized-blocks-20261227/lifting54.md) 将其提升到任一公共循环层。[G2621](./synchronized-blocks-20261227/scalar54.md) 在同高度、同 J 时给出首系数判据。[G2631](./synchronized-blocks-20261227/incidence54.md) 从各类的交换化和高度关联恢复整个联合像。
- [G2638](./synchronized-blocks-20261227/normalcycle54.md) 在指定共轭下给出唯一标号，异核次数两两互素。对承担同一指定自然商的实际块，[G2661](./synchronized-blocks-20261227/multiplicity54.md) 给 m=mₛ+nβz，z 为非负整数。等号时用 G2667 的循环覆盖，严格时沿 G2674 跟踪各处分裂并用 G2681 的整数限制。G2695 的有理模型在有限处失效。
- 两图首式的 P²Q 情形由 [G2706](./synchronized-blocks-20261227/twoquads54.md) 及有限证书补全。对两个不同奇素因子的无周期集合，固定一侧子群阶或分组数时只可能有有限多个指标，见 [G2719](./synchronized-blocks-20261227/fixpower54.md)、[G2728](./synchronized-blocks-20261227/extremes54.md)。G2721 在千万以内作独立有限判定。
- 未解决严格增量在完整局部图上是否存在、一般高次伴随分量、全部分圆指标和一般二维雅可比猜想。[限制和待证连接](./synchronized-blocks-20261227/bridges54.md)。

## 第五十三卷 · 2026-12-27

从 PR #51 的 f69bfb8 接续至 research/20261227-affine-sections。[论文](./affine-sections-20261227/book.pdf) 与笔记 G2443–2571 同源。未取得一般证明或真实反例。

- 已给出推导。在 G317 的充分大参数下，一条非零平移的一次普通分量的首值决定归一化数据及其生成域。G2471 对 N=4 的零平移适用于全部 r，非零平移的排除限 r≤128。G2495 与 G2498 在 G2490 首值分离下适用于分量并。G2500–2513 处理导子和秩零点。G2521 对全部 G317 成立，G2523 的加强调用仿射曲线分类。G2536 是大参数结论。
- 一般群论的 [G2537](./affine-sections-20261227/several53.md) 允许任意传递作用及次数至少十三的异核交错或对称商。[G2549](./affine-sections-20261227/orderbound53.md) 限制传递核情况下的不动比例。两者各有一步用到 Schreier 定理。G2560–2567 另需实际局部盘条件及多次真分裂。
- 已否定的推广。G2518 的横截指数六映射芽违反 G2516 的逐点界。其局部次数九，普通接触二，小于九减六。G2519–2521 另从全局首式得到最低权上界。该芽不提供 Keller 反例。
- 待证。消去全部非零平移、控制随 r 增长的高次分量、处理同核块和一般多轴盘。

## 第五十二卷 · 2026-12-27

从 PR #50 的 ca828fc 接续至 research/20261227-far-orbits。[论文](./far-orbits-20261227/book.pdf) 与笔记 G2317–2442 同源。一般证明和真实反例均未取得。

- 已给出手写推导。G2322 的仿射块次数界，G2346 的固定值定理，G2366 的两两乘法无关性，G2396 的固定次数排除，G2400 的多轴路径，G2411 的小次数等变标号以及 G2422 的任意次数亏格比较。它们各有范围，见[依赖](PROOF_DEPENDENCIES.md)。
- 本轮已复算六个程序及 64 条 Lean 定理。G2431 引用 Schreier 定理，未在 Lean 中重证。G2433–2436、G2440 是独立复核和勘误。手写证明仍须逐项复审。
- 下一步先找非零平移的一次分量能否延拓，以及 G2439 亏格比较如何在多个组间同时成立。单次分裂、其他正亏格轨道和高次伴随分量未一般排除。

## 第五十一卷 · 2026-12-27

从 2f93fbe 接续至 research/20261227-mixed-traces。[中文论文](./mixed-traces-20261227/book.pdf) 收录 G2217–2316，六项精确计算及 53 条 Lean 定理随附。

- Q50.1 有条件解答。G2220–2222 给出混合迹的修正与高阶矩，G2231–2236 在额外相消时仍保留部分差分和带权矩。G2228 在二重指数、素数 N 和 B≥2 时把普通近支放在一个分量上。
- G2269 排除 G317 的首式公共旋转。G2276、G2280 给出商和标量覆盖的群。最小非常数指数是否总为一、纯远分量是否存在以及 G317 能否实现仍未决。
- Q50.3 的截断问题推进到任意真分裂。G2284–2289 恢复实际系数、周期增长及同像方向的有限性。G2293 的最短轨道要求 (2290)。G2294–2306 处理单原始轴但允许多次分数幂分裂。G2309–2311 仅给出向全局传递的条件。
- Q50.2、Q50.4 和 Q50.5 仍开放。所有几何推导都需独立核查。本卷未解决一般猜想。

## 第五十卷 · 2026-12-27

从 db41d90 接续至 research/20261226-boundary-orders。[中文论文](./boundary-orders-20261226/book.pdf) 收录 G2117–2216。证明均受相应章节的假设限制。

**路线 A。** G2191–2193 在 N≥n+3 时为每个非平凡根找出一个分离素位，再用首一除法证明插值矩阵非奇异。G2211 用两个高斯整数证书否定所有根都在单位圆外的加强。G2212–2213 对 d=1 的带极点情形另作结式检验。

**路线 B。** G2185–2186 发现临界像每条远支具有同一首次非整幂阶。G2187–2207 排除任意次数只含近支的普通分量，给出逐分量远支下界。G2208–2210 对临界像纯远分量推出幂和消失及次数界。另一条像的纯远分量和两种像的混合分量仍待分析。

**路线 C。** G2117–2176 在矩形坐标及三类局部图中计算端点、轴像接触、普通解数和原参数周期。G2215–2216 给出首次分裂的目标差阶与两项不同像判据。尚未从局部组推出全局矛盾。

## 第四十九卷 · 2026-12-26

从 7f36040 接续至 research/20261226-axis-defect。[中文论文](./axis-defect-20261226/book.pdf) 收录 G2022–2116。以下“证明”均指在各节所列假设下的手证，形式化范围见[验证记录](VERIFICATION.md)。

**路线 A。** 复核 G2009 的整除及 G2010–2012 的独立变量条件。重复素因子需先用最小变化频率确定可约去的子群大小。平方情形用 G2107 的满列秩。一般固定指数用两次分母隔离，证明 [G2108](./axis-defect-20261226/general49.md)，对 Q48.1 作部分推进。该结论只对充分大 P。

**路线 B。** G2054–2072 对两图系统给出分量交数、无穷余长及删支交长的必要条件。G2078–2082 确定普通平面支的接触和旋转。六重延后型可进一步算取图后的分组，对 [G2097](./axis-defect-20261226/witness49.md) 的五十个 g 无须预设根群。Q48.3 仍缺跨有限点的同步标号与全局可实现性。

**路线 C。** [G2025](./axis-defect-20261226/comparison49.md) 与 G2026 证明交长损失的格长及挠长表达。G2031 给出对称次模性。Q48.2 在光滑图上一条奇异本原像支和厚轴对全部普通支的情形由 G2035–2036 回答。六、七重延后型分别用 G2044、G2047。多轴与循环商仍需额外输入。

**未解决。** 尚无一般 Keller 对的全局矛盾，也未找到真实的二维多项式反例。

## 第四十八卷 · 2026-12-26

从 23c3a3f 接续至 research/20261226-slice-differences。[论文](./slice-differences-20261226/book.pdf) G1932–2021。未得到一般证明或反例。

- Q47.1 中 q≤s<min(P,pq) 的最小周期 pq 已排除。P<pq 见 [G1941](./slice-differences-20261226/order48.md)，P>pq 见 [G2006](./slice-differences-20261226/lastrow48.md)。重复因子用 [G1957–1959](./slice-differences-20261226/square48.md) 和前卷 G1917。三因子以内的 [G1960](./slice-differences-20261226/geometry48.md) 不要求对称或渐近高度。
- 更短的截断在 [G2008](./slice-differences-20261226/unbounded48.md) 得到固定 p,q 和充分大 P 的结果。九组直接证书另见 [G2018](./slice-differences-20261226/pruning48.md)、[G2019](./slice-differences-20261226/certificates48.md)。全体中间素数尚未覆盖。
- Q47.4 在局部有进展。[G1968](./slice-differences-20261226/quotient48.md) 允许多轴与多条伴随分量。对实际芽，[G1985](./slice-differences-20261226/cycles48.md)、[G1988](./slice-differences-20261226/shorter48.md) 给出自身和异支提升的全部周期和交数。G1995–1997 约束六至八重轴同一参数上的混合纤维。全局覆盖还需要无穷端和共同标号。
- Q47.2 的高度缺口、Q47.3 的单个正参数和一般 Keller 对的可逆性均保留。

## 第四十七卷 · 2026-12-26

从 3955c9b 接续至 research/20261223-terminal-pairs。[论文](./terminal-pairs-20261223/book.pdf) G1842–1931。没有一般证明或反例。

- Q46.3 在 η=1 时得到解答。[G1846](./terminal-pairs-20261223/distinct47.md) 证明终点首式必不同，[G1848](./terminal-pairs-20261223/remove47.md)、[G1849](./terminal-pairs-20261223/half47.md) 给公共截断长度与覆盖一半的充分条件。允许 r₀=0。严格宽度且 η≠1 时首式相同须另用 [G1877](./terminal-pairs-20261223/radial47.md)。
- Q46.2 的一个替代方向已推进。覆盖实区间的检验见 [G1866](./terminal-pairs-20261223/bounds47.md)，高度范围见 [G1867](./terminal-pairs-20261223/explicit47.md)。未处理所有小素位上的合并与降次。
- 严格宽度下，[G1889](./terminal-pairs-20261223/two47.md) 排除 L>1 且 η≠1。其余由 [G1900](./terminal-pairs-20261223/finite47.md)、[G1901](./terminal-pairs-20261223/twomillion47.md) 处理充分大及二百万以内的高度。没有推出 r₀=0 时 η=1。
- 一元方程在 [G1917](./terminal-pairs-20261223/criterion47.md) 下参数集有限当且仅当 gcd(m,D)≤s。首个未处理的交叉周期见 [G1930](./terminal-pairs-20261223/otherperiod47.md)。这些结论仍依赖无限参数假设，Q46.1 和 Q46.4 保留。

## 第四十六卷 · 2026-12-23

从 3dda604 接续至 research/20261223-critical-axis。[论文](./critical-axis-20261223/book.pdf) G1755–1841。一般猜想仍开放。

- Q45.1 部分推进。在 G1716 的全部前提下，c 必偶，故由 [G1792](./critical-axis-20261223/exclude46.md) 排除 r₀=0，[G1797](./critical-axis-20261223/axislead46.md) 还要求 r₀ 为偶数。其余临界点相容性待证。
- Q45 的奇矩方向新增 [G1764](./critical-axis-20261223/powers46.md)、[G1777](./critical-axis-20261223/general46.md)、[G1784](./critical-axis-20261223/fifth46.md)。固定附加因子只要求指数充分大。
- 严格宽度、对称、C=2 时，两端首式必不同，公共截断覆盖一半以上。由 [G1824](./critical-axis-20261223/million46.md)、[G1831](./critical-axis-20261223/liftedpair46.md) 得固定高度下的条件有限性。[G1835](./critical-axis-20261223/coverage46.md)、[G1838](./critical-axis-20261223/fivebyfive46.md) 排除满足指定素因子条件的单独正参数。上述结论没有排除全部参数。

## 第四十五卷 · 2026-12-22

从 ccfe6d6 接续至 research/20261222-odd-moments。[论文](./odd-moments-20261222/book.pdf) G1682–1754。一般问题仍开放。

- Q44.1 部分推进。[G1691](./odd-moments-20261222/exclude45.md)、[G1692](./odd-moments-20261222/powers45.md)、[G1695](./odd-moments-20261222/interval45.md) 各给端点对称的充分条件。G1705 的对称端点界也允许宽度取等。
- C=2、A≥3，且 c−1 的最小素因子至少 23 时，无须对称也有[分裂重数下界](./odd-moments-20261222/forced45.md)。在对称情形，某些点必须违反 G1724 的局部极阶界，这些点都有[受限的平方首式](./odd-moments-20261222/onefamily45.md)。[G1737](./odd-moments-20261222/centerend45.md) 给出非空中心簇的精确长度。
- [G1743–1746](./odd-moments-20261222/criterion45.md) 独立解决第一函数为 w^m+y^n、曲线为 w=φ(y)、n>m ord φ 的局部体积问题。完善了 v=0 的局部判据。全局多项式相容性仍未证。

## 第四十四卷 · 2026-12-22

从 10af239 接续至 research/20261222-linear-center。[论文](./linear-center-20261222/book.pdf) G1605–1681。一般问题仍开放。

- Q43.1 的一次中心已在指定条件下排除，见 [G1613](./linear-center-20261222/entireedge44.md)。[G1631](./linear-center-20261222/commonzero44.md) 单独处理最高外积有一个单零的模型。两个结果均不从总次数候选推出。
- 总次数下界依次到 [96](./linear-center-20261222/ninetysix44.md)、[98](./linear-center-20261222/to9844.md)、[99](./linear-center-20261222/lastseven44.md)、[100](./linear-center-20261222/hundred44.md)。沿用几何输入和跨卷计算，量词包含任意源坐标和任一非常数目标拉回。两偏次数下界仍为 18。
- [G1643](./linear-center-20261222/capacity44.md) 给出分组插值条件。[G1665](./linear-center-20261222/eachresidue44.md) 逐中心取留数。一般分母、多重匹配和高次伴随分量仍未统一。

## 第四十三卷 · 2026-12-22

从 4df2d21 接续至 research/20261222-remainders。[论文](./remainders-20261222/book.pdf) G1533–1604。一般问题仍开放。

- [G1533](./remainders-20261222/moments43.md) 得到全部负次系数的分组公式。[G1535](./remainders-20261222/fifteen43.md) 和 G1536 同时处理 (45,15,3,2) 的两种标签数。G1548 保留等号处多出的有理函数。
- G1556、G1569、[G1588](./remainders-20261222/ninety43.md) 逐步给出任意源坐标、任意非常数目标拉回的偏次数至少 18、总次数至少 90。用到以前各卷与本卷的几何输入和有限表，不要求固定比后最小性。
- G1589–1594 是纵向二次式的独立形状定理。G1595–1600 排除指定首边族中的 K≥2。K=1 的第一层含有新的二次项，未由此排除。多横极轴和高次伴随分量仍未统一。

## 第四十二卷 · 2026-12-22

从 aee4bdd 接续至 research/20261222-traces。[论文](./traces-20261222/book.pdf) G1448–1532。一般问题仍开放。

- [G1465](./traces-20261222/exclusion42.md) 排除 (28,8,3,2)，解决 Q41.3 的这部分。G1486 在含一个单因子的假设下排除全部重数至多二的齐次首式。G1502 与 G1510 给出三比二短边至少十、任意奇比二短边至少八。
- [G1516](./traces-20261222/toptrace42.md) 对奇次和二次的迹作两端比较。[G1521](./traces-20261222/sixteen42.md) 将任意源坐标中非常数目标拉回的偏次数下界提高到 16。[G1528](./traces-20261222/seventy42.md) 将总次数下界提高到 72。这些依赖精确表和历史引理，无需 G1339 的最小性。
- G1522–1525 处理余式次数和七比二的多个底值。尚未统一允许更早非整幂或任意不同首次分拆。前卷的跨组高度次数下界 1074 仍限于相应最小性条件。

## 第四十一卷 · 2026-12-22

从 46dd79f 接续至 research/20261222-heights。[论文](./heights-20261222/book.pdf) G1334–1447。未得到一般证明或真实反例。

- 一般矩形反例的高重根有 [A_c−B≥8](./heights-20261222/gap41.md)，B>4 时至少为 9。G1415–1419 求任意源坐标中偏次数最小的目标多项式。G1428–1430 将各条高重路径的真分裂约束到同一组特征指数。结合有限计算得 [G1440](./heights-20261222/fiftysix41.md)。G1441–1443 给出低重根轨道的全部轴计重、横向下界及未取整的取等条件。
- 取 G1339 的最小反例，G1340 的跨组分量唯一。其高度次数为偶数，至少为 [$(pq-p-q)A^2-A+2$](./heights-20261222/order41.md)，又至少为 [1074](./heights-20261222/stronger41.md)。没有统一上界。
- G905 的两个高重底值下，G1403 得 $(q-1)L\ge\sigma\tau$，G1404 得 $c\ge5$。G1414 的实系数正性只验证 $4\le c\le28$。多底值路线有单独的前提。

## 第四十卷 · 2026-12-22

从 4be1370 接续至 research/20261222-action。[研究论文](./action-20261222/book.pdf) G1254–1333。以下为本卷中的条件性手证，供独立复核。

- [G1269](./action-20261222/classify40.md) 对一般三次高度投影给出有理对应的中心和极阶。两个高度的次数 n 与固定一个源点后的次数 d_Z 不同。
- 在 [G1278b](./action-20261222/kummerfield40.md) 的最小性和 d_Z>1 下，[G1282](./action-20261222/recheck40.md) 排除只有两端分歧的可能。另有零极限时，依次排除[四次](./action-20261222/fourth40.md)和[五次](./action-20261222/fifth40.md)。纵首系数仅有一个不同根时，由 G1256 得同一次数下界。未排除极线上的自对应。
- 多底值路线在 G905 假设下，[G1323](./action-20261222/two40.md) 只剩 u=2、M=2、h=1、q≥3。这个 M 不计一般非固有值集的分量数。两底值在 r₀>0 且 4≤c≤96 时必须 β₋=−β₊，见 [G1330](./action-20261222/finite40.md)。
- 未证明或否定一般猜想，未构造出真实反例。

## 第三十九卷 · 2026-12-22

在 research/20261221-critical 从 9823aaf 接续。[中文论文](./critical-20261221/book.pdf) G1161–1253。以下手写证明仍须独立复核。

- 对 G905 的分拆，[G1184](./critical-20261221/two39.md) 排除 q=2，[G1215](./critical-20261221/between39.md) 将水平开根阶与底值数限制为 u=2、M∈{2,4}。四点时 [G1218](./critical-20261221/rigidity39.md) 还有 r=0、p+q=2c−3。此处 M 不等于一般非固有值集的分量数。
- [G1225](./critical-20261221/coincident39.md)、[G1228](./critical-20261221/unbroken39.md) 给出同像曲线的两条刚性判据。[G1231](./critical-20261221/horizontal39.md) 排除两条不同水平线有相同的像。若存在非对角分量，[G1236](./critical-20261221/fibers39.md) 要求它在每个非零水平高度给重合点。
- [G1242](./critical-20261221/trace39.md) 证明各分量上两个横坐标的迹分别为常数。[G1246](./critical-20261221/potential39.md) 给出逐分量的双有理模型。投影次数一被排除，二次只余 [G1248](./critical-20261221/birational39.md) 的有理自对应。高次、模型降阶和极线仍待处理。
- 未找到一般性证明或真实反例。

## 第三十八卷 · 2026-12-21

在 research/20261221-moments 从 7201ebe 接续。[论文](./moments-20261221/book.pdf) G1084–1160。以下为手证结论，仍应独立复核。

- [G1085](./moments-20261221/bound38.md) 与 [G1115](./moments-20261221/sharp38.md) 给出有限逃逸的最优严格不等式 2ρ<e。G1089–1093 实现每个 e≥2。这回答了 Q37.1 的逃逸部分，未产生一次分量。
- 在 G1094 的全支撑公因子与最高次数公因子相等的情形，[G1104](./moments-20261221/symmetry38.md) 在临界点非退化等假设下计算外层开根后无重根的逃逸点。[G1121](./moments-20261221/halves38.md) 从无穷高度计算总次数。G1106–1112 对指定的重根作拼合，尚无完整的重根分类。
- [G1127](./moments-20261221/kummer38.md) 至 G1134 完整解出 n=8、H=T^12−3T^(−4)/8 的非零高度模型。正规化亏格七，十九张覆盖在零上指数为 5、7、7，在无穷上为 19，另有十六个单分歧值。它的单值群只描述该投影。
- [G1143](./moments-20261221/idempotent38.md) 和 [G1151](./moments-20261221/back38.md) 给两种一般等价判据。若有反例，G1150 的开闭分量对最后 2D 个开根矩的一般投影次数为 (A−B)C_(D−1)。这里 C 为 Catalan 数。G1156 验证了一个平移齐次的子类，未证所有数据满足相交条件。

## 第三十七卷 · 2026-12-21

在 research/20261221-germs 从 0021200 接续。[论文](./germs-20261221/book.pdf) G1004–1083。以下是手证结果，独立复核仍应继续。

- Q36.1 的局部方程和 Q36.2 的特征指数由 [G1004–1015](./germs-20261221/positive37.md) 处理。G1020–1028、G1032–1038 给[非一般投影下的局部实现](./germs-20261221/realization37.md)，依赖带权树存在定理。重叠部分见 [G1039](./germs-20261221/earlier37.md)。
- [G1040](./germs-20261221/entire37.md) 同时规范化整条轴。G1045–1053 给导数结式、有限解、本原性与孤立点的等价、各处长度的乘积及分歧指数的最小公倍数。G1054 的互素长度和 [G1072](./germs-20261221/fourmass37.md) 的四重投影长度可显式求值。
- [G1056](./germs-20261221/curve37.md) 取最后一个矩 τ 为参数。运动分量在有限 τ 处有系数极点必满足 τ=0、d>1。设最大根极阶为既约 b/D，点上 τ 的分歧指数为 e，则 [b<e](./germs-20261221/ramification37.md)。故一次分量全是多项式截面。G1061 和 G1065 给一般等价问题，并未否定一次分量存在。
- Q36.3 在 G905 下由 [G1066–1069](./germs-20261221/manyaxes37.md) 确认无穷轴本原，矩曲线的相应正规化恢复 λ^u=F。G1076 给总次数上界。[G1077–1080](./germs-20261221/poles37.md) 把 G981b 所需的公共根重数从二提高到三。未处理全部素数指数情形，合数及其他分拆仍开放。

## 第三十六卷 · 2026-12-21

在 research/20261221-lines 从 30a1583 接续。[论文](./lines-20261221/book.pdf) G930–1003。以下次数下界为手证和精确计算共同支持的条件结论。q 表示较小目标次数参数，与函数域次数不同。

- [G947](./lines-20261221/theorem36.md) 排除 G930 的两个平行零位系统。[G949–954](./lines-20261221/allorders36.md) 给出全阶代数原函数与等重分离距离表。G955 处理 u=2。[G959](./lines-20261221/sixth36.md) 和 G960–974 处理 u=3 的两层及轮换情形。合并 G892 得[单底值 q≥3](./lines-20261221/lowerbound36.md)。
- [G978](./lines-20261221/resultant36.md) 在 G905 假设下给出两导数结式阶 D−e−1。若 r=0，轴上导数最大公因子次数至少 pq。[G980](./lines-20261221/local36.md) 给独立的局部整除定理。q=2 且横向指数为素数时，[该公因子必有重根](./lines-20261221/squarefree36.md)。
- [G984–991](./lines-20261221/twoends36.md) 用两个高重底值给出同一 Laurent 系统的两个极点。两端的初始修正必不等。[G992–997](./lines-20261221/otherend36.md) 通过六次多项式关系得矛盾，故 G905 中 M=2 推出 q≥3。M=3 已由 G921 排除。q=2 仍余 u=2、偶数 M≥4 与 u=3、M=6。
- G998–1001 独立检验对称模型较弱的系数输入。所有一般几何假设、其他分拆或多层结构仍须逐项核对。未得到适用于任意反例的排除。

## 第三十五卷 · 2026-12-21

在 research/20261221-single 从 f461aad 接续。[论文](./single-20261221/book.pdf) G861–929。一般输入保留 G660、G716 和分离树。没有证明任一假想反例都属于本卷的首次分拆。

- [G861–869](./single-20261221/two35.md) 从 (1,k) 得 B=cu。u=1 时给出两坐标及反向构造，包括六次参数 k=5 的三行。[G871–874](./single-20261221/residue35.md) 给交环上的非退化留数配对。尚未找到满足反向条件的多项式。
- [G886](./single-20261221/quotient35.md) 排除有界临界值的指定二次与奇次恒等式，[G888](./single-20261221/limit35.md) 给无界情形的次数约束。配合旋转界，u=1 时必有 q≥3。任意 u 的 [q=2 仅余两行](./single-20261221/more35.md)，且单根底多项式时不能有[共同无穷中心](./single-20261221/finite35.md)。
- [G905](./single-20261221/many35.md) 的全部高重底值为同型分拆、无低重根、u>1。该条件下 [M=3 被排除](./single-20261221/exclude35.md)。若 G890 的 A=1，只余 u=2 且 M≥4 为偶数，或 (u,M)=(3,6),(4,4)。
- [G922](./single-20261221/rank35.md) 在四次纤维参数下排除 q=15，得到 q≥17，p=(3q−1)/2≥25。与六次参数中 q≥17 的分支是两个不同方程。
- [G925–927](./single-20261221/twochange35.md) 将 q=u=2、单底值、一次分离的双无穷中心化为两条零线的雅可比等式。此时的临界值计数尚未闭合。

## 第三十四卷 · 2026-12-21

在 research/20261221-six 从 3940f23 接续。[论文](./six-20261221/book.pdf) G800–860。以下是保留 G660、G716 和分离树前提的手证与指定次数的计算排除，二维雅可比猜想仍未解决。

- 五次参数排除 [(3,1,1)](./six-20261221/eliminate34.md)、[(2,1,1,1)](./six-20261221/count34.md) 和 [(2,2,1)](./six-20261221/factor34.md)。仅余 (4,1) 的两种次数关系，均须检验 G790–791。
- 六次参数[首次之后只有终点](./six-20261221/depth34.md)，[高重底值唯一](./six-20261221/apply34.md)。当 hχ=2 时只余 k=5，q=2n−1、p=5n−3 且 [n≥9](./six-20261221/eight34.md)。两条重一极轴和一条重二极轴均在范围内。
- hχ=1、k=4 的两行均有 [q=3r+1、p=4r+1、r≥8](./six-20261221/basechange34.md)。J=24 时另有 [指数二子域](./six-20261221/subfield34.md)。hχ=1、k=5 的三行仍未处理完毕。局部域包含推论不自动升为整个源域的结论。

## 第三十三卷 · 2026-12-21

在 research/20261221-rotation 从 bd9b85a 接续。[本卷论文](./rotation-20261221/book.pdf) 包含 G747–799。没有得到一般证明或真实反例。

- 依赖 G660、G716 和负阶分离图。在每个非终点，[G777–780](./rotation-20261221/marks33.md) 给出临界非零项和全部更高项的整除式。[G781](./rotation-20261221/depth33.md) 用严格下降的除数限制全体不同临界指数的数目，至多为 B/hχ 按重数计的素因子数。[G782–784](./rotation-20261221/cap33.md) 对固定 B 限制极阶系数和终点的次数关系，仍允许无穷多个 p,q。
- [B=3](./rotation-20261221/three33.md) 排除。[B=4](./rotation-20261221/ratio33.md) 只有 2p=3q−1，且 [q≥15，q 模六为三或五](./rotation-20261221/bounds33.md)。必须有 (762a) 的多项式解。[G763](./rotation-20261221/reverse33.md) 另核反向构造。[G793–795](./rotation-20261221/endpoint33.md) 的特征二排除有适用范围，尚余混合端点及外侧。
- [B=5](./rotation-20261221/list33.md) 留下五条次数关系。仅 (4,1) 分拆导出 [G790](./rotation-20261221/sizes33.md) 的平方行列式。[G791](./rotation-20261221/criterion33.md) 的额外正则条件不可省略。

## 第三十二卷 · 2026-12-21

在 research/20261221-trees 从 7ac38b2 接续。[本卷论文](./trees-20261221/book.pdf) 未给出一般猜想的解。

- [G693](./trees-20261221/bound32.md) 排除 G680a。对 ed=2 必须保留不同截断与偶数旋转。ed=1 仍有一张同伴图。G694–715 对多个分量建立接触、解消及行列式关系。
- [G721–723](./trees-20261221/high32.md) 证明任一高重底值在补点处强制分叉，给出亏格及高重根数上界。使用 G660 中的 Keller 归约和 G716 的直线纤维化。没有以低亏格作为普遍假设。G725–734 比较两个投影并控制非高重底值处的截断。G738 只保留一个局部次数二的低重数列。
- [G739–744](./trees-20261221/resonance32.md) 沿负阶的根簇逐层分离。首个整数满足 2≤ℓ*<B_t，故 B_t≥3。终点按 (742) 计数，给出严格强于 (663a) 的极阶界。其几何前提和全部投影次数仍需持续独立复核。

## 第三十一卷 · 2026-12-21

从 832318d 在 research/20261221-split 完成[本卷论文](./split-20261221/book.pdf)。一般猜想仍未解决。

- 对 [G650](./split-20261221/points31.md) 的二次关系情形 II，已证明 [G676b](./split-20261221/unique31.md)。两个最高部因子对应的底值相同，全部极组给出唯一的高重根。允许相同因子和同一个额外极点。不排除低重根。
- [G660–661](./split-20261221/constant31.md) 与 [G663](./split-20261221/deficit31.md) 对满足相应纤维化条件的任意中间域给出极组首系数刚性和按底值分配的次数缺额。G662 另用辅助余式的有界性。
- [G678](./split-20261221/triple31.md) 保留 (1,1)、(1,2)、(2,1) 三种首项类型。ed=2 时 [G679](./split-20261221/lift31.md) 给出雅可比子式次数小于 B_t，排除零标记及 H 同一值上的两份次数均给 V 极点的情形。两份截断相同时，[G680a](./split-20261221/prefix31.md) 与 [G683c](./split-20261221/balance31.md) 要求一个不分歧的额外极点及 m≥2。
- 未完成一般二次关系、任意投影次数和非固有值集的统一处理，尚无真实反例。

## 第三十卷 · 2026-12-21

从 49809e4 在 research/20261220-discriminant 续写[论文](./discriminant-20261220/book.pdf)。一般猜想仍未解决。

- 在 G593 的情形 I，允许多条真轴和多条特殊线。G645 以[有限端向量和](./discriminant-20261220/aggregate30.md)排除有限真轴，G646–647 用[奇重原点修正](./discriminant-20261220/fractional30.md)排除星号线重数大于一。G632–644 排除其余 B>mr+1 分支。因此由 G605–607 得到平面和 a 整除 r+1。
- G611–619 在上述前提下确定 K_i=g 和 R_i=λ_i=l_i，并得到[多根坐标](./discriminant-20261220/change30.md)。G623–630 通过次数下降推出[有限串判据](./discriminant-20261220/criterion30.md)。未解出 (630a)，也未断言所有候选只有一条真轴。
- G620–622 对特征三余式 l=3 的六个分支得到单位理想。在情形 I、m=3、r=1、q=21 时排除奇重型，混合型仅得估值限制。l=4 起有一列剩余域解，没有特征零提升。
- 证据有书面条件推导、四项计算及 44 条 Lean 声明。独立核查范围见[验证记录](VERIFICATION.md)。

## 第二十九卷 · 2026-12-20

基于 f14c772，在 research/20261220-reconstruction 续写[论文](./reconstruction-20261220/book.pdf)。一般猜想未解决。下列结果均保留所在章节的前提。

- [反向构造](./reconstruction-20261220/construction29.md)及[多根推广](./reconstruction-20261220/general29.md)把特定的行列式解变成反例。对二次首坐标，[线性判据](./reconstruction-20261220/criterion29.md)由奇次递推及一个留数组成。无实际解。
- [单变量方程](./reconstruction-20261220/recover29.md)的二进限制和三进余类证明排除 N 模三余一。由 G569，在情形 I、m=3、r=1 时 q 模六余一都排除。另在奇重型排除 q=15，混合型 q=15 只得到[有前提的估值限制](./reconstruction-20261220/faces29.md)。
- [两套直线纤维](./reconstruction-20261220/second29.md)给出共同底值、各特殊线的接触阶、无穷旋转与一个高重根。任意条特殊线下由 [G604](./reconstruction-20261220/squares29.md) 有 B ≥ mr+1，等号推出 [G607](./reconstruction-20261220/escape29.md) 的平面。严格不等、真轴数目和其余关系类型仍开放。
- 证据为书面条件推导、七份精确计算与 56 条 Lean 声明。具体覆盖范围见[验证记录](VERIFICATION.md)。

## 第二十八卷 · 2026-12-20

从 42ca3eb 接续到 research/20261220-vertical。[论文](./vertical-20261220/book.pdf) · [适用范围](./vertical-20261220/end28.md) · [下一轮](NEXT_TASK.md)

- 路线 A 在前卷情形 I 中复查伸缩纤维标记计数、真轴在循环商上的光滑提升、特殊纤维的重数和除子类群。注意记录共值支与真分歧的区别。
- 路线 B 先按每条特殊分量分配真轴交数。恰两分量时，用新的源平面、无穷根组、局部幂零性和循环群特征标得 aK=mr+1、a 整除 r+1、R=a、A=mK、B=aK。当 a>2 时 r 至少为 2a−1。
- 路线 C 提出有理导子首指数测试。对 C=1 的剩余情形获得行列式 (569)，任意 r 的奇次项须满足 (571)。三次和五次伴随的部分小次数已排除。
- 仍缺一般论证。未证明 C=1，未排除多条特殊分量、两个一次因子和较高投影次数。

## 第二十七卷 · 2026-12-20

从 8c110be 接续到 research/20261220-relations。[论文](./relations-20261220/book.pdf) · [证据边界](./relations-20261220/end27.md) · [下一轮](NEXT_TASK.md)

- 路线 A 复查 G512–515 的特殊底值、开集提升和横向重数。发现两个不同参数支确实可有同一首值，已用解析图与正规化分开检查。
- 路线 B 证明局部曲线覆盖次数整除 pq 与 (p+q)m−1。在任一方向投影次数低于对应的 q 或 p 时，所有组都能使用伸缩纤维计数。
- 路线 C 在 a₀=2<q 的情况下排除 V² 系数为常数。最高部仅一个二次因子时，得到收缩底值的共同多项式、首一表示与特殊纤维循环图。两个一次因子的情形仍有不同的判别式限制。
- 这些是有假设的书面推导。未排除全部二次关系，也未排除常数一的延后首次归零。没有一般证明或反例。

## 第二十六卷 · 2026-12-20

从 e5bea3e 接续到 research/20261220-remainders。[论文](./remainders-20261220/book.pdf) · [证据范围](./remainders-20261220/end26.md) · [下一轮](NEXT_TASK.md)

- 路线 A 完成 G485–489 的复核和显式基。一般右端即使加入梯形约束也有任意长链。
- 路线 B 对全部根组和所有平行直线得到局部商公式。移动中心的常数项可能受异组干扰，非恒定部分不受影响。
- 路线 C 在归约矩形条件下排除两种有理表示，推出 G515 的参数限制。G510 的额外有界条件只用于 G511 及 G514b 中的总映射次数界。
- 书面证明仍需独立审查。未排除常数一的延后归零及二次以上代数关系，未解决一般猜想。

## 第二十五卷 · 2026-12-20

从 725f1b2 接续到 research/20261220-widths。[论文](./widths-20261220/book.pdf) · [证据范围与下一步](./widths-20261220/end25.md)

- 条件手证。G463–473 给出真分裂严格界、低重后继与负幂截断的对应、各局部小盘的片数和多孔底的连通公式。G474–476 另假定无序片对传递。几何接入路和解析拼接仍需复查。
- 复核与局部构造。G462、G477–483 与 C6–7、C16–17 多有重合。固定两项式首坐标后，还得到高次首幂的排除和单位固定为一时的障碍。所有这些构造都允许或要求临界轴。
- 一般路线。G484–489 的矩阵对每个固定的无临界点多项式首坐标是有限的。待证命题是到达零向量时必一步归零。现有测试没有在多项式输入中发现延后归零。一次归零只说明这一个方向有低次伴随解。
- 六个程序、78 条 Lean 声明和日志均已复算。形式化只覆盖指定步骤。没有一般证明或真实反例。

## 第二十四卷 · 2026-12-20

从 9e39b10 接续至 research/20261220-layers。见[本卷](./layers-20261220/book.pdf)与[适用范围](./layers-20261220/end24.md)。

- 已给出条件下的手证。G435–445 复核共同标号，增加分层和循环同余信息。G442–453 对一般矩形推导外盘的连通部分、亏格、每一真分裂的次数和转角上界。G453 另要求各极轴都是真分歧轴。
- G454–459 给两条独立的单特征对整除论证，并用反演处理多特征对。在整条光滑图上，若横截指数至多五，轴到像正规化的参数多项式是一次或幂形。G460–461 否定两种不加限制的推广。
- 待验证部分包括跨层双盘的共同标号、一般单值和多条轴同时实现的几何条件。形式化及有限检查均未覆盖全篇。未发现一般证明或真实反例。

## 第二十三卷 · 2026-12-20

从 694ece8 接续到 research/20261220-packets。见[论文](./packets-20261220/book.pdf)和[结论范围](./packets-20261220/end23.md)。**一般问题未解决。**

- 审查。沿一般纤维的实际 Puiseux 根核对终点和，保留降重余项。对 G429 的八行，开根换图和柱面递推均给空结果，另有手算排除。
- 多像。G416–420 确定共同标号下片数、Euler 数和二重情形的圆盘分配。G421–425 允许各轴在不同高度停止。G426–429 在二至四条二重极轴、其他方向无分歧和无序片对传递下排除全部有限像支都光滑，不要求同像。
- 一般方向。G430–432 在独根、零端无分歧时排除 $J>0,\ J\mid m$，未限制极轴的惯性或条数。G433 的次数检验仅依赖局部微分方程、整数与旋转条件。尚须处理有分歧的零端、多根、非光滑像支及相容的全局拼合。

## 第二十二卷 · 2026-12-20

由 1f19ef2 续建于 research/20261220-ramification。见[中文论文](./ramification-20261220/book.pdf)与[复核范围](./ramification-20261220/end22.md)。**尚无一般证明或反例。**

|假设|本卷推导|限制|
|---|---|---|
|任一中间层|[G380–384](./ramification-20261220/review22.md) 复核循环图及第一交数|第二交数依赖局部群|
|无序片对传递|[G385](./ramification-20261220/joint22.md) 同时标记各轴，[G391–392](./ramification-20261220/multi22.md) 处理多特征对|下界可能不取等|
|长边方向全为同像二重轴且多叶|[G393–396](./ramification-20261220/values22.md) 极阶相等，自身分离高度为二，盘中单值由多项式给出|其他方向仍可另有真像|
|本原覆盖、一般纤维次数互不整除|[G397](./ramification-20261220/pencil22.md) 不降次临界纤维有非浸入点|降次时归纳失效|
|G393 加唯一真像、无序片对传递|[G398–412](./ramification-20261220/polygon22.md) 有限切向总阶至少三|共同的几何与终点公式仍需独立审查|

## 第二十一卷 · 2026-12-20

由 d3a2d54 续建于 research/20261220-orbits。新增 G348–379，见[论文](./orbits-20261220/book.pdf)和[复核范围](./orbits-20261220/end21.md)。**仍无一般证明或反例。**

|使用的假设|本轮结论或手证|保留的缺口|
|---|---|---|
|第十九、二十卷的两图方程|[G348–349](./orbits-20261220/remote21.md) 差商控制有限分歧，限制只有近支的伴随分量|临界像仍容许特殊恒等式|
|固定 Keller 映射|[G350–353](./orbits-20261220/rigid21.md) 平面开集换图与循环商|仍须约束唯一重纤维|
|G247 矩形|[G360–365](./orbits-20261220/separate21.md) 首差传递及两个方向像分离|同向多轴和非本原参数|
|任意本原中间覆盖|[G368–372](./orbits-20261220/giant21.md) 给出群含交错群的推导|外部分类和曲面交数尚待独立复核，仍有两种群|
|固定目标比的最小矩形|[G366–367](./orbits-20261220/each21.md) 商中各极轴仍分歧，[G373](./orbits-20261220/small21.md) 补齐小次数位移核|不能假定任意原映射只有一个循环层|
|某像惯性全为换位及不动点|[G374–376](./orbits-20261220/hodge21.md) 同一分裂面及二阶指标检验|联合其他分量或高阶惯性尚未处理|

[G377](./orbits-20261220/trace21.md) 给三次商的另一条迹证明。[G378](./orbits-20261220/audit21.md) 复查中间曲面换底。两者均为手证。

## 第二十卷 · 2026-12-20

从 fed64d5 在 research/20261220-contact 续建，新增 G312–347。见[中文论文](./contact-20261220/book.pdf)和[证据边界](./contact-20261220/end20.md)。**仍无一般解答。**

|对象|本轮推导|仍需处理|
|---|---|---|
|任意 Keller 反例|[G333–338](./contact-20261220/transfer20.md) 两类边界、推前拉回和精确秩。G339–342 限制次数三中间扩张|第二类上既有真分歧又有未分歧，及更高次数|
|固定互素次数比的最小矩形|[G343–345](./contact-20261220/cyclic20.md) 按 $A+B$ 下降。真中间域上方为单一循环层的子扩张|本原反例、循环层上方及几何输入复核|
|函数域自同构|[G346](./contact-20261220/symmetry20.md) 不假定极小性，一项坐标可给群阶|中心及其他极点的同时制约|
|两图系统|[G317–328](./contact-20261220/cover20.md) 各行有限性、单值群、局部长度和伴随分量的近远支约束|全局存在性及未分类的首项重合|
|短边六，长边三十|[G312–316](./contact-20261220/finite20.md) 甲行只余 $r\ge9$。G329–332 审查对合和正则性|甲行无界参数及乙丙丁|
|其他短边|四、五、六的十五重根仍按[上卷](./square-20261219/end19.md)|四的 Abel、五的平方系统、六的标量式、更高任意短边均未解|

## 第十九卷 · 2026-12-19

研究分支 research/20261219-square 从第十八卷 6b29b28 续建。新增 G264–311，见[论文](./square-20261219/book.pdf)及[复核边界](./square-20261219/end19.md)。原猜想未解决。

|对象|列明前提下的推导|未解决处|
|---|---|---|
|任意矩形|G276–281 控制双向截断、迹、次数及低重根。G297–298、G309–310 给出一般插值界和取等条件|高重根处的亏损及两目标之间的相关性|
|短边四|保留 G150 和 G257 的等价问题|Abel 方程的全次数判定|
|短边五|G264–275 的平方系统各须 $r\ge8$，II 的 $r$ 为偶数。G292–293 给出有限曲面和秩零点限制|无界 $r$，全局相容性|
|短边六，十五|G282–291、G294–296 给出单根和标量方程，$p=5r+2,q=2r+1,r\ge8$|无界 $r$，含重合中心|
|短边六，三十|G299–308 得到单根及甲乙丙丁四行，均有直接反向检验|四个无限族|
|更高短边|可用新的一般引理|尚无穷尽归约|

十五和三十是长边指数 $A$，短边指数为 $B$，$p,q$ 是互素的目标倍数。固定参数的秩证书涉及该参数下的所有复系数。用于几何结论仍须引用必要性链，相关手证待独立复核。

## 第十八卷 · 2026-12-19

**未完成。** 最新论文为[第十八卷](./rulings-20261219/book.pdf)。第十七卷 G237 的条件下界继续保留。本卷的短边归约另有一条不引用 G237 的路径，见 [G262](./rulings-20261219/independent18.md)。

- **有手证，待独立复核。** [G239](./rulings-20261219/exact18.md) 至 [G243](./rulings-20261219/hamilton18.md) 分开处理仿射底和完备底。G241 对前卷全负边界问题给出加强的限制。G242 的例子说明共轭插值界可以同时取等。
- **一般必要条件。** [G247](./rulings-20261219/rectangle18.md) 到 [G256](./rulings-20261219/allroots18.md) 保留所有边界轴及原直线，比较根组、分母和首个变系数。每个高重根的指数在固定短边下只有有限个候选。这没有界定所有 $B$。
- **条件归约。** $B\le3$ 排除。$B=4$ 须 $A=12$，等价于 [G150](seven-20261215/lift10.md) 系统有解。$B=5$ 须 $A=20$，多根分拆在 [G259](./rulings-20261219/approx18.md) 和 [G260](./rulings-20261219/quadratic18.md) 的论证下都排除。单四重根对应 [G261](./rulings-20261219/square18.md) 两组未决系统。
- **计算与形式化。** [五个程序](./rulings-20261219/verify.log) 和 [46 条 Lean 声明](./rulings-20261219/lean.log) 通过所列复核。较大指数、多个根及底的一般分类仍有待研究，尚无一般解答。

## 第十七卷 · 2026-12-19

当前独立分支 research/20261219-tails 接续 ff0a0fd88819033d2f4a4e7b036f6cdc4ef83490。按[论文](tails-20261219/book.pdf)及[范围说明](tails-20261219/end17.md)，基于 G71、G81–85、G90、G117–119、G137–138、G203 等输入，给出 $m\ge6$ 时高向一般紧纤维 $G\ge7$ 的条件证明。需要继续独立审查输入，尤其是中间循环图、臂赋值、首项函数和 G227 的适用范围。未解决一般猜想。

- [G218](tails-20261219/rebuild17.md) 复得亏格六的 183 条分配。G203h 与 G220 排除 36 条。141 条 $K=0$ 在 G223–230 处理，六条 $K=1$ 单片在 G231–233 处理。
- [G234](tails-20261219/descent17.md) 以完整 Cartier 拉回比较整数消项。 [G235](tails-20261219/audit17.md) 换枚举顺序复核， [G236](tails-20261219/lower17.md) 给亏格二至五另一套推导。旧卷全部留存。
- [G221](tails-20261219/local17.md) 在 (221) 下得 $a>4,\rho=2a-2$ 及零支限制，未证明零支不可能。当前入口见[下一轮](NEXT_TASK.md)。

## 第十六卷 · 2026-12-19

[论文](pencils-20261219/book.pdf)及[结论](pencils-20261219/end16.md)以第十五卷末提交 9ec72d2 为父链起点。按 G208，复合次数比 $q/p<1$ 既约，$q>1$，中间次数 $m\ge6$。本卷的 G211、G212、G213、G214 分别处理亏格五的第 29、13、9、34 行。按这些几何前提，四条单片均有条件排除，G215 余数为零。若 G139a 同时成立，则较高方向的一般紧纤维亏格至少六。

- **条件论证。** G209 是对 G204、G206、G207 的独立抽查。G210a–c 在 G150、G183a 的临界初值下给出 $\deg b<\deg E$，允许正偶项。
- **待审。** Q210d–l 在纯奇条件下提出非零支排除和零支参数界。Q213x–y 独立核查短根对合。Q216 是新亏格六表，初筛后 151 条，未断言可实现。[Q217](pencils-20261219/tail16.md) 对其中四条双片给出待审排除，保留计数。
- **仍开放。** 旧链完整性、一般亏格、全部临界尺度、一般二维雅可比猜想。没有一般证明或真实反例。

## 第十五卷 · 2026-12-16

**未解决。** 第十五卷[论文](forks-20261215/book.pdf)与[余表](forks-20261215/end15.md)只给出限定范围的结论。

| 命题和前提 | 结果 | 证据 |
|---|---|---|
| G138 内外片，$p>q>1,\ k\ge2$ | [G203h](forks-20261215/scale15.md) 给 $2g_0+N/s\ge2k-2$ | 分组、导数阶与 Euler 数，部分算术已形式化 |
| G202 的亏格五、$m\ge6,\ q>1$ | [G208](forks-20261215/end15.md) 剩 9、13、29、34 各一条单片 | 条件手证与精确消元，非全形式化 |
| G150 及纯奇支首次变化 | [G205a–d](forks-20261215/initial15.md) 重审 G196，正支集至少七项 | 赋值论证及三十一次的补充秩核验 |
| G150 及 (183a)，允许正偶项 | [Q205j–k](forks-20261215/oddreview15.md)、[Q205l–m](forks-20261215/zero15.md) 提出临界最高项丢失 | 待复核，不用于扣除 |

[验证](VERIFICATION.md)记录了十八个常规程序、一份单独的数域复算和十一项 Lean 声明。后者没有形式化曲面、分歧图、次数归约或全部消元。无已验证的反例。

## 第十四卷 · 2026-12-15

**未解决。** 没有一般证明，也没有经验证的真实反例。第十四卷见[论文](triples-20261215/book.pdf)。

| 范围 | 结果 | 证据 |
|---|---|---|
| G138 的几何输入，$k\ge2$ | [G198](triples-20261215/polar14.md) 给 $\sum n_i\le 2K+2$，等号时[至多两个核心分叉点](triples-20261215/path14.md) | 条件手证，部分算术已形式化 |
| $K=0$、横向一次的双片 | [G199](triples-20261215/bridge14.md) 临界根同轨道，平衡阶严格小于 $p+q$ | 几何推导 |
| G193 亏格五范围 | [G202](triples-20261215/end14.md) 五条单片和三条双片，行号 1、9、13、16、29、34 | 逐条手证筛选及极阶复算 |
| 第 13、1 行双片 | [Q200](triples-20261215/four14.md)、[Q201](triples-20261215/first14.md)、[差商](triples-20261215/pairs14.md) | 待独立复核，全部保留 |
| G150 初值 | [G196a–d](triples-20261215/graded14.md) 给权消元和支集限制。[G196e–i](triples-20261215/gap14c.md) 在纯奇且总次数模八余七时给至少七个非零正下标 | 二进推导与有限矩阵分别核验，后段需继续独立审查 |

## 第十三卷 · 2026-12-15

**未解决。** 没有一般性完整证明，也没有可验证的二维多项式反例。

| 范围 | 最新可复核结果 | 状态 |
|---|---|---|
| 高方向一般紧纤维亏格五、$m\ge6$，沿用 G139b 输入 | [G193](nodes-20261215/end13.md) 保留九行、二十条，按片数为 $6,4,10$。$h\le5$ 仅余第 29、34、37 行单片 | 几何手证下的条件余表 |
| 两片 $((1),(1)),((t,tq),(tp))$ | [G182](nodes-20261215/plane13.md) 在 $p=q+1,\ q\ge2,\ (t,q)=1,\ K=0$ 等条件下得到 $1<\gcd(r,2t+1)<2t+1$ | 不预设亏格上界，仍限制分组 |
| 第 23 行单片 | [交格](nodes-20261215/lattice13.md) 缩至三次与六次、两条三次两种组合，分别由 [G187](nodes-20261215/sextic13.md)、[G188](nodes-20261215/cubic13.md) 排除 | 依赖图与首尺度论证 |
| 第 37 行单片 | [G190](nodes-20261215/rank13.md) 得四组必要数据 | 未排除 |
| G150 的 $E-\eta$ 纯奇分支 | [G183](nodes-20261215/travel13.md) 得 $n\equiv3\bmod4$，结合[有限消元](nodes-20261215/odd13.md) 得 $n\ge27$。[二十七次](nodes-20261215/weight13.md) 尚有非零项限制 | 未覆盖任意多项式解 |
| 不计入结论 | [Q191](nodes-20261215/seed13.md) 的一般权半群，[Q192](nodes-20261215/approx13.md) 的十次曲线 | 待独立复核 |

## 第十二卷 · 2026-12-15

**未解决。** 没有一般证明或实际反例。分支 research/20261215-contact，从第十一卷 922c9156c41074f01e2bbfa34fadf89d9ab1b378 继续。[论文与验证提交](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/commit/8b30cef627ae5d7bf3e0cc17078d0d132a7d1a74) 后补入各项研究入口。旧卷与基线保留。

**几何路线。** 固定 $m\ge6$、高向一般紧纤维亏格五和既约次数比 $q/p<1$。在 G139 和依赖表所列输入下，第十卷的 29 行 60 条必要记录降至 [13 行 41 条](contact-20261215/final12.md)。第六行沿用第十一卷排除，本卷再排除十八条。剩余 $K=0$，单、双、三片分别为 7、24、10 条。$2\le q\le3,\ p=q+1,\ 4\le h\le9,\ 2\le H\le3$。$6\le m\le12$。只有第 29 行有 $h=4$。第 39、53 行双片仍在余表内。

**独立路线。** G171b 给出一个可单独复核的嵌入障碍，适用于最高正极阶 $n\ge6$、另一正极阶 $n-2$、另端仅一坐标有一次极的情形。G164、G167 在 $\delta=d_2=1$ 的 G150 系统中处理不限次数的二进估值。$\eta=0$ 必有负赋值的正偶次系数。$\nu_2(\eta)\ge1$ 且 $\eta\ne0$，若正偶次系数全整，G167e 强制 $s-h>1$ 且达到 $s$ 的下标均为 $3\bmod8$。仍未排除负赋值或一般常数项。

[论文](contact-20261215/book.pdf)包括几何手证与精确代数计算。[复算日志](contact-20261215/replay.log)通过，无全篇形式化或外部同行评议。见[下一轮](NEXT_TASK.md)。

## 第十一卷 · 2026-12-15

**未解决。** 没有一般性完整证明或真实反例。本卷研究分支 research/20261215-abel，起点为第十卷 f60fae3548bb9ae6b787d83d254ec2437528e37c。[论文](abel-20261215/book.pdf)及[条件依赖](PROOF_DEPENDENCIES.md)可分别查阅。

- **复核与充分条件。** [G153](abel-20261215/audit11.md) 对 G147–150 的消元给出无除法检验。[两张图](abel-20261215/torse11.md)显示若 G150 有解，所得真轴本原，相关有限覆盖的单值群为 $S_{6n-3}$。这是对假定解的推论。排空这一族也不能覆盖所有潜在反例。
- **次数与赋值。** [G154a](abel-20261215/bridge11.md) 接通 A42，旧卷界转成 $n\ge11$。因此 G146c 单轴余项在原前提下有 $p\ge31,q\ge21,m\ge63$。$n=11$ 的模 41 约化中 $s=7,8,9$ 的矛盾可用[三份行组合](abel-20261215/power11.md)直接复算。只余 $s=10$，原 $e_{10}$ 必非零。G155、156、158、160 的限制仍允许坏约化。
- **几何筛选。** 在 G139b 的 $m\ge6,\ 1<q<p$、高方向一般紧纤维亏格五的设定下，G157 条件排除第六行。旧 29 行 60 条记录相应减一，$K=1$ 余第二行两项和第三十一行一项。[G159](abel-20261215/scale11.md) 的七个平面首层经 [G159h](abel-20261215/polar11.md) 再去两项。双支非平面局部环尚无排除。第三十一行仍需检验 [G159j–k](abel-20261215/contact11.md)。
- **多分量。** B6-34–40 数出指定首式的全部中心，给出不同种子和不同层次的共同截断链。在完整非固有值集、原源边界与比较路径的条件下，可排除固定组并上所构造任意非空子集。没有单独排除任意固定组。
- **核验程度。** 本卷六个常规程序、另列的秩计算、十项 Lean 声明通过。几何输入和无限族论证主要为手证，尚待独立审稿。

## 第十卷 · 2026-12-15

**目标未达成。** 未获得一般证明，也没有实际的常雅可比非自同构多项式对。第十卷分支为 research/20261215-seven，起点为第九卷 5b34159dffb01eff98ed1378b57b4d81dedda39f。

- **条件排除。** [G139a](seven-20261215/fifth10.md) 的六个余项均有针对性的矛盾。若 G116b、G132 及逐项前提成立，则任一中间域（可含整个原源函数域）在 $m\ge6$、$\deg(Y\circ F)/\deg(X\circ F)=q/p<1$ 既约时，$X$ 的一般紧纤维亏格 $G\ge5$。第二个方向的亏格没有同样的结论。$G=5$ 暂余二十九行、六十条记录，不代表可实现。
- **一般推导。** G137–138 在 G73 等几何输入下证明加权正规化的真正分歧轴同点接入，允许主分量重数大于一。给出分数幂前缀的接触界与圆周数公式。G140–144 另要求单条二重真轴及有限段本原，给出直线纤维化、竖直分量的限制、顶权微分方程和条件构造。这些手证需要复审。
- **单轴分支。** 仅对 G140 中的单条二重真轴且满足 (140) 者，G145–147 排除 $j\le3$，$j=4$ 余 $p=3b+1,q=2b+1,m=3q$，两组极阶为 $(q,q,q),(p,p,1)$。代入下一条的有限排除后，$b\ge7$，故这一分支要求 $m\ge45$。不包括更晚才达到本原的情形。
- **独立构造准则。** [G149](seven-20261215/completed10.md) 的恒等式与 Valqui 等的 Abel 方程一致。G150 和 G148 从带指定初值的解反向构造 Jacobian 为 $-1$ 的非固有多项式对，不依赖 G139 或单轴紧化。G152 核得次数最大公因数十六。没有找到实际解。G151a–b 排除 $n=\deg E\le7$，更高次待查。G149c 的二进同余另需单位假设。
- **分量族。** B6-29–33 在指定固定内组、补空间覆盖与共同生成的前提下处理任意有限整除链。核验 $m=9,13$ 两类种子，此处 $m$ 表示曲线横次数的六分之一，与中间域次数不同。
- **已核验的范围。** 复算了第九卷二十个常规程序、最大行组合和六个 Lean 声明。第十卷十六个程序及十一个 Lean 声明通过。没有将分歧覆盖几何或一般定理全部形式化。

## 2026-12-15 · 第九卷

**未解决。** [中文论文](fibers-20261215/book.pdf) 给出指定范围内的条件性缩减。一般 Keller 映射的可逆性没有从这些数据推出。证明稿及有限证书的范围见[逐项依赖](PROOF_DEPENDENCIES.md)。

| 范围 | 当前结果 | 核查状态 |
|---|---|---|
| 任一中间域，含原源，较高次数坐标 | [G117–118](fibers-20261215/genus9.md) 得 $\sum_S\lfloor\alpha_S(p-q)/q\rfloor\le\min(2(G-H),2G-3)$。[G122–123](fibers-20261215/adjoint9.md) 在 $m\ge6$ 时限制一般高向直线超椭圆的情形 | 几何手证，$G,H$ 对应不同一般纤维 |
| $m\ge6,\ q<p,\ G=4$ | [G132](fibers-20261215/remaining9.md) 所列前提下只余相对次数七、$q/p=2/3,H=2$，一条横向二重真分歧轴，像本原次数 $(18,12)$，三种双片共六组 | 条件手证与计算。特别待复核 G120n–p、G121h–p、G129、G130a–b。若成立，结合 G116b 则 $m\ne7$ 时 $G\ge5$ |
| 参数九 | [A71](fibers-20261215/trace9.md) 的 $737079$ 个系数独立求和通过，余 $b_9^{75}$ | 仅模三十七的恒等式。未独立证明秩，未藉此推进至下个参数 |
| 固定六次曲线的伴随 | [B6-26](fibers-20261215/tube9.md) 和 [B6-28](fibers-20261215/even9.md) 给横次数 $12u,18u,30u,42u$ 的指定分支，$u\ge1$ | 有限种子已复算。一般截断和覆盖排除仍依赖各章的几何条件 |

[第十轮起点](NEXT_TASK.md) 优先挑战结论最强的步骤，同时保留适用于任意亏格的路线。

## 2026-12-15 · 第八卷

**未解决。** 未获得覆盖全部情形的证明或真实反例。[中文论文](boundary-20261215/book.pdf)是待审手证稿，[依赖表](PROOF_DEPENDENCIES.md)区分几何输入及可执行部分。

| 范围 | 本轮结论与状态 |
|---|---|
| 任意非平凡中间域，包括原源 | 固定 $x$，配套坐标消项至非整数比 $q/p$。一般紧纤维亏格 $g_x$ 在 G71d、G82 的两条推导中均为正，且 $p\le4g_x+2$。两条证明共用 G71a 和参数次数定理。 |
| 较高次数方向 $q<p$ | G84 排除亏格一。若相对目标次数 $m\ge6$，G89、G98–102 和 G103–116 在所列几何输入下进一步得到 $g_x\ge4$。只限制这个投影，不给出任意高亏格矛盾。 |
| 审查和多分量 | G69–71 重建五片整数格，G72–80a 研究端部与填充，G92a 研究商点。A37 的十个端部轨道通过两项填充检验，未由此得到代数实现。 |
| 指定六次表 | B6-16–19 在先前几何条件下覆盖固定 $B$ 和恰五条表内伴随的全部 $402073902$ 种组合，未覆盖任意曲线。 |
| 约化总次数公因数十六 | A65–68 计算排除 $j=9$，合并前卷后候选需 $j\ge10$，有序总次数至少 $336,496$。依赖 A35、A42 及第七卷约化，最大消元待第二种独立验算。 |

最新优先事项是独立挑战 G84a、G98–100、G105、G110a 与 G113，建立更高亏格的统一约束，并为 A68 产生直接行组合。详见[接续入口](NEXT_TASK.md)。

## 2026-12-14 第七轮 · 五片覆盖与一元递推

**尚无一般证明或真实二维反例。** [论文](recurrence-20261214/book.pdf) · [复算记录](VERIFICATION.md) · [下一轮](NEXT_TASK.md)

| 范围 | 本轮结果 | 核查状态 |
|---|---|---|
| G57–61 | 复核 G43、G53–56。五次中间域分一条或两条真分歧像，给出两条的排除稿。 | 条件手证，依赖末端、局部模型、整枝和前卷曲面推导。 |
| G62–68 | 单真像的整数表共 18 行，3 行次序不符，10 行不满足传递性，剩下 5 行共 17 个同时共轭轨道（含不同奇支余量的重复）。两种填充的边界同调与交型矛盾。 | 两向程序一致。若归约成立，排除相对目标次数五的中间域。G68 给出多条仿射直线时的必要条件。整条几何论证待独立复核。 |
| A45–50 | 从 A42 重新推导，模 311 的子式排至 $j=8$。已约化公因数十六候选在第六卷归约下须有 $j\ge9$。 | 有限精确证书。双程序全部比对余式系数，整矩阵双算至参数五。 |
| A51–64 | 得 $c_1=0,c_2\ne0$。当 $p=4j+1$ 为素数、$l=j+1\ge3$ 时，在指定嵌入约化后 $5\deg b\ge3l$。$j=9$ 时剩 $7,8,9$ 三个可能次数。 | 手证和部分符号复算。A63–64 是不依赖公因数的留数必要条件。未排除参数九。 |
| B6-13 至 B6-15 | 固定七阶表的四伴随累计 $\binom{139}4=14891626$ 组，另处理五个不同七次根的 672 组。 | 指定分类、一般平移和拼合假设下的手证与圆盘算术，未覆盖全部五伴随或任意次数。 |

## 2026-12-14 第六轮 · 中间覆盖与等号参数

**未得到一般证明或真实反例。** [第六卷论文](levels-20261214/book.pdf) · [复算](levels-20261214/verify.log) · [待办](NEXT_TASK.md)

| 范围 | 本轮所得 | 复核边界 |
|---|---|---|
| G44–52 | 目标分量完整闭包的逆像连通，局部余项下降，单支分量需有另一分量至少两个参数接入。排除平面上的有理直线族选择。 | 手证。G47 另要求正规超曲面表示，G49 不要求。 |
| G53–56 | 四次中间域的反证稿，从六次辅助商上三个反射除子导出铅笔，再推回普通尖点与单支矛盾。 | 待重点复审。原次数可被四整除而无四次中间域。 |
| G40–43 | 对第五卷整枝及商中心复核后，提出排除完整两条非平行浸入分量的手证。 | 不能用于部分分量或存在奇异分析支的情形。最需重建同色两标记和中间商。 |
| A28–34 | 推导几何次数求和、正号轨道递减和已知公因数界。等号时重方向只有一个终端轨道，另一方向给出全部非固有值。 | 手证。已约化后两个次数均不整除对方。 |
| A35–42 | 对已约化且公因数 16 的候选建立特殊纤维、两组典范除子与显式一元方程。 | 两图的变换、有限性、反向构造分别证明，仍需独立重算。 |
| A43–44 | 精确排除方程组的参数 $1\le j\le5$。由前述归约，剩余等号候选总次数为 $(16(2j+1),16(3j+1))$，$j\ge6$。 | 这是条件次数限制。没有证明所有公因数或所有 $j$ 的结论。 |
| B6-9 至 B6-12 | 指定表的四伴随尚余四个不同七次根各取一个符号的 560 组。 | 精确计算加条件拓扑手证，未排除最后一族。 |

## 2026-12-14 第五轮 · 一般分量、两分量界与局部等价

**一般问题未解决。** [第五卷](bounds-20261214/book.pdf) · [计算日志](bounds-20261214/verify.log) · [Lean 输出](bounds-20261214/lean.log)。表中手证均属研究稿，未由形式系统整体检查。

| 范围 | 手证进展 | 边界 |
|---|---|---|
| 不固定曲线 | [G25–26](bounds-20261214/finite5.md)、[G36–37](bounds-20261214/singular5.md) 从任意两条非平行非固有值分量构造有限映射。若交数二，则每条分量至多有一个非浸入参数，该处只能有二重单支。 | 不保证一般反例有两条非平行分量或小交数。辅助对合能否提升到原覆盖未知。 |
| 一般 Keller 对 | [A26–27](bounds-20261214/gap5.md) 从一条切片上有限 Laurent 系数给可逆充分判据，未通过时约束首面为单个非零根轨道及可能的零根。 | 待审。已知可逆对也能出现未通过判据的负指数，低阶项未控制。 |
| 完整两非平行浸入分量 | [G27–29](bounds-20261214/end5.md) 独立复核 G24 并用源边界树判不交。[G30–32](bounds-20261214/earlier5.md)、[G39](bounds-20261214/uniform5.md) 推得 $N\le\max(\delta_1,\delta_2)$。 | G30–32 和 G39 的条件推导已交叉手审，整枝判据待进一步复查。[G33–35c](bounds-20261214/self5.md)、[G38](bounds-20261214/center5.md) 的商点推广单列待审。 |
| 局部代数与解析 | [A20–22](bounds-20261214/audit5.md) 复核第四卷 A14–17，修正 A16 算例。[A24–25](bounds-20261214/normal5.md) 用有限阶消去及解析流将给定芽规范化，固定参数时右等价类有限。[A23](bounds-20261214/top5.md)、[A23b](bounds-20261214/leading5.md) 比较多项式切片两端。 | A24–25 已作第二次条件手审。A23b 的反向树与最高系数零点处理优先再审。解析等价不保证多项式等价。 |
| 固定曲线 | [B6-6](bounds-20261214/triple5.md)、[B6-7、8](bounds-20261214/seven5.md) 在指定六次七阶表内覆盖所有三伴随选择。 | 程序认证射线避让与计数。域论、共同经线和旧卷拼合仍是输入。 |

**勘误。** 第四卷 A16 重复的末段中，前两份把簇外和写成 $8+28/153$，正确是 $8+24/153$。末阶 $184/459$ 及两个局部次数 $17920,18144$ 不变。旧稿和原证据保留。

## 2026-12-14 第四轮 · 漏片权、消失环与根簇分裂

**一般二维雅可比猜想未解决。** [第四卷论文](seven-20261214/book.pdf) · [分章推导](seven-20261214/) · [依赖](PROOF_DEPENDENCIES.md) · [核验](VERIFICATION.md) · [后续](NEXT_TASK.md)

| 路线 | 本轮进展 | 证据边界 |
|---|---|---|
| 一般映射 | 对有限处正规化浸入的单个非固有值分量，[G21](seven-20261214/g16check4.md) 给出 $2w_i<N$，含横向指数一的漏片，其他分量可有奇异支。 | G15 近似根、有限正规化、Stein 核传递与引入标签均为手证。Lean 只验证二分的移动数步骤。 |
| 完整两浸入分量 | [G22](seven-20261214/g22check4.md) 推出次数奇、两权均为 $(N-1)/2$、单值群含 $A_N$。[G19–G20](seven-20261214/twists4.md) 以几何交图排除平行纤维。[G23](seven-20261214/g22bound4.md) 在非平行情形得 $N\le 1+2\max_i\delta_i$，其中 $\delta_i$ 是有限自交数。[G24](seven-20261214/g24check4.md) 排除等号的步骤待审。 | [独立手审](seven-20261214/odd_review4.md) 核对有限端和无穷端的单值方向、粘合核及交图。仍须外部复审。两分量假设未从一般反例推出。 |
| 局部存在 | [A6](seven-20261214/tree_audit4.md) 复核 C11。沿路径分裂 $d\ge2$ 次迫使 $e\ge3\cdot 2^{d-1}$。[A14](seven-20261214/arbitrary4.md) 以积分和隐函数构造任意满足面条件的树。[A15–A17](seven-20261214/passport4.md) 提出整数判据，含指定循环作用。 | 一般构造为新手证，优先复核。[A18–A19](seven-20261214/eight4.md) 将闭式分类推进至 $e=8$。有限测试只检查一致性。 |
| 固定曲线 | [B6-4](seven-20261214/pair4.md)、[B6-5](seven-20261214/pair31.md) 处理六次七阶表全部 $\binom{139}{2}=9591$ 个双伴随选择。 | 有限代数和严格区间证书已复算。依赖前卷分类、共同经线及拼合。多出不匹配分量时另需位移输入。没有覆盖任意三条及高次数伴随。 |

以下保留前轮原判定及历史优先级。

## 2026-12-14 第三轮 · 分歧支的局部实现与根分裂

**一般猜想未解决。** [37 页中文第三卷](slices-20261214/book.pdf) · [待证问题](OPEN_PROBLEMS.md) · [证明依赖](PROOF_DEPENDENCIES.md) · [复算](VERIFICATION.md) · [下一轮](NEXT_TASK.md)

| 路线 | 本轮得到的结论 | 证据与限制 |
|---|---|---|
| C 局部存在 | [C8](slices-20261214/criterion.md) 给出横向 Taylor 系数的充要条件。[C9、C14](slices-20261214/rank.md) 实现两类秩一的任意许可本原目标支，给出 $(6;10,13)$ 多项式局部例，并分类 $2\le e\le4$。[C15](slices-20261214/face.md)、[C16](slices-20261214/tree.md) 进一步分类至 $e=6$，不预设循环作用。 | 局部手证。SymPy 复核模型，十个 Gröbner 基算例。模型的雅可比在边界消失。 |
| C 一般结构 | [C10](slices-20261214/face.md)、[C11](slices-20261214/tree.md)、[C12](slices-20261214/bounds.md)、[C13](slices-20261214/finite.md) 以目标特征指数标记根簇。给定 $r,e$，有 $m\le e(re)^{\lfloor\log_2r\rfloor-1}$，结合 C8 得到有限判定。 | 手写证明，未在 Lean 内验证重排及归纳。仅在固定局部输入下成立。没有覆盖全部 $r,e$ 的统一上界。 |
| C 全局 | [G1–G3](slices-20261214/global.md)、[G4–G5](slices-20261214/global_extra.md)、[G6](slices-20261214/bounds.md)、[G7–G8](slices-20261214/finite.md)。同一非固有值分量上若有 $h\ge1$ 个不同正规化参数均为 $(r,b)=(4,10)$，则几何次数 $N\ge9+17h$。 | 必须使用边界统一化及欧拉求和。双参数早期估计 30、41 已递进至 43。一般反例未必有这类参数。 |
| A 十二次独立审查 | [B12-R](slices-20261214/review12.md) 重算 88 个中心，统一条件扩大至 $\lvert\delta\rvert\le4\cdot10^{-18}$，另证有限自交总量 62、63 及逃逸结点。 | 704 个规范单解按参数去重。至少 352 条十三阶曲线，非零参数时至少 704 条十一阶曲线。$B\cup D$ 的条件排除另用前卷两项覆盖输入，充分小的拓扑阈值未量化。 |
| B 多分量 | [B6-3](slices-20261214/adjacent.md) 覆盖同一 $U_7$、同一 $U_{31}$ 的任意子集及可选 $D_*$。二至七条的条件计数依次为 2067、5525、6665、4371、1519、217。 | 新增 124 个相邻双伴随，尚余 7524 对。同轨道旋转、分组位移和逆送为手证。允许不匹配分量的推论有额外输入。 |

本轮从 [PR #1](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/1) 的头提交 aa25217 继续，研究分支为 research/20261214-slices。以下各轮内容保留其撰写时的范围及用词。

## 2026-12-14 第二轮 · 接近方程与局部切片

**目标仍未完成。** 一般复二维雅可比猜想没有在本项目中得到证明或否定。没有证明任一反例必含固定曲线 B。[24 页中文论文](contact-20261214/book.pdf) 与 [程序和证明](contact-20261214/) 在同一版本目录。

| 路线 | 本轮结论 | 证据与范围 |
|---|---|---|
| A | 比较引理在原量词下通过本轮手审。完整截断按前缀成链，每个严格延长至少使公分母翻倍。固定完整截断与横次数，首一中心化本原解有限。 | [A1–A4](01-scale-audit.md)。不排除非浸入孤立点。Lean 只验证部分算术。 |
| B，十二次 | 固定 B 的接近方程有至少 352 条十三阶曲线。对每个模不超过 10⁻⁶⁰ 的非零第十一阶系数，以及除有限例外外的一般非零系数，至少有 704 条十一阶曲线。 | [定理 2.1、推论 2.2](contact-20261214/degree12.tex)。88 个实中心通过整数区间检验。数的是目标曲线，尚无 Keller 实现。 |
| B，多条六次 | 以全体其余分量恰为列出的组合为前提，提出 1,943 个双伴随、2,673 个三伴随、868 个四伴随构型的条件排除。 | [主文](contact-20261214/companions.md)与[补记](contact-20261214/companions_extra.md)。按归一化参数计。系数和符号已复算，依赖前卷的局部分块、位移及共同基点论证，拓扑部分仍需审阅。 |
| C | 不指定 B。给出统一化上 Milnor 数恒等式、结点例外、秩一 Hessian 下任意阶的必要条件及第四层限制。在第二种秩一情形证明本原性并构造局部例。 | [C1–C5](contact-20261214/general.md)、[C6](contact-20261214/corank.md)、[C7](contact-20261214/realization.md)。局部手证，应用到全局须满足循环商图输入。 |

先读 [NEXT_TASK](NEXT_TASK.md)。完整依赖、验证、失败、进展和未决问题分别在 [依赖表](PROOF_DEPENDENCIES.md)、[复算](VERIFICATION.md)、[失败记录](FAILED_APPROACHES.md)、[进展](PROGRESS.md)、[问题表](OPEN_PROBLEMS.md)。

## 原卷起点（保留历史）

2026-12-14。二维雅可比猜想尚无本项目认可的完整证明。此前的主线假设非固有值集含参数曲线 B(s)=(s⁶+s², s⁹+3s⁵/5)。先核查证明，再引用其结论。

- 第一、二章提出共用的无穷远展开、r/m>5 和 r≠6m。唯一六次伴随分量的排除还依赖前卷。
- 第三、四章给出四阶候选计数 392+332=724。计数针对符合限定条件的归一化参数，几何实现性另需论证。
- 第五、六章给出条件次数限制。M≥14 使用 Guccione 等人的外部分类，表格没有在本项目独立重算。
- 附录 B、C 的正权推广和几何输送论证仍需独立审查。当前包不含整个猜想的 Lean 形式化证明。

## 第一项任务

审查 baseline/JC-plane-scale.md。逐项核对是否可以同时选取一般源直线和所有逆像片，检查微分方程中根重与零标号例外。将审阅结论写入 research/01-scale-audit.md。

## 待解问题

多条六次七阶分量能否同时出现？更高次数分量如何排除？怎样摆脱必须含 B 的假设？目前没有把一般反例归约到固定 B 的证明。

## 每轮记录格式

日期与目标、输入文件、运行命令及结果、已证或否定的陈述、仍依赖的假设、失败方法、下一步具体命题与文件。
