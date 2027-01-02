# 下一轮起点

## 接续第一百一十四卷 · 从 G7808 开始

在本项目 G 盘 `work/checkout` 核实分支 `research/20261229-contracted-lines` 与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。[论文](./resonance-20270102/book.pdf)和[默认重放](./resonance-20270102/replay.log)位于 `2c27da70`，随后更新九份记录。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不操作旧盘或其他项目。

1. 优先复核 [G7734](./resonance-20270102/eulertrace114.md) 的次数界、[G7799](./resonance-20270102/comparisonq114.md) 的临界同构与 [G7803](./resonance-20270102/originissues114.md) 的零次行。由 [G7807](./resonance-20270102/continued114.md) 取 $X'=Xh(s)$、$s'=S_0(s)$，求解 $h^2S_0'=1$ 与 $h^3 S_0^m=s^m(1-s)$。检查能否构造最高列符合几何要求、其余列仍不终止的显式形式解。
2. 以 $Y=F^{1/(3u)}$ 在 $X$ 无穷远展开 $G$，由固定 $Y$ 求导找出常数段。核对是否恰好对应 [G7805](./resonance-20270102/futuremethodopen114.md) 的 $S-1$ 个标量。需证明换序及三次根对称性，再检验下一个系数对其他列的限制。
3. 独立复核 [G7758](./resonance-20270102/directorder114.md)、[G7779](./resonance-20270102/locallift114.md) 的越界与提升。沿 [G7784](./resonance-20270102/conditionk3114.md)、[G7785](./resonance-20270102/sampleaudit114.md) 推进 $(27,17)$，优先检查归一和所有首式的覆盖。任何少数点试算只作探索。
4. 保留 [G7444](./mixed-primitives-20270102/refinelow110.md) 的其他混合根、多个匹配分量、非取等情形及无固定图的一般路线。一般猜想未解决。

## 接续第一百一十三卷 · 从 G7728 开始

本项目 G 盘 `work/checkout` 核对 `research/20261229-contracted-lines` 与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。[论文](./six-layers-20270102/book.pdf)和[默认重放](./six-layers-20270102/replay.log)在 `fb46d139`，随后更新九份记录。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不操作旧盘或其他项目。

1. 审查 [G7697](./six-layers-20270102/impossible113.md) 从 [G7667](./six-layers-20270102/nextlow113.md) 出发的几何输入、旧列和矩阵提升。用 [G7709](./six-layers-20270102/exactcorrection113.md) 检查第五行修正，核对 [G7719](./six-layers-20270102/kernelbasis113.md)、[G7722](./six-layers-20270102/omitfirst113.md) 的次数、原点阶及特征界。
2. 证明或反驳 [G7722](./six-layers-20270102/omitfirst113.md) 的非齐次条件对每层旧项是否自动成立。取 $L=u+v-i$，在无穷远对 $F^{-L/u}dF\wedge dG$ 取 $w^{-1}p^{-1}$ 系数。留意 $i=v$、正特征和第一图原点的例外。由 [G7714](./six-layers-20270102/recovered113.md) 的含 $J$ 公式逐项反解，避免依赖逐首式换主元。
3. 按 [G7726](./six-layers-20270102/futurelayers113.md) 推进 $(k,a_0,u,v,n)=(3,2,19,12,7)$。素数 31 初算可用，两组权相同。先复核子集和、一次归一与全覆盖。预计有 3 条一次、6 条二次和 21 条四次轨道。再生成两目标的越界条件，逐权消去，检查每一处分母。
4. [G7444](./mixed-primitives-20270102/refinelow110.md) 等其他分支、非取等、多分量和不借助固定三图的一般路线保持开放。结论仍须区分形式引理、有限计算、条件排除和一般定理。

## 接续第一百一十二卷 · 从 G7648 开始

在本项目 G 盘 `work/checkout` 核对 `research/20261229-contracted-lines` 与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。第 112 卷[论文](./edge-reduction-20270102/book.pdf)和[默认重放](./edge-reduction-20270102/replay.log)在 `d2d26d2e`，随后为九份记录。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不访问其他项目和旧盘。

1. 审查 [G7587](./edge-reduction-20270102/algebraicexit112.md) 的归一差整性与原点条件，核乘 [G7593](./edge-reduction-20270102/identitytable112.md) 的表，检查 [G7606](./edge-reduction-20270102/conditionalfour112.md) 的几何适用范围。另从 [G7632](./edge-reduction-20270102/tangentmatrix112.md) 至 [G7638](./edge-reduction-20270102/injectionlift112.md) 复核计数与单射，再审 [G7644](./edge-reduction-20270102/weightend112.md) 的维数上下界。
2. 取 [G7647](./edge-reduction-20270102/nextscope112.md) 的 $(11,7)$，从 [G7641](./edge-reduction-20270102/halfpower112.md) 的四个间隙开始。试算提示模 29 下 $g_1$ 全部非零。先令 $g_1=0$ 对其余四元权二至五作消元证明，再归一为 $g_1=1$。重建 99 维商环。试算中第二个系数可区分所有点，特征多项式的无重因子次数为 1、5、8、33、52，须给出可核验的恢复式和源码。
3. 用 $X=w^{11}p,s=w^{-4}$ 的分次法，把 $w$ 次低一至六层分别代入行列式和第三张图的最高系数。先判定线性方程的自由度，核对每个分母的非零，再研究余下的齐次条件。未知参数的约化必须有证明。
4. 保留 [G7627](./edge-reduction-20270102/conditionals112.md)、[G7636](./edge-reduction-20270102/zerolevel112.md) 的一般零参数、[G7444](./mixed-primitives-20270102/refinelow110.md) 的混合根集、多分量、未取等与一般证明路线。按原分支与原 PR 保存中文论文、推导、脚本、重放和九份记录。

## 接续第一百一十一卷 · 从 G7568 开始

在本项目 G 盘 `work/checkout` 核对 `research/20261229-contracted-lines` 和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。[论文](./quadratic-edge-20270102/book.pdf)、[默认重放](./quadratic-edge-20270102/replay.log)及[第 104 至 111 卷分段记录](./quadratic-edge-20270102/bridge111.log)在 `d59ce4ce`，随后为九份记录。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，勿访问旧盘或其他项目。

1. 独立检查 [G7525](./quadratic-edge-20270102/firstblock111.md) 的两环消元与 [G7526](./quadratic-edge-20270102/specialexclude111.md) 的几何应用。特别核乘 [G7497](./quadratic-edge-20270102/certificate111.md) 的四个恒等式，分开审查 [G7517](./quadratic-edge-20270102/consistency111.md)、[G7538](./quadratic-edge-20270102/minors111.md) 的两项证据。复查 [G7566](./quadratic-edge-20270102/conditionalgeneral111.md) 的 $p=0$ 条件和 [G7559](./quadratic-edge-20270102/capsecond111.md) 的展开顺序。
2. 从 [G7567](./quadratic-edge-20270102/valuationnext111.md) 接续。在 $k=4,a_0=0$ 时，研究首一化 $A,D$ 经赋值伸缩后的良约化。若 $C$ 在剩余域为零，先看 $D^4/A^3$，再看首次非零差与有理微分的极阶总和。保留所有 $g_1$。
3. 将 $g^{4/3}$ 的第十二至十八项和 [G7563](./quadratic-edge-20270102/translatecurve111.md) 的权二十四行列式联立。模 37 取 $g_8=1$ 的初探给出了潜在常数关系，需构造独立核验的乘子证书，并在证明约化合法后才可作特征零排除。
4. 检查正参数 $(11,7)$ 的权及平移，保留 [G7444](./mixed-primitives-20270102/refinelow110.md) 的一般低重根、非取等、多分量及一般证明路线。按原分支、原 PR 保存中文论文、源码、日志和九份记录。

## 接续第一百一十卷 · 从 G7488 开始

在本项目 G 盘 `work/checkout` 核对 `research/20261229-contracted-lines` 与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。第 110 卷 [论文](./mixed-primitives-20270102/book.pdf) 和 [默认重放](./mixed-primitives-20270102/replay.log) 已在 `40f8f0a9`，随后为九份记录。保留 `research/contracted-lines-20261229/PAUSE.md` 的未跟踪状态，勿访问旧盘及其他项目。

1. 按 [G7486](./mixed-primitives-20270102/thirdaudit110.md) 独立复查 [G7453](./mixed-primitives-20270102/reversecenter110.md) 的反演自由项、[G7469](./mixed-primitives-20270102/cubicpoly110.md) 的两阶消极、[G7473](./mixed-primitives-20270102/thirdjac110.md) 的行列式、[G7482](./mixed-primitives-20270102/smallweight110.md) 的反向构造。只有全部坐标环和原行列式通过检验的实际解才可进入反例复核。
2. 从 [G7487](./mixed-primitives-20270102/conjectureexit110.md) 开始取 $k=3,a_0=0,c=1$，保留 $d b_2\ne0$ 与 $B_*=0$ 的可能。先用 [G7475](./mixed-primitives-20270102/thirdedge110.md) 将首边反序为常数项一的八次、五次式，从 [G7465](./mixed-primitives-20270102/tilting110.md) 的微分恒等式检查八次式的 $2/3$ 次幂，或直接展开五次式的 $3/2$ 次幂。必须排除最高系数为零的退化解。
3. 以 [G7484](./mixed-primitives-20270102/singularchart110.md) 的基代入 [G7473](./mixed-primitives-20270102/thirdjac110.md)，从高次逐层解线性方程，保留所有自由参数。独立检查 [G7462](./mixed-primitives-20270102/diskcheck110.md) 的三个缺点和 [G7485](./mixed-primitives-20270102/doubleproof110.md) 的两个维数。另查 $a_0>0$ 同时首一时是否有统一矛盾。
4. 继续 [G7444](./mixed-primitives-20270102/refinelow110.md) 的低重根极点、[G7294](./local-quotients-20270102/sumdrops108.md) 的非取等、多分量及一般方法。保留全部失败记录、中文 ctexbook、可复算代码及验证日志，更新九份记录并沿用原分支和 PR。

## 接续第一百零九卷 · 从 G7408 开始

核对本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。第 109 卷 [论文](./root-jets-20270102/book.pdf)、[默认重放](./root-jets-20270102/replay.log) 已在 `de331983`，随后为九份记录。保留未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，不改其他项目、旧盘和只读归档。

1. 先按 [G7406](./root-jets-20270102/dependencies109.md) 独立审查 [G7329](./root-jets-20270102/othermean109.md)、[G7330](./root-jets-20270102/inversechange109.md)、[G7349](./root-jets-20270102/inversevalues109.md)、[G7370](./root-jets-20270102/lowexception109.md)、[G7375](./root-jets-20270102/squarepole109.md) 的共同输入。保留 [G7404](./root-jets-20270102/costbound109.md) 的限定条件。
2. 从 [G7407](./root-jets-20270102/finale109.md) 及 [G7308](./local-quotients-20270102/manycenters108.md) 的 $I,J,h$ 继续。引入 $N=\prod_{a\in J}(x-a)^{j_a}$，重算固定目标首根及其三条原函数。比较每个低重根的极阶和 [G7372](./root-jets-20270102/fixedcharacter109.md) 的无穷常数，不直接假定原像为多项式。
3. 先做 $k=3$。查 [G7305](./local-quotients-20270102/perorbit108.md) 的低重根分母，判定相邻项分母在低重根上是否必为零。若有四高一低的次数边界，取低重根为零，检验带权原函数的间隙和余式。[G7306](./local-quotients-20270102/lowthree108.md) 的一高一低需另行处理。
4. 继续 [G7294](./local-quotients-20270102/sumdrops108.md) 的局部分裂，[G7385](./root-jets-20270102/denominatorcheck109.md) 的较高首幂、短边四、多分量和一般方法。保持中文 ctexbook、脚本与原始日志，更新九份记录，沿用同一分支及 PR，不合并。

## 接续第一百零八卷 · 从 G7328 开始

核对本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。第 108 卷 [论文](./local-quotients-20270102/book.pdf) 及 [默认重放](./local-quotients-20270102/replay.log) 已在 `474a1c37`，随后为九份记录。保留原有未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 和全部历史，不改旧盘、其他项目或迁移归档。

1. 从 [G7327](./local-quotients-20270102/momentchecks108.md) 继续。将固定目标改为次数较小的一侧，重算 [G7316](./local-quotients-20270102/inversemean108.md) 至 [G7319](./local-quotients-20270102/simultaneousgaps108.md) 的原函数和原线宽度。对 [G7323](./local-quotients-20270102/quarticdet108.md) 的余下偶四次式，先证明截断幂和能否恢复目标，再检查仿射作用的固定点。尝试推广至任意阶旋转。
2. 不依赖原线幂和插值，直接比较目标多项式之差首个非零剩余项在两个中心的重数。检查最后一次等号时是否仍多一个次数单位。
3. 若 $R=k=3$，由 [G7319](./local-quotients-20270102/simultaneousgaps108.md) 规格化 $h$，在三次商环中分开检查每个反演像的维数、导数和多个中心的相容性。更多根与混合类型另行处理。
4. 复核 [G7294](./local-quotients-20270102/sumdrops108.md)、[G7297](./local-quotients-20270102/descendingpath108.md) 的下降，继续 [G7306](./local-quotients-20270102/lowthree108.md) 的一高一低、[G257](./rulings-20261219/four18.md) 的短边四、[G7246](./balanced-disks-20270101/gluingclass107.md) 的粘合问题与一般路线。保存论证、源码、原始日志、中文 ctexbook 和九份记录，不合并。

## 接续第一百零七卷 · 从 G7248 开始

核对本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。第 107 卷 [论文](./balanced-disks-20270101/book.pdf) 及 [复算](./balanced-disks-20270101/replay.log) 提交 `dddd2937`，随后为九份索引。保留原有未跟踪 `research/contracted-lines-20261229/PAUSE.md` 和全部历史，不改旧盘、其他项目或归档。

1. 独立核对 [G7194](./balanced-disks-20270101/formalpower107.md) 至 [G7197](./balanced-disks-20270101/nopure107.md) 的逐次余式和 [G7238](./balanced-disks-20270101/localcanonical107.md) 至 [G7240](./balanced-disks-20270101/regional107.md) 的逐底值交数。可尝试直接用末组平衡式重证单个 $L_c$ 的下界，并检查同一首幂不同系数是否混计。
2. 以 [G7228](./balanced-disks-20270101/firstcluster107.md)、[G7229](./balanced-disks-20270101/heavier107.md)、[G7241](./balanced-disks-20270101/threequotient107.md) 为起点。固定高重根，取 $g'=g_0b_c$，暂令 $B/g'=4$。严格质量限制迫使原线一单位，含正组的首项同类有二或三单位。逐一分析剩余中心、共轭长度、末端尺度、$L_c/b_c$ 和 [G7042](./paired-branches-20270101/positiveperiod105.md) 的分母。将可证下界代回 [G7240](./balanced-disks-20270101/regional107.md)。保留更高质量与分歧差为正的分支。
3. [G7246](./balanced-disks-20270101/gluingclass107.md) 的粘合类可能给全局存在性障碍。对 $\delta=1$ 的 $N<s$ 短轨道和 $Z>1$ 数值先检验哪些低项能够移动这条类。继续单值群、多条匹配与高次伴随，不得把局部算术、有限树或小纵次排除当成一般解答。

## 接续第一百零六卷 · 从 G7168 开始

在本项目 G 盘 `work/checkout` 核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 和 `research/20261229-contracted-lines` 的提交头。第 106 卷论文与复算提交 `69bc9fe7`，随后为索引提交。保留原有未跟踪 `research/contracted-lines-20261229/PAUSE.md`，不触碰旧盘和其他项目。

1. 按 [G7167](./graded-sections-20270101/nextdivisor106.md) 设 $N=m_O/g_0,\ Z=z_O/g_0$，将所有质量和纵首系数的根重数同时除以 $g_0$。暂不假设 $\Delta=0$。在每条正轨道上把尺度改成 [G7150](./graded-sections-20270101/shrunken106.md) 的 $\rho'=\rho-Z/(rsN)$，逐一核对其他中心、分母和零高度。用 [G7039](./paired-branches-20270101/globalconditions105.md) 至 [G7043](./paired-branches-20270101/globallattice105.md) 的行列式复算，检验指标是否为 $k(1-\Delta/g_0)$，先分清严格纵次与加宽的一维。
2. 独立检查 [G7149](./graded-sections-20270101/straightlift106.md) 的消去许可、[G7159](./graded-sections-20270101/thirdpath106.md) 的中位点、[G7164](./graded-sections-20270101/everyroot106.md) 的原线限制。比较 [G7160](./graded-sections-20270101/medianweight106.md) 的根重数与相邻极分量，寻找两个不同根及单根位置的进一步限制。
3. 对 $\Delta>0$ 保留局部余核和未实现首项，继续多条补轴、同一目标像及高次数伴随的复核。四份脚本和 Lean 局部定理的结果不能替代曲面几何或一般证明。

## 接续第一百零五卷 · 从 G7088 开始

先核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、本地 `research/20261229-contracted-lines` 与原有未跟踪 `research/contracted-lines-20261229/PAUSE.md`。本卷论文及日志提交 `f1e124a5`，随后为索引提交。只用当前 G 盘项目的 `work/checkout`，保留原有文件。

1. 从 [G7087](./paired-branches-20270101/nextgeometry105.md) 取 $\Delta=0$ 且全部正轨道 $z=g_0$。固定代表中心后，证明零首根的局部次数除以 $r$ 至多为 $N\bmod s$，检查短轨道上的整数极阶。结合 [G7086](./paired-branches-20270101/rationalpencil105.md) 的维数和 [G7076](./paired-branches-20270101/minimalfull105.md) 的几何整性，判定一般辅助纤维上的完整线性系。
2. 若 $D=\sum\lfloor N/s\rfloor>0$，从两点分离证明二维映射的函数域次数，并核对像的次数与可能删去的边界。若 $D=0$，另计更高权的首项，不能套用正次数结论。
3. 回到 [G7061](./paired-branches-20270101/indexdefects105.md) 及 [G7041](./paired-branches-20270101/zeroorbit105.md)，检查不取等和多条补轴情形。独立复核 [G7053](./paired-branches-20270101/extension105.md) 及 [G7078](./paired-branches-20270101/genusidentity105.md)，保存失败条件和可复算样本。仍无完整证明或真实反例。

## 第一百零四卷后的第一步

仅在 G 盘本项目 `work/checkout` 的 `research/20261229-contracted-lines` 分支沿 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 继续。核对最新提交、工作树、未跟踪 `PAUSE.md` 与[验证记录](VERIFICATION.md)。第 10 至 98 卷有整链记录，第 99 至 103 卷已按段重放，第 104 卷本身已通过，未将两次中断登记为通过。

1. **独立复核**　由 [G7006](./conjugate-differences-20270101/largefour104.md) 的三次换底求 $C_1$ 的余类，确认 $e(1-\lambda)$ 整数并列时的全部可能。检查 $e=145$。参照 [G6889](./simple-directions-20270101/tiedremainder103.md) 重做余式，保留所有并列权。
2. **多分量路线**　从 [G7007](./conjugate-differences-20270101/splitfour104.md) 的 $w^{-e}$ 距离与 $w^{-e-2}$ 半径出发，先求各组均值，按误差二次消去恢复辅助乘积，再对重复方向作插值。另列 $e=3$ 所有中心值。
3. **一般路线**　复核 [G6979](./conjugate-differences-20270101/triplerange104.md) 的根对及分歧项，从 [G6982](./conjugate-differences-20270101/beyondtriple104.md) 识别仅能在实际末组成立的附加约束。检查 [G6943](./conjugate-differences-20270101/finitecriterion104.md) 的首次留数能否通过伴随微分给出新的必要条件。保留多条匹配分量与高次数伴随分量，不预设旋转。

## 第一百零三卷后的第一步

沿 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 的现有分支在 G 盘本项目 `work/checkout` 继续，核对远端头、工作树和保留的 `PAUSE.md`。第十至一百零二卷递归已于 00 时 51 分 UTC 启动，先查实际退出、输出及[验证记录](VERIFICATION.md)，不重复运行。

1. **独立审查**　复核 [G6909](./simple-directions-20270101/intermediateaverage103.md) 的求导与 [G6910](./simple-directions-20270101/leadingtrace103.md) 的迹，特别检查任意非正规中间域和几何一般纤维上的常数域。另查 [G6889](./simple-directions-20270101/tiedremainder103.md) 的并列权。
2. **一般路线**　从 [G6925](./simple-directions-20270101/commonshift103.md) 出发。对 $x$ 的 $N$ 个根上的辅助值 $Z_i$ 取 $\prod_{i<j}(Z_i-Z_j)^2$。按底值核对极点和分歧的符号，分开有极和无极的轨道，再按 [G6919](./simple-directions-20270101/verticalends103.md) 的质量计同组损失，尝试改进 [G6924](./simple-directions-20270101/allsizes103.md)。
3. **多分量**　接 [G6906](./simple-directions-20270101/firstgone103.md) 的 $B=2e+3$，由 $qB\equiv1\bmod e$ 和 $e\mid p$ 开始，保留多条图线、低重根及所有后继边。避免把局部相位计数当作全局分量数。

[本卷论文](./simple-directions-20270101/book.pdf) 与 [重放程序](./simple-directions-20270101/replay103.py) 已存档。所有手写的新几何结果仍应复核，猜想开放。

## 第一百零二卷后的第一步

沿 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 和本项目 G 盘 `work/checkout` 继续。先核对远端分支头、本地改动和保留的 `PAUSE.md`。查明是否已有 `--previous` 在执行，避免重复。第十至九十八卷完整递归已退出零，见[验证记录](VERIFICATION.md)。

1. **独立审查**　从 [G6833](./rotating-centers-20270101/negativewidth102.md) 重算 $F$ 的极阶与符号，从 [G6835](./rotating-centers-20270101/onlyleaf102.md) 核对中心末组的大小，再从 [G6825](./rotating-centers-20270101/directdivision102.md) 独立检查除法基。查出缺口时先记录并修正。
2. **多轨道**　取 [G6842](./rotating-centers-20270101/nextfamilies102.md) 第二行与 [G6844](./rotating-centers-20270101/enlargedorbit102.md)，在 $w=1/x,\ z=x^{B-1}(y-\beta)$ 上追踪所有 $2e$ 个非零方向。验证根组宽度与两次幂和的精度，尝试构造 $z^2(z^{2e}+A(w)z^e+C(w))$。保留另一轨道的独立修正。
3. **一般路线**　脱离旋转假设，提炼适用于任意多条简单方向的除法判据。若遇多尺度，先对 [G6843](./rotating-centers-20270101/outermost102.md) 的第一行定位两个连续换边，再分别处理 [G6841](./rotating-centers-20270101/capacity102.md) 正剩余量的高重轨道。继续保存中文论文、复算源码、证书、失败记录和九个入口。

## 第一百零二卷起点 · G6768

沿本项目 G 盘 `work/checkout`、分支 `research/20261229-contracted-lines` 与 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，先核对最新头、[状态](STATUS.md)、[验证](VERIFICATION.md)及未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。保留所有原有改动。检查已有历史重放是否退出，避免重复。

1. 复核 [G6743](./quadratic-bases-20261231/coefficientroute101.md) 至 [G6745](./quadratic-bases-20261231/integralshortcut101.md)，尤其 $r$ 的首一方程、一般纤维坐标和有限极点。
2. 从 [G6767](./quadratic-bases-20261231/nextcritical101.md) 的非平凡旋转入手。先求另一目标的变换律，再区分固定中心是多项式还是有有限极点。研究相应换图、目标曲线与分歧轴。
3. 对没有旋转的多个临界点，先处理导数只有两个不同根的情形。保留两根可能被交换的情况。继续独立核对及中文论文，不能把 [G6742](./quadratic-bases-20261231/directsmall101.md) 的必要条件当成一般证明。

## 第一百零一卷起点 · G6688

只在本项目 G 盘 `work/checkout`、分支 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。核实最新提交、[状态](STATUS.md)、[验证](VERIFICATION.md)和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。保留所有已有改动和归档。先核对正在运行的历史递归是否结束。

1. 独立复核 [G6663](./vertical-centers-20261231/etaleopen100.md) 至 [G6667](./vertical-centers-20261231/gapbetween100.md) 的仿射性、底坐标选择和首项导数，特别检查各层没有平面图时的依赖。
2. 在 [G6686](./vertical-centers-20261231/intrinsicproblem100.md) 取 $a=2$，分离 $v$ 对两个根的迹与反迹。以面积限制极点，分别处理顶点值非常数和常数的情形。回查 [G6577](./double-origin-20261231/oddterm99.md) 的一元整性论证能否推广。
3. 对本原且全轴真分歧的情形，回到 [G6451](./conjugate-intersections-20261231/sumrow98.md) 的共轭交数与 [G365](./orbits-20261220/separate21.md) 的长短边数据。保存精确核对、局部 Lean 定理与中文论文，独立标明尚未验证的推广。

## 第一百卷起点 · G6608

仅在本项目 G 盘 `work/checkout`，分支 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。核对最新头、[状态](STATUS.md)、[验证](VERIFICATION.md)与未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。不要修改该文件。[第九十九卷默认重放](./double-origin-20261231/replay99.py)已核实。另查第 10 至 98 卷原递归的进程和实际结果，避免重复启动。

1. **独立审查。** 从 [G6579](./double-origin-20261231/eliminated99.md) 的 $A=cX^a$ 和 $b=\beta+C X^{(m-1)a+1}y$ 出发。先处理 $z,Z,u$ 都正则的情况，再分开 $\beta$ 有极点、常值取普通根或临界根。用面积及竖线像检查各个必要条件。
2. **分量与单值。** 检查 [G6604](./double-origin-20261231/rotations99.md)、[G6606](./double-origin-20261231/blocklattice99.md) 的每个分块在有限图和补轴上的中心。研究 [G6597](./double-origin-20261231/evenonly99.md) 未涵盖的非有限下降，以及高底极阶下特殊直线的根分割。
3. **一般路线。** 回到 [G6451](./conjugate-intersections-20261231/sumrow98.md) 的全部共轭交数，讨论无真中间域、全补轴分歧及多条匹配分量。无分歧输入与 Keller 对存在性都不得视为已证。继续保留失败记录、中文论文、可复算源码、局部形式证明与九份入口。

## 第九十九卷起点 · G6528

沿用 G 盘本项目 `work/checkout` 和 `research/20261229-contracted-lines` 分支、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。先对照最新头、[状态](STATUS.md)、[验证](VERIFICATION.md)和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`，从 [G6527](./conjugate-intersections-20261231/openend98.md) 或其后最新可核处继续。第 10 至 94 卷整链及第 95 至 97 卷分段可核，另有一次中断重跑，避免重复启动同一工作。

1. **审查。** 重新核对 [G6472](./conjugate-intersections-20261231/cyclic98.md) 的开集和正规性、[G6486](./conjugate-intersections-20261231/finiteiff98.md) 的收缩、[G6504](./conjugate-intersections-20261231/wholeplane98.md) 的全局正则、[G6514](./conjugate-intersections-20261231/rationaltest98.md) 的常数项及 [G6518](./conjugate-intersections-20261231/ringcondition98.md) 的量词。对 [G6434](./companion-contacts-20261231/cuspsplit97.md) 含简单极项的重根模型直接在两张仿射图比较正合原函数。
2. **伴随分量。** 检查 [G6527](./conjugate-intersections-20261231/openend98.md) 的 $a=2$ 代换与两张图的中心线。展开切线族，算候选换元的行列式、域次数、轴上分歧、最高项和伴随分量。保留 [G6522](./conjugate-intersections-20261231/otherbranches98.md) 中的纵向单值问题。
3. **一般理论。** 把 [G6451](./conjugate-intersections-20261231/sumrow98.md)、[G6464](./conjugate-intersections-20261231/crossgains98.md) 的交数比较用于无真中间域和非完整方格。继续研究交环上的高次括号与所有补轴真分歧的情形。保留原推导，补齐论文、验证、失败记录和九份入口。未有经严格复核的一般证明或真实反例前保持开放。

## 第九十八卷起点 · G6448

在本项目 G 盘 `work/checkout` 和 `research/20261229-contracted-lines` 接续。先核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、最新提交、[验证](VERIFICATION.md)及未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。核实第 10 至 94 卷递归状态，避免重复启动。从 [G6447](./companion-contacts-20261231/limits97.md) 或更新已复核处继续。

1. **审查。** 分别核对 [G6379](./companion-contacts-20261231/varyinglift97.md) 的变化根、[G6385](./companion-contacts-20261231/verticalhyperplane97.md) 的既约截面、[G6400](./companion-contacts-20261231/localdegree97.md) 的局部次数、[G6410](./companion-contacts-20261231/degreeinequality97.md) 的混合交数和 [G6426](./companion-contacts-20261231/strictminimal97.md) 的有限覆盖。独立重查 [G6439](./companion-contacts-20261231/cuspweight97.md) 的首面论证。
2. **伴随分量。** 从 [G6441](./companion-contacts-20261231/cuspnormal97.md) 恢复三次纤维的另外两片。分类 [G6444](./companion-contacts-20261231/halfexception97.md) 的半阶抵消与正则平移。对重根分母比较 [G6425](./companion-contacts-20261231/planechart97.md) 的两个平面开图。保留多条长边轴和 [G6361](./conjugate-traces-20261231/arithmeticlimit96.md) 的整数候选。
3. **一般路线。** 在正规闭包的一张光滑模型上同时取共轭横坐标的纤维类，重算 [G6410](./companion-contacts-20261231/degreeinequality97.md)，研究互不包含的域。探索没有真中间域、辅助多项式一次以及等号时的其他限制。
4. 维护中文 ctexbook、推导、精确源代码、日志、失败记录及九个入口。沿用本独立分支及 PR，不合并。未严格验证完整一般证明或真实反例前保持开放。

## 第九十七卷起点 · G6368

在本项目 G 盘 `work/checkout` 和 `research/20261229-contracted-lines` 接续。核实 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、最新提交、[验证](VERIFICATION.md)和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。先查第 10 至 94 卷递归重放的实际状态，避免重复运行。从 [G6367](./conjugate-traces-20261231/differentialmodel96.md) 或更新已核实处继续。

1. **独立审查。** 逐步核对 [G6302](./conjugate-traces-20261231/residuefactor96.md) 的固定根、[G6330](./conjugate-traces-20261231/ordinaryend96.md) 的小盘专门化、[G6338](./conjugate-traces-20261231/noverticalline96.md) 的直线提升与 [G6353](./conjugate-traces-20261231/actualzeros96.md) 的实际零端组。检查 [G6364](./conjugate-traces-20261231/highcharge96.md) 在有限补轴的特殊点如何取开根图。
2. **伴随分量。** 在 [G6347](./conjugate-traces-20261231/orienteddegree96.md) 按有向对拆分横极点的局部次数。在 [G6364](./conjugate-traces-20261231/highcharge96.md) 用另一条补轴在有限参数的交数，计入每个因子的横向次数和原函数极阶。比较 [G6366](./conjugate-traces-20261231/rankordinary96.md) 的二次分量和有高重常数片的情形。继续核对多条匹配轴和 [G6361](./conjugate-traces-20261231/arithmeticlimit96.md) 的终式整数。
3. **一般理论。** 研究 [G6315](./conjugate-traces-20261231/fixcorner96.md) 的相邻域、全体共轭以及 [G6362](./conjugate-traces-20261231/exactdx96.md) 的原函数在各方向的约束。保留本原扩张、辅助多项式一次与多个分歧分量，不依赖固定曲线。
4. 同步数学手证、中文 ctexbook、精确代码、日志、错误记录与九个入口。沿用同一独立分支及 PR，不合并。未严格独立验证完整一般证明或实际反例前保持开放。

## 第九十六卷起点 · G6288

沿用本项目 G 盘 `work/checkout` 和 `research/20261229-contracted-lines`。核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、[验证](VERIFICATION.md)、未跟踪的 `research/contracted-lines-20261229/PAUSE.md` 与最新提交。先查第 10 至 94 卷历史重放，有进程则沿用。从 [G6287](./omitted-exponents-20261231/entrynext95.md) 或更新已复核断点继续。

1. **独立复核。** 核对 [G6222](./omitted-exponents-20261231/deviation95.md) 的积分符号、[G6255](./omitted-exponents-20261231/passcover95.md) 的相位类、[G6267](./omitted-exponents-20261231/phasecheck95.md) 的闭路阶以及 [G6270](./omitted-exponents-20261231/levelmatch95.md) 至 [G6272](./omitted-exponents-20261231/projectedlength95.md) 的返回长度不变性。区分手证和局部 Lean 证明。
2. **分量和分裂。** 沿 [G6274](./omitted-exponents-20261231/largeroot95.md) 的大局部次数零点检查实际负后继。比较 [G6285](./omitted-exponents-20261231/firstpole95.md) 的第一个极点、[G6286](./omitted-exponents-20261231/lowestlost95.md) 的 $k-E$ 个有限根与一般竖线上的共轭，优先核对 $k=E$ 及提前省去更多项的情形。
3. **一般理论。** 推广 [G6279](./omitted-exponents-20261231/allconjugates95.md) 和 [G6281](./omitted-exponents-20261231/horizontaldegree95.md) 到任意赋值，研究最小多项式与迹的相容条件。保留原扩张本原、长边多极轴和多条匹配分量的情形。不得以指定曲线或有限算例替代一般证明。
4. 保存研究论文、数学推导、复算代码、日志、失败记录和九个入口，继续同一分支及 PR，不合并。一般证明或实际多项式反例未经严格独立复核前仍标为开放。

## 第九十五卷起点 · G6208

核对本地分支 `research/20261229-contracted-lines`、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、[验证](VERIFICATION.md)和未跟踪的 `research/contracted-lines-20261229/PAUSE.md`。仅在本项目 G 盘 `work/checkout` 操作。先检查第 10 至 94 卷递归重放的状态，避免重复启动。从 [G6207](./residual-sheets-20261231/endpoints94.md) 或更晚已复核提交继续。

1. **独立审查。** 由 [G470](./widths-20261220/together25.md)、[G2647](./synchronized-blocks-20261227/return54.md) 重新检查 [G6174](./residual-sheets-20261231/selectedgroups94.md) 的整组计数与 [G6179](./residual-sheets-20261231/squaregroup94.md) 的数值交数。核对 [G6186](./residual-sheets-20261231/zeroalso94.md) 的零平方独立性以及 [G6199](./residual-sheets-20261231/periodtypes94.md) 在接入路下的周期传播。
2. **分量与分裂。** 假设下层最大真像层严格早于原层。固定第一个省去的 $\gamma$ 项，精确追踪 [G3013](./local-fibres-20261227/fillzero56.md)、[G3017](./local-fibres-20261227/nodeorders56.md) 和 [G3023](./local-fibres-20261227/statebudget56.md) 的所有负后继及普通单零。核实哪一个上方连通部分可投到下层活动片，并研究 [G3035](./local-fibres-20261227/signedode56.md)、[G3041](./local-fibres-20261227/extraroot56.md) 的算术限制。另处理原层最后真像保留的情形。
3. **一般路线。** 推广 [G6195](./residual-sheets-20261231/lastbound94.md) 及 [G6204](./residual-sheets-20261231/noequal94.md) 到分母多次增长，审查上层实际环带在中间域的投影与各层返回的相容性。同步研究全部目标多项式的次数、对数微分及无穷赋值，避免依赖特定分歧图。
4. 保存中文论文、手证与复核、精确代码、形式化结果、失败和下一步。推送到本分支及既有 PR，不合并。完整一般证明或真实反例经严格独立复核前保持开放。

## 第九十四卷起点 · G6128

核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、`research/20261229-contracted-lines`、本地 HEAD 及原有未跟踪 `PAUSE.md`。只用本项目 G 盘 `work/checkout`。从 [G6127](./corner-valuations-20261231/twosigns93.md)、[验证](VERIFICATION.md)和更新的已核实提交接续。先查历史重放进程或退出码，避免重复启动。

1. **审查与片数。** 独立推导 [G6124](./corner-valuations-20261231/vertexproof93.md) 单标号式及 [G6125](./corner-valuations-20261231/saturatedcost93.md) 的消元。结合 [G368](./orbits-20261220/crossing21.md)、[G369](./orbits-20261220/primitive21.md)、[G384](./ramification-20261220/moment22.md) 给 [G6126](./corner-valuations-20261231/cubictail93.md) 中高次二重轴的上界。处理单共轭曲线是否必为同一短式水平集。再放宽到任意盘轨道、多个补充行。
2. **多分量。** 同时保留 [G6081](./corner-valuations-20261231/fivegraphs93.md) 的图线，列出正负方向全部临界值，在同一标号上重建 [G6088](./corner-valuations-20261231/firstdisjoint93.md)、[G6092](./corner-valuations-20261231/acrosssecond93.md) 的非实接入路和 [G6098](./corner-valuations-20261231/movingunion93.md) 的支撑关系。另追踪 [G6079](./corner-valuations-20261231/separatec93.md) 等号后的余式。
3. **一般路线。** 把 [G6060](./corner-valuations-20261231/cornerbasis93.md) 的角点次数基连到真实源曲线及微分。用 [G6106](./corner-valuations-20261231/rationalize93.md) 的有理参数和 [G6029](./critical-products-20261231/layercalc92.md) 的低层消元继续研究相邻次数，避免限制到固定反例曲线。
4. 保存数学论证、中文论文、可复算源码与进度，按既有分支及 PR 提交，不合并。未取得严格独立复核的一般结论前，保持猜想开放。

## 第九十三卷起点 · G6048

先核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、`research/20261229-contracted-lines`、本地 HEAD 和未跟踪的 `PAUSE.md`，从 [G6047](./critical-products-20261231/scope92.md)、[验证记录](VERIFICATION.md)及新提交说明接续。只在本项目 G 盘 `work/checkout` 分支工作。核对历史递归进程或已有退出码，避免重复运行。

1. **独立审查。** 从 [G5810](./cubic-minors-20261231/conductor90.md) 和 [G5875](./cubic-minors-20261231/residueclasses90.md) 复查 [G5978](./critical-products-20261231/finitetraces92.md)、[G6015](./critical-products-20261231/alldouble92.md) 的输入，核实 [G5987](./critical-products-20261231/sevenagain92.md) 的首项损失和 [G5999](./critical-products-20261231/allpowers92.md) 的非整倍数比较。直接对 [G6024](./critical-products-20261231/rationaloperator92.md) 的微分算子做另一种系数检验。
2. **多分量。** 从 [G6041](./critical-products-20261231/childmeet92.md) 的完整纤维交集和 [G6046](./critical-products-20261231/allfirstnegative92.md) 的首负次出发，把 [G2296](./mixed-traces-20261227/recover51.md) 的逐层深度读入下层。对同一截断比较多个轴的实际高度，结合 [G385](./ramification-20261220/joint22.md) 的指标约束。未有原层单轴组时，分别检验真实临界值碰撞和只在上层可见的分歧点。
3. **一般路线。** 研究 [G6025](./critical-products-20261231/noformalpoly92.md) 只剩一个额外系数和 [G6029](./critical-products-20261231/layercalc92.md) 首个低层方程，争取处理任意 $q$。另从 [G6008](./critical-products-20261231/errorlength92.md) 的误差和与 [G6011](./critical-products-20261231/basesparse92.md) 的列缺失研究没有最低元的情形，寻找覆盖非取等反例的限制。
4. 同步中文论文、源码、精确记录、未解决问题和失败方案。沿用现有分支和 PR，不合并。一般二维雅可比猜想仍未解决。

## 第九十二卷起点 · G5968

先核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、`research/20261229-contracted-lines`、本地 HEAD 及未跟踪的 `PAUSE.md`。阅读 [G5967](./triangle-families-20261231/scope91.md)、[验证](VERIFICATION.md) 和更新的提交说明。只在本项目 G 盘 `work/checkout` 接续。

1. **独立审查。** 从 [G5943](./triangle-families-20261231/twopunctures91.md) 的自由群赋值复算 [G5945](./triangle-families-20261231/windtransport91.md) 的接入道路共轭。检查 [G5950](./triangle-families-20261231/locallabel91.md) 的局部标号、[G5951](./triangle-families-20261231/mixedself91.md) 对有序支对的计数和 [G5954](./triangle-families-20261231/liftneighbors91.md) 的逐点提升。对 [G5966](./triangle-families-20261231/seventhvector91.md) 从乘法表独立确认权的选择、七行主元及全部次数条件。
2. **实际多高度。** 由 [G5957](./triangle-families-20261231/primitivefilter91.md) 对 $\Gamma$ 的同一实际前缀上其他高度逐个检查。取 [G2294](./mixed-traces-20261227/oneaxis51.md) 至 [G2299](./mixed-traces-20261227/assemble51.md) 的单轴分裂树作为有多高度的首例，区分真正不同的临界值及来自同一曲线的共轭。寻找对非浸入支和较早层有效的条件。
3. **一般投影次数。** 将 [G5965](./triangle-families-20261231/threecomparisons91.md) 的次数上界改成低次向量多项式，研究 $x^iW$ 约化后的首系数及非整倍数项。另处理 $e=1$ 和全常数混合项，不能预设临界商约化或真分歧集含低交数对。
4. 核对已有历史运行状态后再启动需要的重放。同步九个入口、中文论文、推导、源码、失败记录和验证输出，沿用现有分支及 PR。一般猜想仍未解决。

## 第九十一卷起点 · G5888

先核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 的 `research/20261229-contracted-lines`、本地 HEAD 和保留的 `PAUSE.md`。读取 [G5887](./cubic-minors-20261231/scope90.md) 及 [验证](VERIFICATION.md)。若后续已有可复核成果，从较新处接续。没有一般证明或反例。

1. 独立重算 [G5884](./cubic-minors-20261231/smallcliques90.md) 的三个参数，核对曲线方程、奇点和交点。由 [G5697](./outer-parity-20261231/degreeonegraphs88.md) 的参数或重新推导的中心式，分类 $m=4$ 的全部取等解，注意不能无条件除以系数。向 $m=5$ 及更大次数推进。
2. 用自由基直接重算 [G5852](./cubic-minors-20261231/fivevectors90.md) 至 [G5859](./cubic-minors-20261231/sixindependent90.md)，复核 [G5877](./cubic-minors-20261231/baseverify90.md) 的环生成和 [G5880](./cubic-minors-20261231/localpairs90.md) 的局部长度。检查三分量的分歧、无穷远及单值条件。
3. 从 [G5845](./cubic-minors-20261231/pullbackpolar90.md)、[G5870](./cubic-minors-20261231/derivativechecks90.md) 推出高次适用的整除和原始权界。寻找对所有次数统一的限制。低次结论不得代替 Keller 条件。
4. 避免重复启动历史重放。保存推导、反向检验、源码、输出和中文论文。同步九个入口，沿用现有分支及 PR，保留历史。

## 第九十卷起点 · G5808

只在本项目 G 盘 `work/checkout` 的 `research/20261229-contracted-lines` 续做 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。先核对 HEAD、[验证](VERIFICATION.md)、[G5807](./trace-interpolation-20261231/scope89.md) 以及后续提交。保留未跟踪暂停文件和已有改动。先查第 10 至 88 卷递归进程和输出，已成功时对照 [previous.expected](./trace-interpolation-20261231/previous.expected) 再记实跑，不重复启动。

1. **审查。** 在 $T(u)$ 有重分歧、$x(u)$ 有分支重合时独立推导 [G5758](./trace-interpolation-20261231/polarlagrange89.md)，核对 [G5787](./trace-interpolation-20261231/universalpull89.md) 的投影和 [G5790](./trace-interpolation-20261231/shortouter89.md) 的严格次数，检查 [G5796](./trace-interpolation-20261231/fixedsections89.md) 中截面数能否加强。
2. **一般路线。** 从 [G5726](./outer-parity-20261231/generaltrace88.md) 出发，在 $\mathbb C[x,z]/(z^2-P)$ 直接使用 $\tau=-Q-2Pz$ 上的自由模。令 $U=Q'+3P'z$。若 $R(\tau)-x$ 简单零点很少，尝试以小次数 $H$ 消去这些点，考察 $HP(R'U+1)^2/(R-x)$ 的整除和最高权。须同时处理奇数与偶数次的 $P$，给出严格上界、失败范围或反例。
3. **多分量。** 保留 [G5801](./trace-interpolation-20261231/contactindex89.md) 的奇异支贡献。分析 [G5805](./trace-interpolation-20261231/commonword89.md) 的有限环路和无穷幂的联立限制。用 [G5806](./trace-interpolation-20261231/mixedgap89.md) 将小交数检验推广到更长的半群初段。

在任何模型内的结论之外，继续检验能否覆盖全部潜在反例。未获完整证明和独立复核前保持未解决状态。

## 第八十九卷起点 · G5728

只在 G 盘本项目 `work/checkout` 的 `research/20261229-contracted-lines` 继续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。先核对分支头、[验证](VERIFICATION.md)、[G5727](./outer-parity-20261231/scope88.md) 及后续提交。保留未跟踪暂停文件和其他改动。第 81 卷历史重放先核进程、输出和退出码，已有成功实跑则对照预期逐项验证后保存，不重复启动。

1. **独立审查。** 回到 [G5066](./ramification-traces-20261230/centeredH80.md)、[G5134](./outer-cycles-20261230/outererrors81.md)、[G5642](./split-centers-20261231/invertgrid87.md) 的原始两迹，重算 [G5652](./outer-parity-20261231/newcoordinates88.md) 至 [G5659](./outer-parity-20261231/oddvanish88.md) 的归一化和标号奇偶性。检查 [G5674](./outer-parity-20261231/presenthead88.md) 至 [G5679](./outer-parity-20261231/ninecontradiction88.md) 在 $E=9$ 时，所有正负幂、单位因子和非外侧支是否均低于所取精度。
2. **高倍数伴随分量。** 从 [G5717](./outer-parity-20261231/highercompanion88.md) 的 $y=B(T)+xC(T)$ 出发，$T$ 取首一且次首系数零。先研究 $(m,d)=(4,3),(5,2)$。利用 $T-F(X,B+XC)$ 的系数与 $x(u)$ 在 $T$ 上的共轭迹比较，保留 $C=0$。按 [G5725](./outer-parity-20261231/layercost88.md) 把额外穿孔计入低层单值群。
3. **一般路线。** 对 [G5726](./outer-parity-20261231/generaltrace88.md) 先构造不同奇次数和偶次数的临界曲线，证明或否定三迹核的插值条件。检验 [G5714](./outer-parity-20261231/monoidinclusion88.md) 与 [G5509](./separated-heights-20261231/ordinarycontact86.md) 联立后给出的缺数限制。复审 [G5696](./outer-parity-20261231/branchlength88.md) 的局部重数及 [G5705](./outer-parity-20261231/squareloss88.md) 的唯一无穷点假设。

手证、有限代数计算、局部形式验证和一般猜想分别标记。未经全证独立复核，不宣布解决。

## 第八十八卷起点 · G5648

仅在本项目 G 盘的 `work/checkout` 和 `research/20261229-contracted-lines` 接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。保留未跟踪的暂停记录和所有现有改动。先核对本地与远端提交、[验证](VERIFICATION.md)和最新章节。若已有后续提交，按实际断点继续。第 81 卷历史链先查进程、退出码与逐项输出，不重复启动。

1. **独立审查。** 对 [G5643](./split-centers-20261231/firstchange87.md) 至 [G5646](./split-centers-20261231/paramgrid87.md) 从两条原始迹重算直接变化和归一化导数。特别检查 $o-u<0$ 时多项式部分的负幂及 $U_*$ 造成的精度损失。复核 [G5575](./split-centers-20261231/wildlabel87.md) 的五进单位论证、[G5637](./split-centers-20261231/rotinterpolation87.md) 的插值分母和 [G5546](./separated-heights-20261231/allquadratics86.md) 的反向代入。
2. **多中心。** 从 [G5647](./split-centers-20261231/endquarter87.md) 分开 $K=0$ 和 $a=1$。前者要求 $u=ga/v$ 为偶整数且 $\sigma_{o+u}\sigma_{o-u+4g}\ne0$。先将奇标号按模四分开反解，检验 $u\equiv2\bmod4$ 能否让归一化减项消失。再查同一标号在参数倒数下的反向条件。后者先取 $m=2$、$o=1$，保留重合阶，检验 [G5638](./split-centers-20261231/orderdigits87.md) 中的 $h,2h$ 两种倍数。
3. **一般路线。** 回查 [G5525](./separated-heights-20261231/equalitybound86.md) 的特征指数条件，续做 [G5526](./separated-heights-20261231/lowfunction86.md) 的三次投影。用 $T=t^3-3bt+d$ 和迹零基 $t,t^2-2b$ 分解一般参数式，区分有理与亏格一判别曲线。继续检查额外穿孔对多条伴随分量的影响。

所有分量结论均受坐标模型约束。严禁据本卷的验证结果宣布二维雅可比猜想获证。

## 第八十七卷起点 · G5568

在 G 盘既有 `work/checkout` 的 `research/20261229-contracted-lines` 上接续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。先核实 `git status`、本地和远端提交、[已实跑的验证](VERIFICATION.md)与 `AGENTS.md`。保留未跟踪 `PAUSE.md` 和全部既有改动。历史链第 10 至 80 卷已实跑，后续先查运行中的第 81 卷及其后继。未实跑的 `previous.expected` 不可算作完成。

1. **独立复核。** 检查 [G5546](./separated-heights-20261231/allquadratics86.md) 前的反向代入在 $C_m'$ 零点处如何传递重数，以及 [G5565](./separated-heights-20261231/threevalues86.md) 的约去公因数和三次式重数。再回查 [G5525](./separated-heights-20261231/equalitybound86.md) 所需的全部特征指数假设。
2. **多中心。** 从 [G5567](./separated-heights-20261231/opensplit86.md) 取最大的 $d=\ell_\omega/5$，对 $w^k$ 逐个比较以 $w_0$ 为底的第一、第三部分。先假定所有非单位中心均属第一类，检测非空真子集的五次首根和。然后单独考察第二类五次式及三次单位根的两条普通支。
3. **一般路线。** 从 [G5526](./separated-heights-20261231/lowfunction86.md) 与第八十五卷 G5424–G5433 研究三次投影极小交数。将 $T$ 写为 $t^3-3at+b$，分析 $X=R(T)$ 和 $Y$ 在迹零基 $t,t^2-2a$ 上的表达。区分临界曲线是有理曲线和亏格一曲线的情形。回查不使用不交对时的覆盖限制。

每一步分别记清真实模型、独立多项式问题、形式验证和有限测试的边界。

## 第八十五卷后从 G5488 接续

先在本项目 G 盘 `work/checkout` 核实 `research/20261229-contracted-lines`、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、最新提交及[验证记录](VERIFICATION.md)。保留暂停文件及未提交内容。历史重放依据现有进程与日志接续，不重复启动。

1. 从[G5487](./extra-meridians-20261231/nextdirection85.md)复查[G5478](./extra-meridians-20261231/cutoff85.md)至[G5483](./extra-meridians-20261231/fromcurves85.md)的相位数。对照 [G382](./ramification-20261220/axes22.md) 的闭包交数，考察一个分量在本层已用正幂区分全部换根，且同层没有其他真分歧像时，能否与自交、单值群和非浸入点预算相容。先辨明使用的分歧像集合。
2. 审查[G5433](./extra-meridians-20261231/classification85.md)与[G5468](./extra-meridians-20261231/lonelypair85.md)。逐一确认前卷树形步骤和[G5414](./extra-meridians-20261231/finiteouter85.md)的周期提升、[G5418](./extra-meridians-20261231/nocabling85.md)的中心方向，以及[G5466](./extra-meridians-20261231/onepoint85.md)对横向一次轴的处理。保留唯一缺边时[G5438](./extra-meridians-20261231/fiberclosure85.md)中正规闭包的共轭条件。
3. 从第八十三卷 [G5301](./branch-moments-20261231/onecenter83.md) 复算多中心问题。先核对单中心证明所需迹和长度，允许多个五重中心及多条伴随分量。

## 第八十四卷后从 G5408 接续

仅在本项目 G 盘 `work/checkout` 中核对 `research/20261229-contracted-lines`、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、最新提交和[验证记录](VERIFICATION.md)，保留暂停文件。历史重放按已有进程及日志分段接续，不重复启动。

1. 复审[G5391](./translated-contacts-20261231/connectedbranch84.md)和[G5401](./translated-contacts-20261231/equalthm84.md)。先从[G5353](./translated-contacts-20261231/targetend84.md)、[G5372](./translated-contacts-20261231/covertrace84.md)、[G5379](./translated-contacts-20261231/flatgrowth84.md)和[G5396](./translated-contacts-20261231/wholemonodromy84.md)入手，另算链接同态与两个底圈的提升。对照第四卷 [G20](./seven-20261214/twists4.md) 的树形证明，确认新推导哪些步骤独立。检查判别式抵消给出的二重零及四组标号的定向。
2. 从[G5407](./translated-contacts-20261231/continue84.md)构造所有额外真分歧经线的正规闭包，在一般纤维与总补空间分别求轨道。先证分块能否下降至有限中间域，再用[G5391](./translated-contacts-20261231/connectedbranch84.md)。继续检查多分量、高次数伴随分量和额外穿孔内的支撑。避免将有限单值例子推广成一般结论。
3. 独立回查第八十三卷 [G5301](./branch-moments-20261231/onecenter83.md) 与 [G5294](./branch-moments-20261231/cardinal83.md) 中压低平方根误差、模四投影及选择整簇的条件。将 $s=j+z$ 与 $\mu=5j-2$ 的公因数保留在首根递推中，先处理多个中心而没有外侧支的分量。继续第八十二卷 G5205 的一元条件和多组支撑问题。

## 第八十三卷后从 G5328 接续

在本项目 G 盘 `work/checkout` 的指定分支核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、最新提交和[重放实测](VERIFICATION.md)，保留未跟踪的暂停文件。不要重复启动已在运行的历史重放。先看[G5326](./branch-moments-20261231/missingpoint83.md)、[G5327](./branch-moments-20261231/consequences83.md)及第八十一卷 G5108–5116，三条路线接续。

1. 从有理函数除子以外的角度审查 G5115。同一第一值的纤维积上比较第一投影与高度差的分歧。保留非恒等对角共轭、无穷非零常数、竖直平移造成的常值分量。检验能否延伸到有多个无穷点的参数曲线。
2. 将[G5323](./branch-moments-20261231/orderedpairs83.md)、[G5326](./branch-moments-20261231/missingpoint83.md)与同像参数计数对照。研究单支高重、异支强切和多分量交点分别怎样消耗普通次数。对真实 Keller 平面的应用先核查 G380 的几何输入，不要求二次坐标。
3. 复核[G5301](./branch-moments-20261231/onecenter83.md)中整簇选择、两个展开精度和模四投影。若 $\gcd(j+z,5j-2)>1$，逐个中心计算根的分裂与所需误差。继续第八十二卷 G5205 的一元条件、一次首系数及多组支撑，保留所有未排除的情形。

## 第八十二卷后从 G5248 接续

只在本项目 G 盘原工作区和指定分支核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、本地与远端提交头，保留暂停文件。先看[默认重放实测](VERIFICATION.md)与[G5244](./quartic-descent-20261231/sevenend82.md)至[G5247](./quartic-descent-20261231/resmoments82.md)，辨明本卷哪些排除依赖精确计算。继续三条路线。

1. 复核第八十一卷 G5125、G5126 的整簇条件和[G5245](./quartic-descent-20261231/consttrace82.md)的常数结论。设 $n=4s-\mu$，对 $1\le k\le\min(3z,s-1)$，把[G5247](./quartic-descent-20261231/resmoments82.md)的四组行写成简单首根代数上的向量。单根用隐函数求导，五重根通过所有根的总和扣除单根。先查秩随 $s,n$ 的变化，再尝试用有理微分的极点与留数给出一般证明。单独研究 $3z<s-1$、多个中心及有外侧循环的情形。
2. 对[G5205](./quartic-descent-20261231/input82.md)的模型寻找不随 $z$ 增长的障碍。首系数四次和八次的第一个未排除值均为 $z=8$，更高次时先查[G5223](./quartic-descent-20261231/solvers82.md)和[G5226](./quartic-descent-20261231/anydivision82.md)。不能把齐次矩阵的核向量当成实际输入。
3. 另审查第八十一卷 G5097、G5098 的局部对偶和 G5115 的接触计数。推进不受二次坐标限制的一般性路线，保留多个匹配分量与六项多组支撑问题。

## 第八十一卷后从 G5168 接续

只在本项目 G 盘工作区原分支核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 和[历史实测](VERIFICATION.md)。保留暂停记录。读[G5167](./outer-cycles-20261230/nextreview81.md)、[G5150](./outer-cycles-20261230/quarticreduce81.md)、[G5154](./outer-cycles-20261230/unshiftlinear81.md)、[G5155](./outer-cycles-20261230/unshiftrem81.md)、[G5165](./outer-cycles-20261230/newthreshold81.md)及[G5097](./outer-cycles-20261230/exactdisc81.md)。

1. 先从未平移方程推广[G5154](./outer-cycles-20261230/unshiftlinear81.md)，把 $j=2$ 的 $R$ 改成任意次数，求线性系统的秩和兼容条件。$z=2$ 已由第七十九卷 G4963 的 $t_1\ne0$ 排除。先试 $z=3,4$。逐一核对每个最高项非零条件，并用平移方程复核。
2. 独立审查[G5162](./outer-cycles-20261230/negativealpha81.md)和[G5163](./outer-cycles-20261230/normsparse81.md)的形式开根与范数次数，检查能否处理 $n<L$ 及多个五重中心。保持单轴和多轴、一个像和多个像的区别。
3. 对[G5094](./outer-cycles-20261230/charlength81.md)、[G5097](./outer-cycles-20261230/exactdisc81.md)、[G5098](./outer-cycles-20261230/globaldisc81.md)的局部对偶与[G5112](./outer-cycles-20261230/logdiff81.md)、[G5115](./outer-cycles-20261230/unionheight81.md)的平移接触寻找独立计算。另推进无二次坐标假设的一般证明路线，并继续保留六项多组问题。

## 第八十卷后从 G5088 接续

核对当前分支、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 及历史实测。只用 G 盘本项目已有工作区，保留暂停记录。先看[G5087](./ramification-traces-20261230/auditnext80.md)、[G5070](./ramification-traces-20261230/evencensus80.md)、[G5072](./ramification-traces-20261230/fullcount80.md)和[G5085](./ramification-traces-20261230/outerforced80.md)。

1. 独立复核[G5032](./ramification-traces-20261230/cyclicnormal80.md)的商作用、[G5040](./ramification-traces-20261230/towerdisc80.md)的局部代数及[G5050](./ramification-traces-20261230/localdrop80.md)在两个投影同时分歧时的交长。重算[G5079](./ramification-traces-20261230/clustertrace80.md)、[G5082](./ramification-traces-20261230/normouter80.md)的精度，记录每处整组性。
2. 研究部分外侧循环的范数和幂和，检验幂次在参数换底前后何时为整数。分别处理重中心、多个外侧循环及较小 $z$。
3. 探索把[G5051](./ramification-traces-20261230/imagegroups80.md)的切线比较转到多轴情形，另保留稀疏多组问题及不假设二次坐标的一般路线。区分形式验证、有限计算、手写条件证明与仍待证的猜想。

## 第七十九卷后从 G5008 接续

核对分支、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 和历史实测。读[G5007](./shift-relations-20261230/overview79.md)、[G5006](./shift-relations-20261230/auditpoints79.md)、[G4956](./shift-relations-20261230/quadraticagain79.md)、[G4983](./shift-relations-20261230/fiberdegree79.md)、[G5002](./shift-relations-20261230/onecomponent79.md)。沿用本项目 G 盘工作区，保留未跟踪的暂停记录。

1. 重算[G4949](./shift-relations-20261230/induction79.md)的标号常数、[G4961](./shift-relations-20261230/exactlength79.md)的局部长度及[G4994](./shift-relations-20261230/fartraces79.md)至[G5001](./shift-relations-20261230/complement79.md)的误差和重数。优先记录可能改变结论的漏洞。
2. 在一次模型中计算临界参数导数的公因子、伴随覆盖的有限分歧和亏格，区分自身分支和相交的另一参数。
3. 在偶次模型中用 $V$ 固定的方向导数重建首项，核对尺度、重中心和总片数。保留未解的稀疏情形。
4. 另考察一般非固有分量的正规化、不同分量间的交数及分歧限制。每一条命题写明是否真的需要这两张图或二次形式。

## 从 G4928 接续

先核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、本地状态、已运行的重放与[复算记录](VERIFICATION.md)，保留旧断点，读[G4927](./sparse-root-scales-20261230/nextgroups78.md)和[G4925](./sparse-root-scales-20261230/sixsparse78.md)。**二维雅可比猜想仍未解决。**

1. 独立检查[G4865](./sparse-root-scales-20261230/sparsebound78.md)和[G4897](./sparse-root-scales-20261230/rankcriterion78.md)的极限交换、统一界和修正列。对六项输入，先尝试将[G4923](./sparse-root-scales-20261230/linearrankone78.md)的相位判据同时用于两对共轭根，检查能否排除四个非零坐标严格交替的情形。检查三次极限的公共根能否满足两个覆盖条件。
2. 回到[G4799](./adjacent-coefficients-20261230/quadraticbound77.md)的四次及一般偶次首系数。区分参数化平面族的条件反例、其输入的存在性与未受限制的一般问题。
3. 继续追踪多个匹配分量、临界值范数与有限缺点。一般路线回查第七十五卷 G4621 两类共同边对任意潜在反例的限制。

保存推导、源码、实测与失败记录，更新中文 ctexbook 和九个入口。分支继续独立，不合并。

## 从 G4848 继续

先核对独立分支、PR、正在运行的历史链和[验证](VERIFICATION.md)，保留全部改动与原始暂停记录。读[G4846](./adjacent-coefficients-20261230/jointstatement77.md)、[G4847](./adjacent-coefficients-20261230/nextdouble77.md)。**二维雅可比猜想尚未解决。**

1. 相邻三项取 $m=Y/X^D$。当 $D=3,\ m\to-4/27$，延长[G4837](./adjacent-coefficients-20261230/thirdorder77.md)到五阶。用实际参数下靠近二重根的因子消去其极点，比较剩余单根的对数曲率。须从[G4832](./adjacent-coefficients-20261230/differences77.md)的差分估计证明复系数组合保持所需主阶。$D=2$ 时另按 $1+4m$ 相对 $L^{-2}$ 的尺度分类，不能用三阶尾段除法。
2. 独立复核[G4813](./adjacent-coefficients-20261230/multiplication77.md)乘法估计、[G4822](./adjacent-coefficients-20261230/inversecoeff77.md)两侧求和、[G4834](./adjacent-coefficients-20261230/shortnorm77.md)短段差分及[G4841](./adjacent-coefficients-20261230/smoothweights77.md)变动测试函数。尝试得到有效的次数限制。继续处理[G4799](./adjacent-coefficients-20261230/quadraticbound77.md)的四次和一般偶次首系数。
3. 审查多条匹配分量的临界值范数、有限缺点和补点。一般路线回查前卷 G4621 的两族共同边，避免用一元方程替代所有潜在反例。

保存实际证明、失败记录、程序、日志和中文 ctexbook，维护九份入口，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

## 从 G4768 继续

先核对分支、PR、历史重放进程及[验证](VERIFICATION.md)，保留既有检查点。读[G4763](./odd-obstructions-20261230/supportresult76.md)至[G4767](./odd-obstructions-20261230/nextadjacent76.md)。**一般二维雅可比猜想仍未解决。**

1. 独立复核[G4748](./odd-obstructions-20261230/intervalproof76.md)的离散区间归纳和[G4753](./odd-obstructions-20261230/twovars76.md)的约化退化轴。给[G4715](./odd-obstructions-20261230/strictconvex76.md)的卷积尝试任意阶矩阵正性证明，检查是否可控制长段低次项。
2. 相邻三项令 $r=1,\ D=q-s,\ m=Y/X^D$。从[G4766](./odd-obstructions-20261230/adjacentmatrix76.md)的 $N,N+1,N+2$ 下降量开始，先处理 $D>2s+3$ 的二次多项式。检查消去线性项后是否可迫使 $m$ 实。再与[G4765](./odd-obstructions-20261230/lastadjacent76.md)的反号比较。有限次数从[sparsecheck76.py](./odd-obstructions-20261230/sparsecheck76.py)改造，保留首个变量约化为零的检查。
3. 继续审查多匹配根临界值、特殊水平、补点和三条以上支撑。一般路线回查上一卷第二族的残余因子。独立记录每一步的前提、反例搜索、形式验证和仍存的缺口。

下一卷保存精确源码、实测、中文 ctexbook 及九个入口，沿用 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)。

## 第七十五卷后的起点 · G4688

在 G 盘本项目 `work/checkout`、`research/20261229-contracted-lines` 继续，核对本地与远端、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、[实测](VERIFICATION.md)、[G4685](./residual-poles-20261230/oddpart75.md)至[G4687](./residual-poles-20261230/nextproblem75.md)和现有进程。保留全部历史、未跟踪的 `PAUSE.md` 及已有改动。仍未解决一般猜想。

1. **独立审查。** 从[G4631](./residual-poles-20261230/twoevaluate75.md)、[G4636](./residual-poles-20261230/onecritical75.md)、[G4640](./residual-poles-20261230/samebase75.md)回查特殊值、临界值和坐标阶。从[G4658](./residual-poles-20261230/stableline75.md)、[G4662](./residual-poles-20261230/centerestimate75.md)、[G4678](./residual-poles-20261230/tworoots75.md)、[G4682](./residual-poles-20261230/highweight75.md)复核稳定线、系数增长、商根的两个重数和最高权比例。对系数路线复查[G4615](./residual-poles-20261230/simplezero75.md)的三次项和[G4619](./residual-poles-20261230/factorial75.md)的符号。
2. **几何路线。** 对[G4687](./residual-poles-20261230/nextproblem75.md)中的 $p(p-2wp')=(6X-4)p-3X^2+12X-48cw$ 保留 $X=wB^2$、$B(0)=0$、$p(0)=-4$、$c\ne0$ 和[G4685](./residual-poles-20261230/oddpart75.md)未消元的第二式。先查最高项与重数，再找对任意 $q\ge3$ 的矛盾。继续多匹配、总次数七的多分量及高次伴随曲线。
3. **一般路线。** [G4621](./residual-poles-20261230/firstresult75.md)已将第一族限制为至多一个数位。在第二族上对两个成比例的初式独立提升，检查比第一族多出的消去。继续处理 [G4270](./axis-contact-20261230/latesystem70.md) 的零列及末层相容性，并探索不依赖固定曲线的方法。
4. **实测与入库。** 默认历史已有第 10–70 卷实测。先查第 10–71 卷的运行状态并逐项核验。单卷用 `python -B research/residual-poles-20261230/replay75.py`。维护中文论文、源码、实际日志和九份入口，沿用现有分支及 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。

## 第七十四卷后的起点 · G4608

在 G 盘本项目 `work/checkout` 继续使用 `research/20261229-contracted-lines`。保留未跟踪的 `PAUSE.md` 和全部历史。核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、[验证记录](VERIFICATION.md)、[G4606](./punctured-graphs-20261230/crossreview74.md)、[G4607](./punctured-graphs-20261230/return74.md)与实际进程。一般问题尚未解决。

1. **独立审查**。对照[G4533](./punctured-graphs-20261230/specialorder74.md)与[G4542](./punctured-graphs-20261230/edgereview74.md)检查交数的前提，复核[G4561](./punctured-graphs-20261230/affineexchange74.md)的互逆延拓、[G4573](./punctured-graphs-20261230/centercheck74.md)的中心及[G4577](./punctured-graphs-20261230/endsign74.md)至[G4579](./punctured-graphs-20261230/countaxis74.md)的补点计数。对数导数一侧从[G4589](./punctured-graphs-20261230/block74.md)的三个残块、[G4591](./punctured-graphs-20261230/cost74.md)费用和[G4597](./punctured-graphs-20261230/terminal74.md)末层求导复查。
2. **一般路线**。先在[G4605](./punctured-graphs-20261230/excess74.md)的样本上直接检验[G4585](./punctured-graphs-20261230/source74.md)四重整除所需的初式。保留权恰为 $a$ 的全部项，结合末层微分方程区分 $2a<\lambda$ 与 $2a=\lambda$。分开检查第一族和第二族。仍须处理 [G4270](./axis-contact-20261230/latesystem70.md) 的零列和最后一层，继续探索不依赖固定曲线的归约。
3. **分量路线**。取 $g=D(A)B+P(A)$，$D$ 有至少两个不同零点，$\gcd(D,P)=1$。先处理保投影时一般 $A$ 直线上 $f$ 的零极点与固定因子，检查 $g$ 在另一条曲线上恒定的例外。继续查七次分拆和高次伴随曲线。
4. **持久化**。默认历史链已有第 10–69 卷实测。逐项核验第 10–70 卷实际输出后再递进。区分实测、预期摘要、可选长测。更新九份入口、复算源码及中文 ctexbook 论文，以现有分支和 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 交付，不合并。

## 第七十三卷后的起点 · G4528

沿用 G 盘本项目 `work/checkout` 和 `research/20261229-contracted-lines`，保留未跟踪的 `PAUSE.md`。核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、[验证记录](VERIFICATION.md)、[G4527](./digit-edges-20261230/hyperbolareview73.md)和已有重放进程。维护本仓库并保留历史。当前未解决一般猜想。

1. **独立审查。** 从[G4519](./digit-edges-20261230/localdegree73.md)至[G4525](./digit-edges-20261230/limitingnorm73.md)重算光滑曲线交于正规曲面奇点的两次取阶、缺点的方向与范数。另查[G4478](./digit-edges-20261230/twocorrection73.md)的二阶修正、[G4491](./digit-edges-20261230/mixed73.md)的清分母、[G4500](./digit-edges-20261230/normal73.md)的平面图延拓。
2. **分量几何。** 接续[G4526](./digit-edges-20261230/hyperbolabound73.md)，研究 $A^r B+P(A)$ 的两条支撑情形。投影 $z=g$ 的外积因子为 $A^{-r}$，$A=0$ 上的特殊值是 $P(0)$。先分别处理一般投影的端系数与特殊纤维。另查其余七次分拆和更高次同伴，尤其单条七次。
3. **一般路线。** 接续[G4479](./digit-edges-20261230/smallbound73.md)、[G4480](./digit-edges-20261230/identity73.md)，检查归一化单位相反且 $2n+1$ 被素数整除时的下一权。返回 [G4270](./axis-contact-20261230/latesystem70.md) 处理整数指数列与第 $q$ 层的相容性。保留不依赖短截面或固定曲线的其他方向。
4. **核验与入库。** 已实测历史默认链到第 68 卷。后续按进程退出码及实际输出单独核对，再逐卷递进。保留预期与实测的区别。更新中文论文、九份入口、复算源码和实测记录，继续使用独立分支及 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)，不合并。

## 第七十二卷后的起点 · G4448

沿用 G 盘本项目的 `work/checkout` 与 `research/20261229-contracted-lines`，保留未跟踪的 `PAUSE.md`。核对 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、[验证记录](VERIFICATION.md)、[G4447](./coordinate-support-20261230/handoff72.md)和仍在运行的重放，避免重复启动。

1. **独立核查。** 从[G4431](./coordinate-support-20261230/scope72.md)逐项回推[G4387](./coordinate-support-20261230/twobranches72.md)两个分支、[G4398](./coordinate-support-20261230/chains72.md)短链、[G4414](./coordinate-support-20261230/residue72.md)楔积、[G4419](./coordinate-support-20261230/smoothproduct72.md)延拓与[G4429](./coordinate-support-20261230/smallD72.md)低次判别式。核对[G4436](./coordinate-support-20261230/minima72.md)的进位、[G4439](./coordinate-support-20261230/filtration72.md)的过滤和[G4443](./coordinate-support-20261230/firstorder72.md)的修正。
2. **支撑。** 从[G4413](./coordinate-support-20261230/onetwothree72.md)的 $a,f=aw+c,g=G(a,f)$ 开始，放开 $g$ 的次数，区分顶点固定或被交换，追踪每一条曲线上的缺点。另由[G4430](./coordinate-support-20261230/seven72.md)研究单条七次及高次一般水平。继续多个根、多条匹配分量和高次伴随分量。
3. **一般路线。** 从[G4434](./coordinate-support-20261230/reciprocal72.md)的倒数系数计算任意 $M$ 的下边和相邻有限和。不得把[G4445](./coordinate-support-20261230/smallfactor72.md)的一条边推到全部下标。独立检查整指数、第 $q$ 层和其他判别式次数，保留脱离指定图的路线。
4. 先在仓库根执行 `python -B research/coordinate-support-20261230/replay72.py`。若需第 10–71 卷默认链，另加 `--previous`。大整数独立复算另用 `bezout72.py --full`。保存推导、失败记录、中文论文与精确输出，不合并 PR。

## 第七十一卷后的起点 · G4368

核对 `research/20261229-contracted-lines`、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、未跟踪的暂停记录与运行中的重放。读[G4367](./quartic-support-20261230/handoff71.md)、[G4345](./quartic-support-20261230/boundall71.md)、[G4366](./quartic-support-20261230/generalcheck71.md)及[验证记录](VERIFICATION.md)。只在本项目 G 盘的原工作区继续。

1. **复核。** 独立推导[G4306](./quartic-support-20261230/axisextension71.md)的两个商和[G4308](./quartic-support-20261230/nearest71.md)的根差界，检查[G4312](./quartic-support-20261230/fiberpoles71.md)的相对微分、[G4323](./quartic-support-20261230/normalign71.md)的范数指数及[G4341](./quartic-support-20261230/twenty71.md)的覆盖。另查[G4355](./quartic-support-20261230/countreal71.md)与[G4363](./quartic-support-20261230/strictedge71.md)并保留第六十九卷高次正性证书的独立复算任务。
2. **分量。** 从[G4316](./quartic-support-20261230/oneline71.md)和[G4330](./quartic-support-20261230/ratio71.md)检查一般坐标曲线与另一支撑。明确换元后哪些极阶和范数公式仍成立，尝试以[G4308](./quartic-support-20261230/nearest71.md)的同轨约束限制总次数六及以上。保留两个根、多个匹配分量及高次伴随分量。
3. **一般路线。** 扩展[G4362](./quartic-support-20261230/primepower71.md)的首项赋值至非素数幂，保留[G4351](./quartic-support-20261230/shiftsetup71.md)的完整参数条件。另查整数幂列、第 $q$ 层相容性、其他判别式次数和域次数。
4. 从仓库根运行 `python -B research/quartic-support-20261230/replay71.py`。加 `--previous` 会先重放第 10–70 卷的默认链。避免重复启动。保存源码、实测、中文论文、依赖、失败与未决问题，沿用未合并 PR。

## 第七十卷后的起点 · G4288

先核对 `research/20261229-contracted-lines`、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、未跟踪的暂停记录及在运行的重放进程，再读[G4287](./axis-contact-20261230/summary70.md)与[核验记录](VERIFICATION.md)。沿用工作区与已有改动，保持原始归档只读。

1. **独立审查。** 从[G4277](./axis-contact-20261230/cubicslope70.md)的偏导和[G4278](./axis-contact-20261230/criticalvalues70.md)的临界值开始，重建[G4283](./axis-contact-20261230/onepoint70.md)的唯一漏点、[G4285](./axis-contact-20261230/smallpair70.md)的正则函数极部与[G4286](./axis-contact-20261230/lastsign70.md)的总次数。另查[G4236](./axis-contact-20261230/modulus70.md)、[G4240](./axis-contact-20261230/separate70.md)、[G4250](./axis-contact-20261230/oddfork70.md)、[G4266](./axis-contact-20261230/regularity70.md)和[G4271](./axis-contact-20261230/separation70.md)。把局部公式、几何前提和全局结论分开。
2. **多分量。** 从 [G4039](./conjugate-axis-20261230/smallroot67.md) 至 [G4042](./conjugate-axis-20261230/cubicminus67.md) 的根接触计算单条四次支撑，明确 [G4096](./punctured-chart-20261230/summary68.md) 所排除的坐标形。对多支撑列出总次数五的分拆，保留不平行、多个匹配分量、两个根与高次伴随情形。
3. **一般路线。** 按[G4247](./axis-contact-20261230/table70.md)、[G4258](./axis-contact-20261230/forksummary70.md)检查末端图 $C'$ 的各零点，利用[G4260](./axis-contact-20261230/triangular70.md)的全局余式复核高阶相容性。研究[G4270](./axis-contact-20261230/latesystem70.md)的共同零点和整指数例外，另行审查其他判别式次数。
4. 从仓库根用 `python -B research/axis-contact-20261230/replay70.py` 重放本卷。加 `--previous` 会先重放第 10–69 卷的默认链，勿与已有进程重复。续写中文 ctexbook、源码、日志、依赖与未决问题，保留本分支和未合并 PR。

## 从 G4208 开始 · 三次复核、退化临界点与多分量

先核对当前提交、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、未跟踪的暂停文件、[验证记录](VERIFICATION.md)和正在运行的进程。阅读[G4207](./mixed-cubic-20261230/handoff69.md)、[G4188](./mixed-cubic-20261230/cubicclaim69.md)与[G4201](./mixed-cubic-20261230/globalpole69.md)。沿用已启动的递归重放，保留所有历史。

1. **路线 A**　从原始 $dV\wedge dU$ 复核[G4164](./mixed-cubic-20261230/fourlines69.md)和[G4180](./mixed-cubic-20261230/finalseventh69.md)的误差符号。独立检查[G4172](./mixed-cubic-20261230/highcols69.md)的秩特化、[G4185](./mixed-cubic-20261230/interp69.md)的插值和[G4196](./mixed-cubic-20261230/nondegenerate69.md)的切锥。查第 66 卷 G3894–3896、G3916–3927 的输入条件，看是否仍有隐含的平面或单轴假设。
2. **路线 B**　从第 67 卷 G4039–4044 的多支撑出发，检查总次数四的分拆及分数极阶。保留 G4096 以外的单支撑曲线、两个根、多个极分量及高次数伴随分量。尝试把[G4191](./mixed-cubic-20261230/localindex69.md)的余长比较用到只有一条光滑真轴的局部图，不能对交叉点照搬。
3. **路线 C**　取 $q\ge5$，写出非齐次低权扰动。对 $V=X^2+Y^s$ 的退化临界点，从加权算子 $2X\partial_Y-sY^{s-1}\partial_X$ 入手，检查首部能否为某光滑曲线方程的幂。另在 $\beta=0$ 的 $W=0$ 图研究 $V=WQ^2-C(W)$ 的临界退化。与[G4202](./mixed-cubic-20261230/commonzeros69.md)、[G4204](./mixed-cubic-20261230/highernodes69.md)、[G4205](./mixed-cubic-20261230/doublenodes69.md)的导数和次数限制联用。保留其他判别式次数、域次数与一般性证明研究。

按卷保存推导、失败入口、精确程序及实测，维护中文 ctexbook 和九份项目记录。分批提交同一分支并更新 PR，不合并。

## 从 G4128 开始 · 独立复核与混合型

先核对分支头、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、未跟踪的暂停文件、[验证记录](VERIFICATION.md)与在途进程。继续已经启动的历史重放。读[G4127](./punctured-chart-20261230/exit68.md)、[G4108](./punctured-chart-20261230/branchcase68.md)至[G4113](./punctured-chart-20261230/merger68.md)及第 66 卷 G3906–3912。

1. **路线 A**　由行列式的原始齐次分量独立重建[G4114](./punctured-chart-20261230/seventh68.md)至[G4116](./punctured-chart-20261230/rank1768.md)的符号和整数证书。另从有限和证明[G4121](./punctured-chart-20261230/finitehyper68.md)的递推，核对[G4124](./punctured-chart-20261230/dirichlet68.md)两端的权及[G4125](./punctured-chart-20261230/strictbound68.md)的 $h=1$。复查旧卷中有关 $D(0)$ 和直线纤维化的前提。
2. **路线 B**　由第 67 卷 G4039–4044 检查总支撑次数四的各分拆，保留分数极阶与多条匹配分量。[G4096](./punctured-chart-20261230/summary68.md)只排除单支撑且具有幂次方程的一族。另查两个特殊值和非线性底中的高次伴随分量。
3. **路线 C**　取 $q=3,\beta\ne0$。从[G4111](./punctured-chart-20261230/gammaterm68.md)的 $\gamma X$ 开始保留混合型第二层的两项修正。在余一类先用 $G=0$，余二类先用[G4113](./punctured-chart-20261230/merger68.md)的 $\Delta_\gamma=0$。再检查 $q>3$ 的低权下降，尝试把[G4126](./punctured-chart-20261230/allodd68.md)推广到未齐次化的情形。保留更高判别式次数、多个短截面和 $N\ge3p$ 的独立研究。

按卷更新中文 ctexbook、九份接续记录、推导、失败、源码和实测日志，分批提交同一独立分支并更新 PR，不合并。

## 从 G4048 开始 · 穿孔直线与一般分母

核对分支头、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、未跟踪暂停文件、[验证记录](VERIFICATION.md)和在途进程，继续原重放，避免重复。先读[G3968](./conjugate-axis-20261230/scope67.md)、[G4000](./conjugate-axis-20261230/onepole67.md)、[G4010](./conjugate-axis-20261230/determinant67.md)至[G4013](./conjugate-axis-20261230/constanttrace67.md)、[G4043](./conjugate-axis-20261230/puncture67.md)至[G4047](./conjugate-axis-20261230/exit67.md)。

1. **路线 A**　独立检查固定层指数、原点开根的正规延拓和 $e-mB$。回查[G4037](./conjugate-axis-20261230/linear67.md)低次项、[G4027](./conjugate-axis-20261230/equalunits67.md)长截面同号以及[G3992](./conjugate-axis-20261230/separation67.md)的中心根排除。
2. **路线 B**　剩余 $B=1$ 时取 $S=1/b,\ T=f/b$。对合交换两者。先查 $\eta$、$F$ 在共同漏线上的阶，判断新开平面能否覆盖这些线。比较一般 $V$ 在 $(S,T)$ 的最高齐次项、$T/S=-1$ 的有限中心和对角方向的符号。
3. **路线 C**　[G4040](./conjugate-axis-20261230/matching67.md)的首项匹配适用于多分量。处理四次时区分每个旋转轨道的长度、同首项根数和下一接触阶，不预设零曲线为穿孔直线。另行推进双特殊值、一次解、无二次对合的中间层与高次数情况。

保留推导、失败、源码和实测日志，更新九份接续记录、中文论文及同一 PR，不合并。

## 从 G3968 开始 · 对合端的根与全局轴

核对分支头、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、未跟踪暂停文件、[验证进度](VERIFICATION.md)和在途进程。读[G3967](./volume-form-20261230/exit66.md)、[G3959](./volume-form-20261230/conjugate66.md)至[G3965](./volume-form-20261230/invariants66.md)以及[G3949](./volume-form-20261230/width66.md)。继续已有进程，避免重复。

1. **路线 A**　独立复核对合端的符号、$\xi$ 的选取、循环扩张次数与极点位置。分开 $a=0$ 和 $a\ne0$。检查 $H^J T_1$ 清极点时是否遗漏非真轴。反向归约另查[G3924](./volume-form-20261230/lastw66.md)的原函数障碍。
2. **路线 B**　沿 $t-\beta=z_0^r$ 将 $y$ 写成与 $\xi$ 仿射相关的首段。比较 $H$、$t^\iota$ 的有限极点与 $\iota D_i$ 的交数，检验[G3964](./volume-form-20261230/polefactor66.md)的正阶能否改为精确重数。合并[G3956](./volume-form-20261230/generator66.md)和[G3965](./volume-form-20261230/invariants66.md)对零点的限制。
3. **路线 C**　将首系数生成扩张域的论证拆出，辨清哪些结论可用于没有二次对合的正规对应。回查多短截面和 $n\ge3p$，避免偷用 $b=1$ 或 $\rho=2$。

保存来源、推导、失败、源码、实测记录和中文论文。更新九份接续文件与原分支 PR，不合并。

## 从 G3888 开始 · 四生成元环的额外结构

先核对分支头、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、未跟踪暂停文件和[重放进度](VERIFICATION.md)。读[G3887](./double-model-20261230/breakpoint65.md)、[G3877](./double-model-20261230/uniformaxes65.md)和[G3882](./double-model-20261230/sproper65.md)。沿用当前进程，避免重复启动。

1. **路线 A**　逐项核对等模线极限的次序和收缩中心上有限性的证明。对照第 29–30 卷 G593–647，列明哪些步骤假设了原始全域、特殊参数次数或存在平面图。
2. **路线 B**　从[G3885](./double-model-20261230/sdegree65.md)的 $\sum\lambda_i K_i=Me+1$ 出发，在 $W=0$ 的平面图、乘积图和循环商点分别算典范形式的阶。分开 $\beta=0,D(0)=0$ 与其余情况。仅在初始条件得到证明后才引用反向方程。
3. **路线 C**　突破 $b=1$。对短截面上的平方特化及更高权的开根多项式部分作局部比较，记录是否仍要求 $n<3p$。独立检查 $n\ge3p$ 的适用范围。

保留推导、反例、源码、实际日志和中文论文。每轮核实未提交改动、分支和 PR，不合并。

## 从 G3808 开始 · 二次模型与竖直阶

先核对分支头、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、未跟踪的暂停文件和[验证记录](VERIFICATION.md)中的整链状态。读[G3794](./split-scales-20261230/interval64.md)、[G3802](./split-scales-20261230/inside64.md)至[G3807](./split-scales-20261230/oneend64.md)。避免与进行中的工作重复。

1. **路线 A**　在 $s^{-1}=0$ 与 $H_2=0$ 的交点改用 $y=s^{-ql}V$。独立证明 $\tau$ 局部只由 $s^{-1}$ 和 $y-a s^{-ql}$ 的幂乘单位给出。核对长截面是否迫使 $d_*=\deg_h D$，按 $l=1,2$ 区分无穷分歧。
2. **路线 B**　对 $qM=2g+1$，把 $H_2/L^q$ 写成 $Z_0^{-g}$ 的二次式。分开线性项非零和消失两种情形。对 $qM=g+1$ 和双图，保留两张图的不同短端常值，用[G3806](./split-scales-20261230/quadratic64.md)的平方特化核对最高权。
3. **路线 C**　从[G3796](./split-scales-20261230/puiseux64.md)至[G3799](./split-scales-20261230/phasejoin64.md)反向检查增长折线及更多轨道的相位计数。检查是否可由多项式部分产生独立于圆柱选择的正则函数，或用更一般的典范形式比较。
4. 结论必须按适用范围标记。保留全部历史、计算、失败例、中文论文、入口和 PR。一般猜想没有解决。

## 从 G3728 开始 · 分裂尺度与活动片

先核对分支、最新提交、[PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57)、未跟踪的暂停说明和现有重放进程。读[G3727](./intermediate-orbits-20261229/continued63.md)与[G3715](./intermediate-orbits-20261229/rationaltree63.md)至[G3721](./intermediate-orbits-20261229/missingfinite63.md)。先看[验证范围](VERIFICATION.md)，避免重复启动长链。

1. **路线 A。** 从 $U=Y^{pW}$ 固定大参数，在每个首面 $z^W H(Z)=c$ 的正规化上计算 $V$ 的第一个非常数系数。核实它的极点、不可约分量、开根旋转和实际点的对应数。用比较极限直接检查[G3720](./intermediate-orbits-20261229/justoneterminal63.md)的唯一性。
2. **路线 B。** 在方向盘内延拓终式全部有限单根，逐步比较 $t-c_0$ 的阶，判定早期分裂有几张可用片。若能限制在三片，再从 $(1,3),(2,3)$ 倒推[G3723](./intermediate-orbits-20261229/backpure63.md)，不得先设父重数上限。另查[G3688](./intermediate-orbits-20261229/centerindex63.md)中心的多枝情形。
3. **路线 C。** 确认哪些步骤适用于任意盘外轨道，哪些需要盘外传递。保留多真像、同像分量和高次数。检查能否将不同尺度所得不等式相加，继续寻找一般交比或微分阻碍。
4. 本项目唯一持久化记录在 GitHub。按[接续指令](../AGENTS.md)保留全部历史，更新推导、错误路径、论文、验证和九份入口。不得擅自合并或宣布解决。

## G3647 后的起点 · 2026-12-29 UTC

仅在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 当前分支接续，保留旧卷、暂停文件和未提交成果。先读[状态](./STATUS.md)、[依赖](./PROOF_DEPENDENCIES.md)、[验证](./VERIFICATION.md)，核对 `10d3129` 的[第 62 卷论文](./pencil-monodromy-20261229/book.pdf)及其后提交。从仓库根执行 `python -B research/pencil-monodromy-20261229/replay62.py` 可重放本卷。先核实上卷递归是否结束及有无更新，勿重复启动。

1. **路线 A。** 对[G3647](./pencil-monodromy-20261229/limitations62.md)三个接口逐一独立检查。特别把[G3573](./pencil-monodromy-20261229/livetransport62.md)从盘边移动到有限单根的共轭路径与[G3588](./pencil-monodromy-20261229/orbitshape62.md)中每个不动标号的实际代表区分开。核实[G3613](./pencil-monodromy-20261229/virtualcircle62.md)–[G3614](./pencil-monodromy-20261229/smoothcover62.md)的有限局部覆盖和[G3624](./pencil-monodromy-20261229/vanishing62.md)的非约化限制。
2. **路线 B。** 以[G3585](./pencil-monodromy-20261229/basecircle62.md)的 $H,K,B_0$ 为起点，取任意中间域。检验 $B_0$ 是否正规化 $K$ 并与 $H$ 交换。对每个 $\langle H,B_0\rangle$ 轨道先除底圈，再从[G3571](./pencil-monodromy-20261229/firstvariable62.md)的 $R(w)$ 构造商覆盖，保留基点和路径的选择。尝试令 G3588 的次数乘上该轨道的底圈长度，核对全部片数和 $K$ 的真实不动点数。绝不能先设 $K$ 保持底圈轨道。
3. **路线 C。** 由[G3643](./pencil-monodromy-20261229/rankidentity62.md)的交比维数恒等式及[G3645](./pencil-monodromy-20261229/coordinate62.md)的全源坐标检验，研究是否存在强迫降秩的目标导子或源坐标。并在一般域扩张上寻找反例来界定所需的 Keller 条件。若仅在有限次数或特定支撑下有效，单独记录限制。

第 63 卷可从 G3648 开始。结论须区分手证、明确外部输入、机器复算及仍未解决的问题。

## G3567 后的起点 · 2026-12-29 UTC

在 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 的 `research/20261229-contracted-lines` 上从最新已核实提交继续。保留暂停记录，先核对现有进程、[研究状态](./STATUS.md)、[依赖](./PROOF_DEPENDENCIES.md) 和[验证范围](./VERIFICATION.md)。从仓库根执行 `python -B research/terminal-covers-20261229/replay61.py`。检查历史链是否仍在运行，勿重复启动。

1. **优先做不依赖大交错投影的证明。** 对 [G3475](./terminal-covers-20261229/primitive61.md)、[G3478](./terminal-covers-20261229/movingbase61.md)、[G3481](./terminal-covers-20261229/diskaction61.md)、[G3483](./terminal-covers-20261229/packets61.md) 和 [G3497](./terminal-covers-20261229/redundant61.md) 的盘外群，取任一不止一块的全单值不变分划。若盘边在商上平凡，考察它在盘外群中的正规闭包。利用标号本原性和盘内的逐片不动列，判断是否迫使整个盘内作用平凡。再检验盘外像能否交换。
2. **用同一商检验一般有理铅笔。** 设 $R(v)=T(U,V)$，其中 $T$ 为目标有理函数。若 $T$ 沿固定有限组盘外路径趋向同一常数，证明诱导的置换是否必为循环。别预设复合方程不可约。尝试对所有目标多项式证明源域的相对代数闭包不增加。非常数首值、方向存在基点时另作处理。
3. **独立审查。** 检查 [G3480](./terminal-covers-20261229/liftpaths61.md) 的多张图计满片数、[G3517](./terminal-covers-20261229/graph61.md) 的不定点、[G3537](./terminal-covers-20261229/lowpoles61.md) 的两种阶、[G3551](./terminal-covers-20261229/endwedge61.md) 的第二外积、[G3564](./terminal-covers-20261229/twospare61.md) 的跨行共轭。继续追查 [G3501](./terminal-covers-20261229/columncycles61.md) 的块相位、同像与高次伴随。
4. **保持一般目标。** 另推 $f(S)+Xg(S)+Yb(S)$ 的外积，寻找能覆盖一般中间域的必要条件。保存真实计算、反例模型、形式化边界、九份入口和中文论文，不合并。猜想仍未解决。

## 第六十卷之后 · 2026-12-29

从 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 所在 `research/20261229-contracted-lines` 最新已核实提交继续，核对工作树与进程，保留未提交的暂停记录。先读 [STATUS](./STATUS.md)、[命题依赖](./PROOF_DEPENDENCIES.md)、[验证](./VERIFICATION.md) 及 [G3444](./axis-20261229/largest60.md)、[G3452](./axis-20261229/deckmarks60.md)、[G3464](./axis-20261229/logarea60.md)、[G3467](./axis-20261229/arbitraryedge60.md)。在仓库根执行 `python -B research/axis-20261229/replay60.py`。第 10–59 卷默认递归链已有一次独立的成功记录。

1. 路线 A 重新核对 [G3419](./axis-20261229/implicit60.md) 的有限路径单值识别、[G3442](./axis-20261229/detect60.md) 的共轭支撑、[G3451](./axis-20261229/deckcenter60.md) 的中心稳定子和 [G3458](./axis-20261229/collinearchains60.md) 的轴极限。尝试在缺少单图本原性时构造反模型。在 [G3466](./axis-20261229/allorders60.md) 中检查三因子的重排不会误改原对数导数。
2. 路线 B 从 G2873、G2875、G3004 的任意终式图重算首面 $H^q/K^p$ 的可分解性。先分析唯一长轮换跨块时的内部有理函数，再核对开根、基参数的非平凡置换和多张图的相关性。保留高次伴随、同像与较少固定片的例外。
3. 路线 C 对 [G3464](./axis-20261229/logarea60.md) 的 $f(S)+X+Y$ 撤去顶点根次数互异。分别考察棱水平、两个棱外顶点同次、一个棱外顶点与端点同次。另试 $f(S)+Xg(S)+Yh(S)$，考虑对数外积中额外的一元 Wronskian 因子。检查这些方法是否能从任意中间域出发。
4. 保存新推导、失败例、源码和真实验证记录。维护九份入口、中文 ctexbook 与 PDF，并按用户指定的分支和 PR 交付，不合并。猜想尚未解决。

## 第五十九卷之后 · 2026-12-29

继续 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 的 `research/20261229-contracted-lines` 最新可复核提交。本轮按用户的分支限定操作。核对工作区和已有进程，保留原有未提交内容。先读 [G3366](./five-terms-20261229/fiveindependent59.md)、[G3373](./five-terms-20261229/arbitrary59.md)、[G3389](./five-terms-20261229/cross59.md)、[G3391](./five-terms-20261229/pyramidcheck59.md) 和[状态](./STATUS.md)、[依赖](./PROOF_DEPENDENCIES.md)、[核验](./VERIFICATION.md)。在根目录运行 `python -B research/five-terms-20261229/replay59.py`。前卷完整默认递归链已有独立记录。

1. 路线 A 复核 [G3368](./five-terms-20261229/endpoint59.md) 的端点除子、[G3379](./five-terms-20261229/othercolumn59.md) 的同时取到、[G3384](./five-terms-20261229/formalorders59.md) 的形式对数和 [G3390](./five-terms-20261229/wronskian59.md) 的齐次校正。用低维退化模型测试跳过这些假设将怎样失败。
2. 路线 B 先接续 [G3281](./contracted-lines-20261229/rankdefect58.md) 的三组无秩零点数值例外与 [G3285](./contracted-lines-20261229/blockdeficit58.md) 的多块移动量，保留同像高次伴随分量和其他分歧来源。不要因新支撑结论中断原有多分量路线。
3. 路线 C 取五项三维指数中三点共线的情形，除去单项式后写成 $f(S)+X+Y$。先分析 $S$ 的根变量指数非零且 $f$ 有重根时轴上的最低阶抵消，再处理根次数重复。另从任意中间域检验能否构造满足 [G3370](./five-terms-20261229/budgettheorem59.md) 前提的生成元，或用分母次数替代全部商正则。
4. 保存新推导、失败例、可复算代码和真实输出。更新九份入口、中文 ctexbook 与 PDF，分支和 PR 交付，不合并。一般证明或真实反例尚未建立。

## 第五十八卷之后 · 2026-12-29

从 [PR #57](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/57) 的 `research/20261229-contracted-lines` 最新可复核提交接续。按本轮的分支约定保留现有工作区和全部未提交内容。先核对 [G3330](./contracted-lines-20261229/boundaries58.md)、[状态](./STATUS.md)、[依赖](./PROOF_DEPENDENCIES.md)、[验证](./VERIFICATION.md)及[失败记录](./FAILED_APPROACHES.md)。在仓库根重放 `python -B research/contracted-lines-20261229/replay58.py` 和 `python -B research/contracted-lines-20261229/supplement58.py`。查看已有重放进程，避免重复启动。

1. 路线 A 独立复核 [G3304](./contracted-lines-20261229/alllifts58.md) 的一般纤维不可约与所有提升，[G3312](./contracted-lines-20261229/twopunctures58.md) 的几何一般纤维、[G3313](./contracted-lines-20261229/tracedescent58.md) 的迹和 [G3321](./contracted-lines-20261229/logarithmicregularity58.md) 的全部仿射素因子。按 [G3326](./contracted-lines-20261229/flatdirect58.md) 的直接证明检验低维支撑是否确实不依赖 G3172。对 G3263 继续回查前卷多极点分类。
2. 路线 B 保留 [G3285](./contracted-lines-20261229/blockdeficit58.md) 的 $S'$。按同一分歧像合并高次伴随分量，比较移动片数和每个分歧像在一般单项式纤维上的交数。对单前缀，先检验 [G3281](./contracted-lines-20261229/rankdefect58.md) 余下三组无秩零点的数值例外，再约束其他参数必有的光滑轴秩零点。
3. 路线 C 从五个三维指数点开始，先假设每四点仿射无关，令 $m$ 为四行指数矩阵的本原核向量。检查 $J=\sum k_i Z_i$ 是否可能恒零，临界平面上 $\prod(z_i/c_i)^{m_i}=1$ 的奇点、坐标线交点与标记的极阶。检查能否找到第二个独立的乘积关系。另保留非一般位置和更多项，不能将此子问题认作一般归约。
4. 更新九份入口、精确源码、实际输出和中文论文。手写结论须标明依赖和范围，独立分支及 PR 交付，未经授权不合并。一般证明或真实反例经严格复核前保持未解决。

## 第五十七卷之后的起点 · 2026-12-29

从 [PR #56](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/pull/56) 的最新可复核提交接续，先核对全部分支和历史，执行 `python -B research/projection-gap-20261228/replay57.py`。读 [适用范围](./projection-gap-20261228/finalaudit57.md)、[状态](./STATUS.md)、[命题依赖](./PROOF_DEPENDENCIES.md)和[失败路径](./FAILED_APPROACHES.md)。本卷不合并。

1. 路线 A 从 [两个线性方程](./projection-gap-20261228/secondderivation57.md)反算 (3178)，检查 (3177b) 在单位分母的两张图内都成立。独立审查 [极点乘积](./projection-gap-20261228/multiplepoles57.md) 对无穷处的消去、G3170–3172 的双正列与两个全重纤维，并在相位证明中核算初值、端点和严格号。
2. 路线 B 先固定 W=3、n=2、r=2、B=3R，保留 D 的一次项重算 [第二位移矩](./projection-gap-20261228/traceshift57.md)，与 G3089 的终式系数联立。对多方向同时用 [简单极点分组](./projection-gap-20261228/severalpoles57.md)，追踪 b₁=h 的块作用和同像轴移动片数。不要将 t=1 作为无条件输入。
3. 路线 C 在 [修正的外微分式](./projection-gap-20261228/powerexterior57.md) 中先尝试 X=P、Y=PᵘQ，再研究一般整数指数矩阵。沿 P=0 时要同时保留两个压缩项和斜率根的局部重数。检验 S 是否能写成齐次因子与 P,Q 的幂的乘积，分开非退化直线族、相交铅笔和平行铅笔。
4. 保存每步证明和反例搜索，分清精确、有限及未决部分。更新九份入口与中文论文，建立新的独立分支及 PR。一般证明或反例完成并经严格独立复核前继续标为未解决。

## 第五十六卷之后 · 2026-12-28

从 research/20261227-local-fibres 的最新可复核提交和独立 PR 接续。先运行 python -B research/local-fibres-20261227/replay56.py，读 [卷末问题](./local-fibres-20261227/twostepaudit56.md)、状态、依赖、验证与失败记录。检查所有分支和未合并提交，保留已有结果。

1. 路线 A 独立复核 G2896–2897 的内外圈连通性、G3017–3027 的空零方向与分母增长、G3037 的存在性输入及 G3050–3053 的长短轨道。核对 G3034 错误推断的修正是否传到后续每处。
2. 路线 B 从分母三开始，记 W=3L、r=p−q、d=m−W。用 G276、G297–298 比较多项式部分在低重根、无穷和每个高重根的极阶。检查当 d=1 时 V 减去开根多项式的常系数组合能否降至很小的次数，再看反向 G255a 的空档是否强迫不可能的雅可比关系。保留所有高重根和两类负标记。
3. 路线 C 不固定分母。对任意末组树建立多项式极阶与最高系数的全局约束，允许待测次数超过组数。并检验各层的单独存在性是否与同一列 Laurent 系数相容。
4. 写入新证明、核查范围、失败记录和精确源码，生成中文 ctexbook 论文。维护九份入口，用独立分支及 PR 交付，不合并。

## 第五十五卷之后 · 2026-12-27

从 research/20261227-laurent-moments 最新可复核提交、独立 PR 及树哈希接续，在仓库根运行 python -B research/laurent-moments-20261227/replay55.py。读 [卷末限制](./laurent-moments-20261227/scope55.md)、状态、命题依赖、验证和失败记录。

1. 路线 A 独立复查 G2873–2878 在开根及不同中心之间是否漏片、G2883–2884 的连通与传递、G2887–2890 的有限轴根分组及本原参数。逐项检查横截指数一、多个同像轴、中心被旋转保持的情形。
2. 路线 B 固定 x=c 小盘。证明活动部分每个局部分量都能接到外圈。用外圈传递、有限轴、保留直线和终式圈数建立上界，再以 G2889 的开根建立下界。用两个微分的绕数和一般纤维的整体 Euler 特征互检。比较 G442–444 的同像标号。
3. 路线 C 研究 U 固定一般值的所有根在各层聚合后的公因数，尤其是从共同高项进入第一条分裂边时的指数。也从 G2849 的唯一递推尝试全局双侧支撑与有限性条件。不要添加单轴、固定曲线、固定分裂数假设。
4. 保存全部推导、精确程序、验证记录与中文 ctexbook 论文，更新九份入口，保留 Git 历史，以新分支向 main 提独立 PR，不合并。

## 第五十四卷之后 · 2026-12-27

从 research/20261227-synchronized-blocks 的最新可复核提交接续，核对独立 PR 和树哈希。先运行 `python -B research/synchronized-blocks-20261227/replay54.py`。读 [卷末复查](./synchronized-blocks-20261227/bridges54.md)、研究状态、依赖、验证和失败记录。

1. 路线 A 重新核对 G2641 在同一层恢复核的论证、G2657 的共轭绕数及 G2724–2725 中两条纯幂式的极点输入。分别检查有限群分类、实际盘、曲线整点与整数端点。
2. 路线 B 从 G2680 的两式提取下一阶，保留 U 的全部余项。在 Z=P(X)+Xᵈz 后，比较给定分支的 V 与 U 的分数幂之差在各子方向的极点。先证明能覆盖 G2696 之外哪些情形，再把 G2646 的异核互素性接回多分量和高次补集。
3. 路线 C 在 [G2720](./synchronized-blocks-20261227/prune54.md) 用 dⱼ=uⱼvⱼ 研究首组的必要整除。若所有首组都不能第一轮删除，同一大素因子要么配对、要么受分母长度限制。结合 G2729 的 A、B、L 同时增长尝试统一排除。另用 G2709 检查更多素因子。保持一般 Keller 对路线，不把两图条件当成原题必然输入。
4. 维护全部记录、精确程序和中文论文，向 main 提交独立分支 PR，保留已有历史，不合并。

## 第五十三卷之后 · 2026-12-27

从 research/20261227-affine-sections 的最新可复核提交接续，先查 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)与[未决](OPEN_PROBLEMS.md)。在仓库根重放 `python -B research/affine-sections-20261227/replay53.py`。长计算另加 `--extended` 或 `--previous`。

- 路线 A 独立复核 G2465 的单位判据、G2495 的判别式差、G2511 的秩零参数和 G2522 的外部定理假设。对 G2537 检查限制后异核的保持，复核 G2551、G2557、G2559 中每个非恒等幂和边界圈。
- 路线 B 从 [G2463](./affine-sections-20261227/shear53.md) 的第 r 层误差出发，先尝试把前面各层的消元写成一个常次数曲线上的单一留数或微分方程。另从 [G2495](./affine-sections-20261227/unified53.md) 对比高次分量的导子和交长，查缺额集中于少数轴参数时的额外整除。
- 路线 C 优先处理 [G2565](./affine-sections-20261227/classes53.md) 同一核内的平移。统一自然标号，取各轴经线的 E 次幂，在各块的循环位移直积上比较坐标差。检验这些经线是否已生成全部平移，若有额外关系，先判定它来自同一标号群上的截面还是来自高度相位。再用 [G2567](./affine-sections-20261227/tight53.md) 研究实际多轴盘及单次分裂。

保留所有卷及历史，另立分支保存推导、计算和论文，向 main 提交 PR，未经授权不合并。

## 第五十二卷之后 · 2026-12-27

从 research/20261227-far-orbits 的最新可复核提交接续，先读 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)和[未决](OPEN_PROBLEMS.md)。在仓库根运行 `python -B research/far-orbits-20261227/replay52.py`。

- 路线 A 复核 [G2347](./far-orbits-20261227/logarithm52.md) 的留数次序、G2360 的修正、G2385 的归纳与 G2393 的分母。独立检查 G2429–2432 的极小正规子群和补齐曲面的边界计数。
- 路线 B 先处理 Q52.1。令 w=ct+b 且 b 非零，L=g(w)+η/w。由 G2389 推广到权降 1 至 r，利用 G2390 在单一标号上的二阶以上位移全为零，逐层决定共同自由参数。将 r+1 层的两条最高系数同 η 为零或负一次系数的条件比较。保留低层消元分母为零的情形。
- 路线 C 从 [G2439](./far-orbits-20261227/total52.md) 出发，按实际高度集分配一般纤维亏格，区分本来同像的多块和额外轨道。多次分裂的同亏格支只剩同构或环面无分歧覆盖。单次分裂须另找支撑或边界限制。独立研究多轴块的局部群。

保留全部前卷和历史，另立分支提交推导、计算与中文论文，向 main 提交 PR，未经授权不合并。

## 第五十一卷之后 · 2026-12-27

从 research/20261227-mixed-traces 的最新可复核提交接续。先读 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)和[未决](OPEN_PROBLEMS.md)。仓库根重放 python -B research/mixed-traces-20261227/replay51.py。

- 路线 A 重新核对 [G2254](./mixed-traces-20261227/change51.md) 至 G2259 的形式复合和支撑，比较 G2270–2272。审查 G2284 边界估计是否覆盖所有相位，并另从完整小盘的边界轮换复查 [G2299](./mixed-traces-20261227/assemble51.md) 至 G2306，特别是不同尺度的标号重叠。
- 路线 B 先处理 Q51.1。在另一像参数 t 上取满足 w=ct+b 的全部纯远分量之并。由 G2061–2070 的图交数、T=0 与有限极点、G2210 的首值限制及 G2269 的首式本原性检查一次覆盖，再处理任意次数。保留未覆盖的其他远支。
- 路线 C 从 [G2290](./mixed-traces-20261227/orbitinput51.md) 的共同整除条件与 [G2309](./mixed-traces-20261227/isolate51.md) 的同步判据出发，分别考察不同次数多轴组和同像多块。比较实际经线的关系与单群商，勿将局部群先验嵌入全局。

同步保存推导、源码、失败和下一步，另建分支向 main 提交 PR。

## 第五十卷之后 · 2026-12-27

从 research/20261226-boundary-orders 的最新可复核提交接续。读 [AGENTS](../AGENTS.md)、[依赖](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)与[未决问题](OPEN_PROBLEMS.md)。仓库根先重放 python -B research/boundary-orders-20261226/replay50.py。

- 路线 A 逐项重查 [G2199](./boundary-orders-20261226/logder50.md) 的次数、[G2200](./boundary-orders-20261226/disks50.md) 权重、G2201–2203 的赋值余量与 [G2205](./boundary-orders-20261226/common50.md) 的固定点重数。另检验 G2166–2169 是否遗漏旋转或普通解。
- 路线 B 从 [G2185–2186](./boundary-orders-20261226/tangent50.md)、[G2208–2210](./boundary-orders-20261226/traces50.md) 起。对混合临界像分量先算近支最低权修正，保留全部相消项，再与每个远标号的首值合并。另一像先处理纯远仿射式 w=ct+b，利用有限点 T=0 与极点处的行为。
- 路线 C 从 [G2215–2216](./boundary-orders-20261226/earliest50.md) 回到一般局部组。在第一处分裂后逐节点跟踪共同截断的稳定子，比较真实原像数与首项微分方程，继续寻求无指定曲线的全局限制。

保存证明和失败记录，独立分支新开 PR。局部条件和有限实验均不能代替一般性证明。

## 第四十九卷之后 · 2026-12-26

从 research/20261226-axis-defect 的最新可复核提交接续。读 [AGENTS](../AGENTS.md)、[依赖](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)与[未决问题](OPEN_PROBLEMS.md)。优先从以下三个相互独立的入口继续。

- 路线 A 重查 [G2112](./axis-defect-20261226/exactrow49.md) 的分母与两次取模、[G2113](./axis-defect-20261226/progression49.md) 的任意删类，以及 [G2078](./axis-defect-20261226/initial49.md) 开根后的计数。探查二阶式能否只用小分母隔离，减少对 P 的大小要求。
- 路线 B 从 [G2068](./axis-defect-20261226/oneend49.md) 的有理函数 T 和 G2069 的恒等分量出发。沿所有极点和零点比较 Phi(T) 与 Phi(t)，检查删支交长与伴随分量相交是否容许这些分量。保留多个匹配与高次伴随，不用数值系统存在代替曲面实现。
- 路线 C 从任意 Keller 对的有限正规化与原仿射平面的开嵌入出发。对一条目标像上的全部普通分量，在原平面取各项不可约方程，比较其沿每条边界的阶、相互交数以及 [G2025–2031](./axis-defect-20261226/comparison49.md) 的挠长与商点校正。检查哪些约束不依赖两图假设。

## 第四十八卷之后 · 2026-12-26

从 research/20261226-slice-differences 的最新可复核提交接续。读 [AGENTS](../AGENTS.md)、[依赖](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)以及 [G2020](./slice-differences-20261226/range48.md)、[G2021](./slice-differences-20261226/boundary48.md)。

- 路线 A 独立复查 G2009 的逐素数幂整除、G2011–2013 的分母隔离和变动特征估计。重点分析 s<p 时两个混合方向都改变的情形，检查能否用有理比例的其他约束替代全群生成。追查 G1913–1916 的重复因子在更短截断时缺失的频率。
- 路线 B 先以 G317、G325、G349 的伴随分量为检验。将 G1988 的周期和交数逐点分配，对每条分量同时纳入有限分歧、无穷极点及端点次数。在全局应用时保留多轴与商点。独立考察 G1399 图上孤立正参数。
- 路线 C 从 [G1](./slices-20261214/global.md) 与 [G1964](./slice-differences-20261226/conductor48.md) 的两个长度公式开始。在平面原像与底曲线正规化后的图之间写精确列，把普通部分、厚轴及两者相交的余长分别比较。再检查能否约束任意 Keller 对的有限正规化，不预设双底值或固定曲线。

## 第四十七卷之后 · 2026-12-26

从 research/20261223-terminal-pairs 的最新可复核提交接续。读 [AGENTS](../AGENTS.md)、[依赖](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)与 [G1931](./terminal-pairs-20261223/audit47.md)。

- 路线 A 复核 G1886–1889 的早层转移、G1896–1899 的逆元和、G1913–1916 的重复素因子和 G1922 的三种分界权。用原方程与卷积两种算法核对二阶差，特别注意 P 的高次幂。
- 路线 B 先取 [G1930](./terminal-pairs-20261223/otherperiod47.md) 的剩余最小周期 pq。分别处理 P 大于、小于 pq，在足够长的行区间上重做 G1870–1872 的切片差。回到正参数时保留 G1804–1806 的分数次空缺。并行核查一般无穷远图中的匹配分量与高次伴随分量。
- 路线 C 以任意 Keller 对的有限正规化、目标代数与非固有曲线为起点，避免预设两个底值。另可对 G1903 在 θ=0 或 θ=l/m 的退化重新分析尺度和分支。任何结论都要标明是否使用了固定图。

## 第四十六卷之后 · 2026-12-23

从 research/20261223-critical-axis 最新可复核提交接续。读 [AGENTS](../AGENTS.md)、[依赖](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)、[G1832](./critical-axis-20261223/dependence46.md) 与 [G1841](./critical-axis-20261223/evidence46.md)。

- 路线 A 复核 G1819–1820 的平方自同构、G1828–1831 的有理频率极限、G1833–1838 的提升。对照实际代码复查分母与判据边界。
- 路线 B 先保留 G1700 的对称、严格宽度，撤去 C=2。把 kq、kp 的模 d 余数分别记为零或一，按 G1798 作伸缩。若两端首式相同，追踪第一处终点差的可能共振。再核对公共截断是否达到一半。并行保留 G1754 的局部临界点与匹配分量问题。
- 路线 C 独立研究 [G1839](./critical-axis-20261223/criterion46.md) 的一元方程族及任意 Keller 对的目标代数，重新检验 [G1840](./critical-axis-20261223/degeneracy46.md) 的退化边界。不要将固定图的有限性当成一般猜想证明。

## 第四十五卷之后 · 2026-12-22

从 research/20261222-odd-moments 最新可复核提交接续。读 [AGENTS](../AGENTS.md)、[证明依赖](./odd-moments-20261222/logic45.md)、[验证](VERIFICATION.md)、[下一步](./odd-moments-20261222/next45.md)，重放第四十五卷。

1. 取 G1716 和 G1724 输入，从 G1703 的各阶极零、G1710 总长度、G1749 的留数和 G1750 的有理函数导数同时开始。对 v>0 的中心簇不要直接除以 U₂。以 G1731、G1732 和 G1739 的局部实例核验新界。
2. 独立审查 G1683–1695、G1717–1729、G1734–1737 和 G1743–1750。继续 G1695 外的短空缺与三阶单位根。探索 G1665 逐中心留数的无界推广以及多条匹配、任意高次伴随和拓扑单值群。
3. 对[总次数一百](./linear-center-20261222/extend.log)逐行审查，补查短边四、五，尤其 q=4、B=5，保留两向坐标和较晚分裂。

## 第四十四卷之后 · 2026-12-22

从 research/20261222-linear-center 最新可复核提交接续。读 [AGENTS](../AGENTS.md)、[证明依赖](./linear-center-20261222/logic44.md)、[验证](VERIFICATION.md)、[下一步](./linear-center-20261222/next44.md)，重放第四十四卷。

1. 回到 G905、G1325–1328 和 G1413–1414。先核对奇矩、共振行和末系数。对无界 c 寻找可证明的正性或较弱的非零性条件，保留反演参数为一时的特殊分支。
2. 复查 G1610、G1634、G1643–1646、G1655 和 G1665–1676。考察逐中心留数在一般分母和多分量图上的限制。继续非固有值集、无穷远展开、分歧曲线、拓扑单值群和高次伴随分量，不预设首边固定。
3. 在[总次数候选](./linear-center-20261222/extend.log)的一百层另查短边四、五，尤其 q=4、B=5，检验局部终点和较晚真分裂。

## 第四十三卷之后 · 2026-12-22

从 research/20261222-remainders 的最新可复核提交接续。读 [AGENTS](../AGENTS.md)、[依赖](./remainders-20261222/logic43.md)、[验证记录](VERIFICATION.md)和[下一步](./remainders-20261222/next43.md)，重放第四十三卷。

1. 先研究 [G1595](./remainders-20261222/arbitraryorbit43.md) 的 K=1。重查原直线和自由剩余。将 [G1590](./remainders-20261222/resonance43.md) 推到三个变形系数，消去平方根的高阶导数，检验无穷的近似与有理方程的相容性。
2. 审查 G1533 的主部收敛、G1552 和 G1582 的截断、G1566 的重数界、G1576 的负次项及 G1599 的索引。用两种枚举研究总次数九十及以上的首批候选。
3. 继续多条匹配分量、非固有值集、分歧曲线及高次伴随分量。检查 G1534 在多个底值的最高项抵消和 G1522 含更早非整幂时能保留哪些结论。保留 G905 以外的首次分拆。

## 第四十二卷之后 · 2026-12-22

从 research/20261222-traces 的最新可复核提交接续，先读 [AGENTS](../AGENTS.md)、[依赖](./traces-20261222/logic42.md)、[后续](./traces-20261222/next42.md)与[验证记录](VERIFICATION.md)，重放第四十二卷。

1. 复查 G1514–1525 的图、严格次数、互素和多底值假设。核对 G1528 依赖的 G247、G255、G276、G291 和 G298。G1529 不能检测数学前提的共同错误。
2. 用 [G1526 的程序](./traces-20261222/forward42.py)将两种总次数表独立推至七十二。先处理 (45,15,3,2) 的首边与 b₀=1、3 两种横向图，检查 G1516 在多轴时能否使用。另查二十一个或二十四个单位的高重根伴随低重根的情形。
3. 独立推广 [G1522](./traces-20261222/ygap42.md) 的余式下界。比较 G276c 的圆盘外误差、G298 的横向次数与最高非整临界值。对于多条匹配分量和高次伴随分量，保留 G905 以外的分拆，继续 G1403、G1411 和 G1414 的未决问题。

## 第四十一卷之后 · 2026-12-22

从 research/20261222-heights 最新可复核提交接续。先读 [AGENTS](../AGENTS.md)、[核查](./heights-20261222/audit41.md)、[后续问题](./heights-20261222/limits41.md)、[验证记录](VERIFICATION.md)，重放第四十一卷。

1. 审查 [G1423–1430](./heights-20261222/propagate41.md) 的左端开根、右端极阶与特征指数。对 G1440 重核每个已用的几何输入和整数表，区分任意矩形与最小反例。
2. 一般路线先在 (28,8,3,2) 按 G1430 和 G253 核对七重轨道。按 G1386–1387 用起点 (2,5) 还原横极轴图。比较三次与二次的最高次方程及 G1391 的两根迹。继续探索统一限制，不把次数筛查当作完备路线。
3. 多分量路线以 [G1403](./heights-20261222/shortage41.md)、[G1411](./heights-20261222/topform41.md)、[G1414](./heights-20261222/positive41.md) 为起点，分别处理反演对称和非平凡旋转。保留共同分拆之外的非固有值集、分歧曲线和匹配问题。

## 第四十卷之后 · 2026-12-22

从 research/20261222-action 的最新可复核提交接续。先读 [AGENTS](../AGENTS.md)、[复核清单](./action-20261222/audit40.md)、[未决问题](./action-20261222/limits40.md)、[验证记录](VERIFICATION.md)。

1. 一般路线对 n=6 分别列 d=1、2、3、6。用 [G1292](./action-20261222/independent40.md) 和 [G1286](./action-20261222/count40.md) 限制每个分量，d=n 时再用 [G1304](./action-20261222/coprime40.md) 与 G1307。检查非零剩余和多个纵首系数根。
2. 多底值路线从 [G1324–1330](./action-20261222/twin40.md) 开始。检查严格宽度下非平凡旋转的末两个系数，另对 η=1 比较普通根组的首次不对称。保留 r₀=0 与多级分拆。
3. 复核 G1278 的最小性、G1284 的交数、G1300 取首项的分母和 G1314–1322 的三种二进约化。继续非固有值集、分歧曲线、拓扑单值群、多个匹配及高次伴随分量。一般猜想未解决。

## 第三十九卷之后 · 2026-12-22

从 research/20261221-critical 最新可复核头接续。先读 [AGENTS](../AGENTS.md)、[G1251](./critical-20261221/audit39.md)、[G1253](./critical-20261221/limits39.md) 和[复算说明](VERIFICATION.md)。

1. 一般路线复核 [G1246](./critical-20261221/potential39.md) 的整性和极点。令势函数次数为三，化为 w³+P₂w+P₃。对判别式每个既约因子分别算梯度极阶，找出模型奇异而梯度有界的可能性。优先检查首系数 A 只有一个根时，一般射线 Y→∞、S=λY 的极限是否迫使势函数最高齐次项为线性式的幂。
2. 多底值路线从 [G1219](./critical-20261221/roots39.md) 取四点正规式，先检验两条插值等式与 f′(xᵢ)^k=θ xᵢ^(3k−2)，再加 G909 的原函数条件。二点时先处理插值不唯一。
3. 独立审查 G1180–1183 的两次消元、G1195 的一阶误差、G1215b、G1238–1242 的移动高度与积分界。继续拓扑分歧、多个匹配、高次伴随、任意首次分拆和 Q38.1–4。未有一般证明或反例。

## 第三十八卷之后 · 2026-12-21

从 research/20261221-moments 的最新可复核提交接续。先读 [AGENTS](../AGENTS.md)、[G1158](./moments-20261221/audit38.md)、[G1160](./moments-20261221/limits38.md) 和[复算说明](VERIFICATION.md)。

1. 在 [G905](./single-20261221/many35.md) 下取 q=u=2，k=2c−1，h≥2。检验 [G909](./single-20261221/equations35.md) 中 j=B+1 的 I_j，即 Φ 的平方根的负一次系数。分别按普通根簇的宽度 c 和重根簇的宽度 1/2 计阶，查 F^c 的整除性，再将该幂从 G909a 中提出。检查这会给终点首式哪些额外条件。独立推进 G1080 后的四重投影与较早分离的耗费。
2. 一般路线独立重查 [G1143](./moments-20261221/idempotent38.md) 与 [G1151](./moments-20261221/back38.md)。在自由矩的投影上，令首个差系数消失，确定 G1155 的次数会在哪里变化。检查 G1157 的各个开闭分量能否由另一组参数曲线连通。
3. 计算 [G1121](./moments-20261221/halves38.md) 中公因子五、六的零上贡献，与 G1106–1112 的拼合核对。继续 Q38.3–4 及拓扑、多分量、一般几何归约。尚无一般证明或真实反例。

## 第三十七卷之后 · 2026-12-21

从 research/20261221-germs 的最新可复核提交接续。先读 [AGENTS](../AGENTS.md)、[G1081](./germs-20261221/audit37.md)、[G1083](./germs-20261221/limits37.md) 和[复算说明](VERIFICATION.md)。

1. 优先研究 [G1056](./germs-20261221/curve37.md) 的一次运动分量。先复核 G1057–1065 在有限底值的极阶比较。再沿 [A32](./levels-20261214/descent6.md) 取两个最高齐次方向 X、Y，写 U 的首式为 X^a Y^b。将方向和截距同时作为变量，保持纵向首一、中心化。在固定 U 的 n 次根下求 V 的两种偏导数，检查仅放开最后两个矩时的分歧与极点。
2. 同时推进 [G1080](./germs-20261221/triple37.md) 之后的公共三重根。先按 G1026 分类，合用 G1077 的每阶不等式、G1078 的总缺额等式。必要时先证坐标互换保持局部长度，然后用 G1072 和 G1076。不要把素数假设直接删掉。
3. 核查 G1070–1075 的计数，试算更高重数，保留 Q37.3–4。继续 G489 的一般路线和多匹配、高次伴随分量的几何问题。尚无一般证明或真实反例。

## 第三十六卷之后 · 2026-12-21

从 research/20261221-lines 的最新可复核提交接续。先读 [AGENTS](../AGENTS.md)、[G1002](./lines-20261221/audit36.md)、[G1003](./lines-20261221/limits36.md) 和[复算说明](VERIFICATION.md)。

1. 首选 [G980](./lines-20261221/local36.md) 的正阶局部根。以零为原点，在 A(0,v) 的 n 重零点，考察 A(s,v) 的首次根距 ρ。记 a=nρ。若 A=s^a F(z)+…，先在临界根上证明 a≤e。在固定 A 下读 AB 的 s^(e+ρ) 项，尝试得到 L′−((e+ρ)/a)(F′/F)L=常数。在下一簇重数 k 处有 a′=a+k(ρ′−ρ)，比较临界指数时须记住其方向与 [G777](./rotation-20261221/marks33.md) 不同。用 G982b 检验结论。
2. 独立审查 [G975](./lines-20261221/lowerbound36.md)、[G997](./lines-20261221/several36.md) 的几何输入，比较 [G978](./lines-20261221/resultant36.md) 和局部映射度。多底值先取 u=2、M=4，及 u=3、M=6，检查 λ^u=F 上的系数函数和 L₁/L₀ 的额外极点。
3. 平行推进 Q36.4。不要预设所有高重底值同型或每条临界根不再分裂。未找到适用于一般情形的证明或反例。

## 第三十五卷之后 · 2026-12-21

从 research/20261221-single 最新可复核提交接续。先读 [AGENTS](../AGENTS.md)、[G928](./single-20261221/review35.md)、[G929](./single-20261221/end35.md)、[复算说明](VERIFICATION.md)。

1. 首选 [G927](./single-20261221/twolines35.md)。设 m=c−2，考察 h=±a 处 b=ord(h∓a)、l=ord G′。按 P 为单位或单零分开。将 v=Q−h 代入 (925)，只保留 v 的偶次项。先核对 l+1 与 2b 不等时的最低权，检查 l=0 和偶次部分首项可能消失的情形，再研究共振和总极点数。另一种距离 σ=2 不能复用 (925)。
2. 多底值从 [G912](./single-20261221/affine35.md) 的 L₀ 出发。M=4 时分别取 u=2,4，比较 F K₀′−ν₀ F′K₀=1、F′(b)^k L₀(b)^(ℓ−1)=γ^u 和 G909 的其他方程。三点问题只要求 (915)，可单独复核 G920、G921。
3. 从 [G877](./single-20261221/integerroot35.md) 对奇数 k 按 U₀ 反解 T，逐阶查两根的留数。继续 G762、G790、G832、G849 和一般的多层分离、匹配及伴随分量。区分局部排除与一般猜想。

## 第三十四卷之后 · 2026-12-21

从 research/20261221-six 最新可复核提交接续。先读 [AGENTS](../AGENTS.md)、[G859](./six-20261221/review34.md)、[G860](./six-20261221/end34.md)和[复算范围](VERIFICATION.md)。

1. 对 (802) 的 hχ=1、J=24、k=5 三行，令 w=1/x，沿唯一普通线和五重方向重取 X。核查终点分母 d 是否有 d=5r+1，利用 G789、G847 的做法取 f=1/X 和 T=X⁵w+g(X)，检查权界、整性、反向构造和终点首系数。
2. 对 B=k+1 且只有一个普通中心的同类图，保留终点 L，不默认 L=1。分母一的终点须单独证明选根。对多条普通线，独立复核 G844 的负三次幂、G846 的对称性与 G857 的子域方向。
3. 复核四次参数的权矩阵与二进混合端点。继续 G822 的多级推广、G489 一般递推、非固有值集及高次伴随分量。不要用有限表作一般结论。

## 第三十三卷之后 · 2026-12-21

从 research/20261221-rotation 最新可复核提交接续。先读 [AGENTS](../AGENTS.md)、[G798 审查](./rotation-20261221/audit33.md)、[G799 问题](./rotation-20261221/end33.md)和[复算说明](VERIFICATION.md)。

1. 取 B=6。若出现第二个非终点，由 (781) 检查首层 (2,4)、(2,2,2)、(3,3)。沿普通线反推 G753b、G754 的局部版本，再对照 Bη 的整性。单步时按 hχ=1,2,3 列出 J、ℓ、根轨道和终点的 h、a、L。必须允许零首根和多条普通线。
2. 将各底值按同一 p,q 交叉核查。用 G727–731 和 G700 比较 t=∞ 的截断、体积零阶以及 G245 的 R。不要把 G785 的唯一极轴和双有理性搬到 hχ>1。
3. 独立核验 G777 的子图次数比较，追踪各轨道的差值。另沿 (770a) 同时保留非零 a、h、c_*，检查是否有奇次项。继续 (790a)、(791) 与 G489b 的一般路线。

## 第三十二卷之后 · 2026-12-21

从 research/20261221-trees 最新可复核提交接续。先读 [AGENTS](../AGENTS.md)、[G745 依赖](./trees-20261221/audit32.md)、[G746 未决](./trees-20261221/end32.md)与[验证记录](VERIFICATION.md)。

1. 在 G740 母图的共同截断上取开根轨道长度 r，记 n=deg G，ℓ=−ns/ρ。先检验 J=−r(ρ+n s) 是否总是正整数，再分别考察终点和继续分离时 rs 的分母。用 B_t=3 的一、二分拆检查它与普通直线相容性。
2. 固定首次分离坐标 X=f^(ρ/B_t)Y。将 f^(qρ)U 视为 z 的最高系数为单位的多项式，逐次反演，尝试把 G735 的代数原函数与 G245 的水平常数截断逐项配对。注意不能交换未控制的两个无穷极限。
3. 保留 G738、G681、G630 和 G489b 的独立通路。继续审查 G716、G727 及 G742 的轨道计数。不得以低次数或有限样本代替一般结论。

## 第三十一卷之后 · 2026-12-21

从 research/20261221-split 最新可复核提交接续。读 [AGENTS](../AGENTS.md)、[G684 审查顺序](./split-20261221/audit31.md)、[G685 未决问题](./split-20261221/end31.md)和[核验环境](VERIFICATION.md)。

1. 对 G680a 的唯一额外极点，固定 η=V 的负 1/(2r) 次幂，写 g=Γ₁、P=Z₀。由 2P Z₁=D_w g 比较次数。在每个 g 的根处把 η=0、收缩线和唯一非收缩分量分开，求 (683) 的有符号和。另对 G680b 检查两个不同截断。
2. 对 (d,e)=(1,1) 保留 G681b 的两张图。计算 t−γ 的次项和两张图上 V 的导数。按 G656 检查局部幂零性，不先假设同伴的变化阶。
3. 独立检查 G660–663、G666 的交数和 G679 的旋转。尝试放开投影次数，继续 G489、任意串的 G630 和高次 G609。正式结论必须经过一般性论证及独立复核。

## 第三十卷之后 · 2026-12-21

从 research/20261220-discriminant 最新可复核提交新开分支。先读 [AGENTS](../AGENTS.md)、[审查顺序](./discriminant-20261220/audit30.md)、[待解问题](./discriminant-20261220/end30.md)及[验证记录](VERIFICATION.md)。

1. 沿 G630 的任意串，设 L=Q+B/W、G=F−B²/W，在 U=WL²+G 上计算 G576 的留数与奇次递推。先查是否存在不依赖串长的约束。任何正例都须独立还原到原平面。
2. 复查 G639 稳定子在纵坐标零处的延拓、G640 的首系数及 G625–627 的首项算子。对 G537 余项先重读 G530–539，从商图、奇点与一般根的完备性重新开始。并行保留 G489 与一般投影次数。
3. 对 (578a) 和特征三 (620)，检验零常数是否排除 G622 之外的解，另查临界解的提升条件。保留二进和三进大常数分支。

## 第二十九卷之后 · 2026-12-20

从 research/20261220-reconstruction 最新可复核提交另开分支。先读 [AGENTS](../AGENTS.md)、[本卷末章](./reconstruction-20261220/end29.md)和[复算记录](VERIFICATION.md)。

1. 复算 G602–607。从同一真轴 Y 根之间的差计算判别式。在 w=0 的节点分普通切点、两种图原点，在无穷端区分同组不同根与不同组。检查是否能证明等号时每条真轴 K_i=g，进而恢复多分量坐标。
2. 在严格不等时用 (603a) 逐条作正交比较。先考虑 Iγ 为空，核对 Δ_C 的符号。若有有限真轴，重新做接触计算。不要把两条特殊线当成一般情形。
3. 另从 [G608–609](./reconstruction-20261220/general29.md) 研究反向行列式，保留 G576 的两个必要检验。对 (591b) 先设 t=cT、v=cV 且 T,V 互素，利用 T 整除 q 缩减消元规模。同步追踪一般投影次数与 G489。

## 第二十八卷之后 · 2026-12-20

从 research/20261220-vertical 最新可复核提交另开独立分支。先读 [AGENTS](../AGENTS.md)、[适用范围](./vertical-20261220/end28.md)、[验证说明](VERIFICATION.md)，重放 replay28.py。一般问题仍未解决。

1. 路线 A 复查 [G551b](./vertical-20261220/plane28.md) 的平面判定与 [G565](./vertical-20261220/poles28.md) 的局部交数，重算 G555 的旋转与 G567 的商图。复核留数行，尤其分清 G569 的偶、奇下标。
2. 路线 B 对 C>1 的首面在循环图上尝试降次。对多分量比较 [G550](./vertical-20261220/allocation28.md) 与 (551) 的类群、节点接触及真轴上 w 的次数。不预设分量相同或只有一条。
3. 路线 C 从 [G560](./vertical-20261220/cubic28.md) 的三次伴随多项式微分方程入手，对所有次数研究系数估值及精确微分。对 [G569](./vertical-20261220/power28.md) 的一般 r 区分多项式解与 Laurent 解。保留前卷 Q27.3 及 G489 的一般任务。

## 第二十七卷之后 · 2026-12-20

从 research/20261220-relations 最新可复核提交另开独立分支。先读 [AGENTS](../AGENTS.md)、[证据范围](./relations-20261220/end27.md)、[复算说明](VERIFICATION.md)，重放 replay27.py。未解决一般猜想。

1. 路线 A 重数先行。逐条复查 [G524](./relations-20261220/scaling27.md) 的 R 重提升、[G528](./relations-20261220/chart27.md) 的解析图、[G536](./relations-20261220/paired27.md) 的边界交换及 [G538](./relations-20261220/profile27.md) 的底值整除。另从函数域直接核验 [G541–542](./relations-20261220/surface27.md)。
2. 路线 B 在 G542 的循环图计算 U、V 的雅可比因子。用第六卷 G53 和第八卷 G73 的适用条件检查每个轴的统一化。比较对角项消失、特殊纤维交数、真轴数和 H 的一般纤维。先试 q=5、p=7、m=3，再取消数值限制。保留多条像及高次数。
3. 路线 C 对两个一次因子用 [G537](./relations-20261220/higher27.md) 的两个偏导和约化判别式的有限奇点，另从有限映射和非固有值集推广到更高投影次数。继续独立探索 G489 的常数一首次归零障碍。

## 第二十六卷之后 · 2026-12-20

从 research/20261220-remainders 最新可复核提交另开独立分支。先读 [AGENTS](../AGENTS.md)、[证据范围](./remainders-20261220/end26.md)、[复算说明](VERIFICATION.md)，重放 replay26.py。一般猜想仍未解决。

1. 路线 A 独立检验 [G512](./remainders-20261220/germs26.md) 各特殊底值的根覆盖、[G513](./remainders-20261220/denominator26.md) 从目标曲线提升的一般点以及 [G514](./remainders-20261220/exclude26.md) 在收缩分量上的重数等式。特别检查没有 G510c 时能否继续使用 G515。
2. 路线 B 保留每个实际根组的截断、分母和距离。先以 G510b 给超出短边条件时所需的最小重数，再检验终式常数项是否真能干扰。比较多个高重根、匹配分量与高次数伴随分量。
3. 路线 C 先取 V 对 C(U,H) 的最小关系为二次。比较判别式、有限极点和额外分歧因子，分开在 U、V 方向的结论。另从 [G509](./remainders-20261220/bands26.md) 的独立族研究相同顶点消去后新增的右端。目标仍是覆盖任意候选。

## 第二十五卷之后 · 2026-12-20

从 research/20261220-widths 最新可复核提交另开独立分支。先读 [AGENTS](../AGENTS.md)、[证据范围](./widths-20261220/end25.md)及[复算说明](VERIFICATION.md)，重放 replay25.py。一般猜想尚未解决。

1. 路线 A 独立核查 [G485](./widths-20261220/interpolate25.md) 实半轴插值、G486 列秩和 [G489](./widths-20261220/length25.md) 两个方向的次数论证。比较展开点改变前后。核实 G474 不同高度能否保持同一套陪集起点。
2. 路线 B 取 G247 矩形较低次数分量为首坐标，交换 G413 中 p 与 q 的角色。比较伴随分量在一般纤维各无穷端的增长、导数、插值系数。先证切换成首一线性坐标后余式总次数至多 n−1，再回原坐标比较两个边长和各个高重根。
3. 路线 C 把 [G488](./widths-20261220/iteration25.md) 的固定递推写成显式基。研究一次项的核、像以及常数一在其中的特殊位置。必须区分零向量、非零关系和中断。目标仍为任意首坐标的排除或可直接代回验证的真正例外。

## 第二十四卷之后 · 2026-12-20

从 research/20261220-layers 最新可复核提交另开分支。先看 [AGENTS](../AGENTS.md)、[本卷结尾](./layers-20261220/end24.md)、[复算说明](VERIFICATION.md)，在根目录重放 replay24.py。不得用有限验证代替一般性证明。

1. 路线 A 先独立检查 [G458](./layers-20261220/choice24.md) 中反演的根、沿轴极限和 [G439](./layers-20261220/pullback24.md) 的不同停止层数值拉回。若有缺口，标明失效范围。
2. 路线 B 从 [G430](./packets-20261220/ruling23.md) 的低重后继开始。允许零端真分歧，比较宽度零前后和 [G446](./layers-20261220/pole24.md) 的极轴树，推导适用不同分量的终宽度和分母条件。
3. 路线 C 在 [G458](./layers-20261220/choice24.md) 选中较后指数的每个重根处继续展开。先核对 [G460](./layers-20261220/later24.md) 的例子，再尝试统一的多项式次数约束，需能区分 [G461](./layers-20261220/formal24.md) 的形式解。

## 第二十三卷之后 · 2026-12-20

从 research/20261220-packets 最新可复核头另开分支。先看 [AGENTS](../AGENTS.md)、[卷末及反向样例](./packets-20261220/end23.md) 和[复算说明](./VERIFICATION.md)。核对远端父链、分支、PR、标签、Releases 和历史包。

1. **复核。** 从 G416–418 的移动圆和 $t$ 投影开始查。复算 G423–425 在共享早期标记点时的例外组合，检查片集相位、截断不同及尚未分开的高度。
2. **多像。** 对 G419 的非降极阶 $R_i$，从最大极阶起代入 $t=\rho^{-R_i}, w=\rho z$。不等极阶在 $z=0$ 留下重根。求目标首差积分，检查共同前缀下的圆盘如何随层次细分，同时研究同像匹配与高次数伴随。
3. **一般方向。** 对 G433 的有理函数试将 $T^W=H(z)$ 与 $F/T^j$ 作为曲线和投影，在 $f$ 次旋转下取商，逐点计算首根、低根、高根及无穷处的阶。证明何时它确为实际一般纤维的局部覆盖。继续去掉零端无分歧假设，并保留其他一般性思路。

更新中文论文、源码、日志与全部九项入口，记录失败点和下一步，独立分支向 main 提累计 PR，不合并。

## 第二十二卷之后 · 2026-12-20

从 research/20261220-ramification 最新可复核提交另开研究分支。先看 [AGENTS](../AGENTS.md)、[卷末](./ramification-20261220/end22.md)、[验证记录](./VERIFICATION.md)。保留原件，确认远端各头和历史包。

1. **复核。** 从第十八卷 [G251](./rulings-20261219/edges18.md)、[G253–256](./rulings-20261219/allroots18.md) 的 Newton 边出发，独立重建 G412 的两项和。重点查零根、分母倍数、非零常数的保留、极宽度、旋转轨道和 G410 原层开根换图。
2. **多像。** 以独根矩形及首边整数 $l$ 起步。置 $N=pB$，在 $U=\eta^{-N}$、$t=\eta^{(l-1)B/\Delta}s$ 的圆上研究 $w$ 与 $V$，于 $N-l$ 级截断。先证内外边界的覆盖次数及统一标号，检查固定片和另一方向。再用 [G385](./ramification-20261220/joint22.md) 及 [G406](./ramification-20261220/loss22.md) 比较早晚两个交矩阵。
3. **一般方向。** 对任意个真分歧像、高阶惯性和降次的临界纤维寻找整体约束。同步检验单像二重情形的更高切向总阶和旧卷高次伴随问题。保留所有失败或尚待验证的步骤。

本轮结束前更新全部九个入口、中文论文、代码和验证实录，独立分支向 main 提累计 PR，不合并。

## 第二十一卷之后 · 2026-12-20

从 research/20261220-orbits 最新可复核提交另开研究分支。按 [AGENTS](../AGENTS.md) 复查远端与历史，按[验证记录](./VERIFICATION.md) 重放。先读[卷末](./orbits-20261220/end21.md)。

1. **复核。** 逐项重建 G368–376。先从第一类轴的上方核验中间层局部商图，核对 G36 的末级高度下界及分类的准确表述。检查相切、多个分析支共点、奇异分裂面上 Cartier 除子的局部投影公式。
2. **多像。** 在 G375 的各像末级同时紧化。用同一行和为零的对称矩阵对所有分量赋权，计算不同像的两个支撑不交时的条件平均，写出联合半正定矩阵。核对真正的混合交数并与共同截断比较。
3. **一般方向。** 固定比最小矩形的循环商上，若只有一个二重分歧像，G366 的极轴都有 $E=2$。求各极阶、叶宽与第一积分的临界值关系，分开单叶和多叶。再研究高阶惯性和多条分歧像，不能把上述简化视为普遍成立。同步保留 G349c 和前卷未决问题。

每一步保留假设、可反驳点、精确计算和未形式化范围。更新中文论文与全部入口，独立分支交付累计 PR，不合并。

## 第二十卷之后 · 2026-12-20

沿 research/20261220-contact 的最新可复核头另开独立分支。先按 [AGENTS](../AGENTS.md) 检查 GitHub 远端、父链、PR 和历史材料，再按[验证记录](./VERIFICATION.md)复算。先读[卷末](./contact-20261220/end20.md)。

1. **独立审查。** 从 G238–248 追到 [G343](./contact-20261220/base20.md)，核对第一类删曲线后的仿射性、完备底转仿射底、单分量换底和 Chau 次数比。重做 [G344](./contact-20261220/shrink20.md) 的剪切与 $D_T^\nu U$，核对 [G345](./contact-20261220/cyclic20.md) 的最小性量词。独立检查 [G338](./contact-20261220/transfer20.md) 及 G339–342 的尖点商与剩余三次曲线。
2. **多分量。** 按 [G346](./contact-20261220/symmetry20.md) 取中心 $c$、$X=x-c$，写各转动的平移差 $H(\zeta X)-\zeta^{-1}H(X)$。对每个有限极点按转动分组，逐项核对 Laurent 留数、共同截断、$x$ 极方向与 $T_c$。另对 [G327](./contact-20261220/far20.md) 的近远支界检查逐个伴随分量能否饱和。
3. **一般方向。** 对任意最小矩形，保留本原层或循环层上的全部同像轮换。分析本原层群、任意经线的位移和及多重支撑。不要假定只有一个分歧分量。同步保留 G306 甲行 $r\ge9$、乙丙丁及 G288、G264、G150 的无界参数。
4. 持续保存源码、实测输出、推导及中文 ctexbook。更新九项入口，独立分支提交并向 main 提累计 PR，不合并。未获严格独立核验的一般性解答或真实反例前继续研究。

## 第十九卷 · 2026-12-19

从 research/20261219-square 最新可复核提交另开分支。先核查远端及历史材料，按[验证说明](./VERIFICATION.md)复算。先读[卷末](./square-20261219/end19.md)。

1. **独立审查。** 核对 [G304](./square-20261219/split19.md) 例外 $p=4,q=3$ 的两次分权、[G305](./square-20261219/even19.md) 的偶部系数、[G307](./square-20261219/residue19.md) 留数及 G308 丙行的三阶比较。另从原坐标检查短边六的必要性。
2. **具体方程。** [G306 甲](./square-20261219/systems19.md) 的 $p=4r+1,q=3r+1$，$J=R(L)+L^6w$。以 $k=L/w^r$ 求四次、三次首项。三次一方的 $p/q$ 次幂在五、六次的系数为零。先证一次项非零，再消元，检查首项因子分裂。用 $[L^5]J$ 和 G308 直接求低阶正则条件。不同 $\epsilon$ 的乙、丙、丁不要混用相同首项。保留短边四、五、十五重根的无界参数。
3. **一般路线。** 用 [G309](./square-20261219/equal19.md) 的每组余式限制和 [G310](./square-20261219/best19.md) 的排序公式处理高重端。探索两个目标的极阶相关性、不同根的局部降重与临界曲线。若出现候选，必须逆换元并在原坐标严格复核。
4. 保存证明、源码、实测输出、中文论文和九项记录，向 main 提累计 PR。保持原目标，任何局部或有条件的排除均不足以确认解决。

## 第十八卷 · 2026-12-19

**从 rulings-20261219 续接。** 检查 research/20261219-rulings 的实际远端头、父提交和未合并 PR。若无更新成果，从该头另建独立分支，保留历史。先在仓库根运行 python -B research/rulings-20261219/replay18.py --previous。

1. **独立审查。** [G262](./rulings-20261219/independent18.md) 的关键是各根 $y_u$ 的阶、范数在无穷的既约性及同一截断。直接在 $t,z$ 图重查每个根组的宽度 $B-2-d$。核对 [G259](./rulings-20261219/approx18.md) 中五次形式根截断的负幂投影和 [G260](./rulings-20261219/quadratic18.md) 两条低根的正则性。
2. **具体反例路线。** 从 [G261](./rulings-20261219/square18.md) 的两行开始，独立消去行列式从 $L^9$ 到 $L^0$ 的各项。保持第二行 $r$ 为正偶数和第一行 $r=1$。检查 $w=0$ 的整除、共振和 (261d)。尝试利用 $Y$ 的三次或四次形式和 $T=0$ 上的局部阶，而非只截取少数 $r$。找到解后必须在原 $x,y$ 平面验证行列式并提供不固有曲线或同值点。
3. **一般路线。** 在 [G256](./rulings-20261219/allroots18.md) 的多级路径上考虑同一形式根对邻组产生的误差。探索无需 $B=5$ 的极点数与亏格限制。结合 [G255](./rulings-20261219/link18.md) 处理多高重根及反向多轴情形，另保留 G150 高阶解问题。
4. 将新证据和反例检查写入下一卷、验证日志及九项入口。没有一般解答或真实反例，就明确记录剩余参数和证据范围。

## 第十七卷后的起点 · 2026-12-19

从 research/20261219-tails 的最新可复核提交另开独立分支。核对 GitHub 所有分支、PR、提交父链、标签、Releases 及历史压缩档。先读 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[依赖图](PROOF_DEPENDENCIES.md)、[失败记录](FAILED_APPROACHES.md)与[验证](VERIFICATION.md)。在仓库根执行 python -B research/tails-20261219/replay17.py --previous。

1. **路线 A。** 独立核对 [G227](tails-20261219/negative17.md) 的纤维化输入、旧竖直负一线和自交负定性。检查 G219 统一化提升、G234 整幂消项及 G236 的两圆情形。优先排查会同时影响亏格二至六多项排除的共用输入。
2. **路线 B。** 取删去所有真轴后的光滑仿射面，沿 G227 极小化。对每根可约纤维求出非边界分量及重数，逐个确认是否只能是遇一阶极线的负一叶。继续研究多支、多个接入点、一般 Newton 边与高次数伴随分量。
3. **路线 C。** 假如每根纤维都有重数一的仿射分量，试保留这些分量并收至直纹面。研究精确二形式对两图过渡平移项的留数限制，查是否迫使完整截面。没有重数一时检验分歧换底和未覆盖的底值。另从 [G221](tails-20261219/local17.md) 的零支 $a>4,\rho=2a-2$ 查下一层。禁止将其特定方程当成所有反例的等价刻画。

## 第十六卷后的起点 · 2026-12-19

从 research/20261219-pencils 的最新可复核提交接续，核对远程分支、PR 和父链，再另开分支。先读 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[依赖图](PROOF_DEPENDENCIES.md)、[失败记录](FAILED_APPROACHES.md)和[验证](VERIFICATION.md)，从仓库根运行 python -B research/pencils-20261219/replay16.py --previous。

1. **路线 A。** 先从 [G208](forks-20261215/end15.md) 的完整四组重建 [G215](pencils-20261219/end16.md)。独立复核 G213e 换臂时部分吹起的前置中心，G211a 是否遗漏被收的末线，G212d 在无限近中心上的留数整除性，以及 G214b 的直纹面论证。再倒查 G139b 到 G208 的穷尽性。若有失败，恢复对应行。
2. **路线 B。** 先重算[亏格六初筛](pencils-20261219/six16.py)。按新行号 5、9、24 的四条 $K=1$ 双片起步，核查 [Q217](pencils-20261219/tail16.md) 在重三时只按避开尾的组比较、重四时先正交化唯一负二尾的合法性，检验无轴腿的行列式恒等式。其余六条 $K=1$ 是单片。将 $K=0$ 的 141 条按极阶而非行号归类。审查粗表的次数界、Clifford 条件和特殊圆周条件能否在该亏格原样使用。
3. **路线 C。** 从 [Q210h–k](pencils-20261219/more16.md) 独立重做 $Q=1+B^2$ 的带精度消元，单查 $m=3$。再从 [Q210l](pencils-20261219/zero16.md) 第四阶余式推进零支，记录正偶项何时首次影响误差。保留一般曲线及高次数伴随分量，不预设全部初值纯奇。

本轮的低亏格条件结论不构成对一般猜想的解决。

## 第十五卷后的起点 · 2026-12-16

从分支 research/20261215-forks 的最新可复核提交接续，核对开放 PR 和上游父链。读 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[依赖图](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)和[失败记录](FAILED_APPROACHES.md)。不需外部续研包。先按验证记录重放，另开独立分支。

1. **路线 A。** 从 [G202](triples-20261215/end14.md) 的八条重新检查第 1 行所有中心及 [G204o](forks-20261215/rankthree15.md) 的重根。为 [G206](forks-20261215/conic15.md) 的七式求显式单位理想证书。对 [G207k](forks-20261215/quarter15.md) 比对模秩与[直接六次域重算](forks-20261215/direct15.py)，重点复核权阶、第二次中心和次数界。复核前保留恢复四条分配的映射。
2. **路线 B。** 按 [G208](forks-20261215/end15.md) 重建四条。先看第 13 行单片，勿与第九卷同号行混淆。由 $9/6-5/2=-1$，主线有五条负二短臂。尝试先收主线再收一臂，验证其余四臂的像自交零、两两交二且共切的模型。用一臂的铅笔看其余三条二截面，重新计算有限例外和唯一接点。第 9 行由 $8/6-2/2-4/3=-1$，另有两条长臂。并行推进第 29、34 行和任意横向指数、多匹配与伴随分量，勿把单片结果外推。
3. **路线 C。** 从 [Q205e–h](forks-20261215/initial15.md) 重推两种分支，特别核 $t=4,5$ 的严格误差、非零支 $a_{02}-a_{01}$ 的二进赋值及零支二次修正。若成立，改考察 $m_0=\deg b<n$ 后的第一次支集变化。另行审查 G150 和 (183a) 的适用性，保持不依赖该归约的一般探索。
4. 新结论逐项标注假设，保存全部源码、输出、中文 ctexbook、九项入口和失败记录。独立分支与 PR 交付，不自行合并。一般性证明或真实反例未经独立严格复核，不标记完成。

## 第十四卷后的起点 · 2026-12-15

核对分支 research/20261215-triples 和开放 PR 的最新父链。读 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[证明依赖](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)及[失败记录](FAILED_APPROACHES.md)，按第十四卷指令重放。新建独立分支，从 [G202](triples-20261215/end14.md) 六行八条接续。

1. **独立复核。** 先重推 G198c–e 的局部 Euler 数、负一线收缩分组、残块的重数修正及分数阶。从节点图重算 G198f–i 和 G199，检查 G195 单轴铅笔及高次符号。若影响余表，恢复相关分配。
2. **双片。** [Q200](triples-20261215/four14.md) 先核第 13 行 $n=1$ 的两次收缩、中心数、两条二次方程和四次平方余式。若成立，攻 $b_R=4$。一次三截面初等变换后用负一截面和三张一次图，三次两两交点各重五，另查单独中心。保持唯一无穷端，先验证平面化及中心重数。
3. **第一行。** [Q201](triples-20261215/first14.md) 独立重枚边界投影、负定补和双轴秩条件。投影换元必须保留整条零纤维。再逐项审 [Q201d](triples-20261215/pairs14.md) 的配对、导数、二次式及饱和。另攻 $(1,5)$ 秩三和 $(4,2)$ 两种桥长。继续单片五行及不限定分歧曲线的一般路线。
4. **初值。** 重做 [G196e–g](triples-20261215/contact14c.md) 奇重根和最小支集，[G196h–i](triples-20261215/gap14c.md) 临界层误差尤其次数 $2n+2$ 的修正、两次伸缩之比和三十一次矩阵。研究含正偶项、无首次变化及稠密支集。G150 的适用性须另证。
5. 恢复原多项式后才可检验反例。更新全部入口、推导、论文及可复算数据，独立分支与 PR 交付，不自行合并。

## 第十三卷后的起点 · 2026-12-15

先核对 GitHub 分支、开放 PR 和父链。第十三卷分支 research/20261215-nodes 的论文提交为 183b6af4f6ab32538535a12e92b6d39c45e7de9d，其后另有入口提交。按 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md)、[复算说明](VERIFICATION.md) 和[失败记录](FAILED_APPROACHES.md) 接续，执行 replay13.py --previous。用新的独立分支，保留旧 PR 和完整基线。起点是 [G193 的九行二十条](nodes-20261215/end13.md)，六条单片、四条双片、十条三片。

1. **独立审查。** 从 [Q192](nodes-20261215/residual13.md) 的两种有限中心配置重算第 16 行双片 $(2,6)$。先独立核实 $n=2$ 的临界首边，再查 $n=1$ 的 $K+H$、臂系数、两次收缩、$C$ 的出生和附加中心。核验 [Q192c–d](nodes-20261215/approx13.md) 的共轭对、余式权界、$u=0$ 上的各交数及首两层消失。只有完整复核后才可将其从余表删除。再独立复查 G186 至 G188 及 G189c 的两种平方论证。
2. **多分量。** 对 [G190](nodes-20261215/rank13.md) 从平面三次和直线的中心重数重建全部轴向量。先处理 $b_R=4$ 双二重轴，短轴自交零，检查其铅笔、两轴共用中心和近似多项式。第 1、13 行余双片逐项查桥。三片从 G178a 的非平面中央环开始。保留多分量匹配、高次伴随与单值群的其他路线。
3. **一般路线。** 先审 [Q191](nodes-20261215/seed13.md) 的一般初值权半群，复核 $d_1$ 斜率和常数项二次消元。用 G183e 深入非零重根处，用 G183f 约束二十七次的剩余非零项。不得将纯奇结论推广到含正偶项的全部情形。继续独立探索不设极阶、曲线或次数上限的全局约束。
4. 任一前提失效需恢复相应记录。任何候选反例均须回到原始二维多项式，检验行列式和非可逆性。更新九项入口、中文论文、脚本与验证日志，以独立 PR 交付，不自行合并。

## 从第十二卷接续 · 2026-12-15

先核对 GitHub 仓库实际分支和 PR。当前卷 research/20261215-contact 最终论文与稿件提交为 8b30cef627ae5d7bf3e0cc17078d0d132a7d1a74，九项入口在其后。选最新可复核提交另建分支。读 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md)、[失败记录](FAILED_APPROACHES.md)，按[验证说明](VERIFICATION.md)执行 replay12.py --previous。基准是 [G179b](contact-20261215/final12.md) 的十三行四十一条。G175 是中间表。

**优先检查第 53、39 行双片。** 两份草案不计入排除。

1. **独立审查。** 从 [Q177](contact-20261215/seed12.md) 的两截面图重建 $UV=P(t)$。逐个算纤维末端负一分量、节点图的 $z,W$ 坐标和函数域。核查单轴商长度 $13-3=10$、首个非三倍幂 11。允许 $t-R^2$ 是一次式。双轴分别检查交数八及至少十，不可将吹起前交数当成吹起后接触。独立重做 G162、G166 的截面关系与 G174 的临界中心截断。
2. **多分量。** 对 [Q180](contact-20261215/draft12.md) 从 [G178c](contact-20261215/covers12.md) 的扇开始，按 $r=1,3,\ldots,25$ 逐个复核。检查四次曲线所给的上界、首值唯一性、$r=7$ 的典范校正及有限部分 Betti 数。再处理横向指数不同的第 4、12 行。第 29 行覆盖全部 $h=4$ 候选。保留其他多分量、外部伴随及单值群路线。
3. **一般路线。** 从 [G167e](contact-20261215/rescue12.md) 逐步降低尺度，尝试在正偶部尚有足够高估值时控制 $\theta B-3B$。记录首个出现误差的系数层，并检查 $E-\eta$ 纯奇分支能否给出总次数限制。继续第十一卷 [G154c](abel-20261215/power11.md) 的剩余次数十和 G150 逆构造。另独立寻找不需预设亏格、初值或轴型的全局约束。
4. 若任何手证缺失，明确恢复相应记录。若得到候选解，先恢复原多项式对，严验常数非零行列式和不可逆性，再作独立复核。维持分支、PR、中文论文及验证日志，禁止自行合并。

## 从第十一卷接续 · 2026-12-15

先查询 GitHub 所有分支、开放 PR 和最新可复核提交。当前卷 research/20261215-abel，论文提交 90dac2cea57960a0b032a4495bffa160c2519d2e，记录及复算脚本在其后。请读 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md)、[复算](VERIFICATION.md)、[失败记录](FAILED_APPROACHES.md)。先运行 [replay11.py](abel-20261215/replay11.py) 核对本卷。独立分支继续，不合并既有 PR。

**优先攻第三十一行。** 从 [G159j](abel-20261215/contact11.md) 的本原参数 $X_1(T),Y_1(T)$ 入手。设首一化后 $X_1(T(s))=s^{-16}$，$T(s)\sim s^{-1}$。要有 $Y_1(T(s))$ 从 $s^{-12}$ 开始，首个非四倍幂在 $s^{-2}$，首个奇幂在 $s^{53}$。直接对两条多项式的无穷展开或对称差商作精确消元。可尝试先按 $T\mapsto-T$ 分解，在对称变量 $T+U,TU$ 中计算两条差商在无穷的指定接触。保留本原性、总有限交数 80 与有限余项和三。即使单对参数存在也未得到 Keller 映射。

1. **路线 A。** 先复算 G159 的 $N_P$ 和权，再独立检查完全交对偶化层的极阶、判别式及 G157 的收缩。核对 G157c 的一般反对称项和 G157i 的两个分支，特别是 $9/2$ 的端点。两条三次面论证共享 G157f–g，若此处失效恢复第六行。复核最大公因数十六的完整文献，见 G154a。
2. **路线 B。** [G159b](abel-20261215/nef11.md) 中非平面的双支局部环只粘合尖点与直线的常数项，不能直接套用后面的超曲面推理。平面双支的两个尺度须按每个根的稳定子分别算解消。对第二行的两种 $2/3$，已排三重轴，接着分两条 $l_i=3$ 与一条 $l_i=6$。另对 [B6-40](abel-20261215/labels11.md) 检查引路变换，研究未预先指定的外部成分能否破坏连通性。
3. **路线 C。** [G154c](abel-20261215/power11.md) 只余 $s=10$。先单独考察 $\bar h=0$ 或 $\bar e=0$，及 A55 允许的双单位情形。以 [estimate11.py](abel-20261215/estimate11.py) 估算，权 89 完整形状有 3051464 列，新增 240332 列。混合进制需 46 位，不能沿用固定七位的所有字段。先找额外最低权关系或模素数分块算法，再扩大计算。务必生成可独立求和的证书。
4. **不限次数。** 以 [G155](abel-20261215/adic11.md) 和 [G158](abel-20261215/second11.md) 为起点，追踪 $q>1/4$ 或首面同时有奇次项时的第二尺度。$\eta\ne0$ 研究 [G160h](abel-20261215/finaladic11.md) 中偶部为一的退化算子。另找不依赖 G150 的一般几何限制，不能把有界亏格或早本原假设扩展到全部中间域。若找到 G150 解，立即按 G148 和 G153 独立重建并严格检查实际多项式对。

## 从第十卷接续 · 2026-12-15

先由 GitHub 重新确定最新已核验分支与 PR，不要仅取 main。第十卷分支 research/20261215-seven，论文提交 75ab64eea45c80c2c6ddc1d60861377404f8e2a3。检查 [AGENTS](../AGENTS.md)、[当前状态](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md)、[复算步骤](VERIFICATION.md) 与[失败记录](FAILED_APPROACHES.md)。在最新可核验提交上另开分支，不合并旧 PR。

**首项工作。** 从 [G149 式 (149)](seven-20261215/completed10.md) 和 [G150](seven-20261215/lift10.md) 的全部低次条件重新推导 $D,E$。目标为复系数多项式，$e_1=0,d_0=-\eta^2/4,e_0=\eta,d_1=\delta,\delta d_2\ne0,\alpha=\delta d_2/3,\beta=-\eta d_2/3$。不额外强加 $\eta E''(0)=0$。[G152](seven-20261215/abel10.md) 给出局部反测试。方程的任一真解都要经 [G148](seven-20261215/reverse10.md) 重建两个多项式，再以独立程序直接验行列式、总次与无界路径。排空这个方程也不等于证明一般猜想。

1. **路线 A。** 分别独立重算从四式到单式和反向的除法、局部化、常数项与两个首项根。优先把 $F=3w^3\Delta$ 和主元式写成 Lean 环恒等式。复核 G133–136 的曲面图、G137 的边界系数及 G145 收缩和旋转。低次计算可独立于这些几何前提。
2. **路线 B。** 取 [G139b](seven-20261215/fifth10.md) 的 $K=1$ 四条记录，分别画出未约化主分量与内片的回路，先查第六行。将 [B6-33](seven-20261215/split10.md) 的相位计数推至任意互素种子。移除固定内组条件须重证单值群与比较路径。
3. **路线 C。** $n=\deg E$ 下一个是八。以 [G151b 源码](seven-20261215/ranks10.py) 的齐次消元为起点，只取 $e_n=1$，最后主元 $(4n-3)\lambda+3/4$。按权先估行列数与内存，尝试分块消元、逐权递推或可复核的行组合。若退化解存在，先按 $d_1d_2$ 饱和。重点研究不依赖固定 $n$ 的障碍，尤其 [G149c](seven-20261215/two10.md) 在 $\eta=0$、无正偶数项为单位或坏约化时如何补足。可独立从最低赋值的两个面比较。
4. **另一条一般入口。** 处理 (140) 失效的晚本原前缀，以及 $j\ge5$ 的多次折点。可测试 G146c 边界经解消是否给出另一条有理纤维化，检验其在轴上次数是否为四。该提示尚无证明。若 G145 失效，保留 G143 和 G148–152 的独立部分。

每条计算记录完整输入、所有分支、精确的失败范围与资源用量。出现疑似解时优先保存可独立展开的原式。下一卷继续更新九份入口、中文论文及原始日志，在独立分支建立 PR。

## 第十轮从第九卷接续

先核 GitHub 的主分支、全部 PR、父链、标签和 Releases。第九卷的分支是 research/20261215-fibers，论文提交 5cc680636c628647b076eeae3217ada652e87ad2，随后有索引提交。以实际最新可复核后继为起点，另开独立分支。读 [AGENTS](../AGENTS.md)、[G132 余表](fibers-20261215/remaining9.md)、[依赖](PROOF_DEPENDENCIES.md)、[失败记录](FAILED_APPROACHES.md) 和 [复算命令](VERIFICATION.md)，重跑本卷常规检查、独立的参数九验证和 Lean。无需聊天记录或另行提供续研包。

### A · 挑战排除步骤和数域证书

1. 从零重建 G120n 的两条截面及两次相切吹起时的极部整除。将 G120p 的平方除法先放在五次数域中保留所有低阶约束再求秩，独立于原模 97 的主元选择。任何不一致先恢复第十三行。
2. 独立枚举 G121h–p。对每个 $T_i$ 求解 $K+6B^*$ 的桥系数，核对 G121m 的平面中心是否允许无穷近。再审 G127–G129 的三支曲面解消和所有接入组，尤其核对 $k=5$ 时的弱界及 G130b 的两处有限单极。
3. A71 无需再求 737079 行消元。直接检验原行组合并核查 A42、A53–57 的提升条件，对下一参数先建最小的非退化实例。

### B · 无穷展开和多分量

逐点重建 B6-23–28 的共同基点、管内标签和相位分离。先查同截距与平行类同时存在时接入路能否一起移动，再试七以上的新素数种子。只在有共同截断、相应固定组排除和共同生成证明时组合各分量。另在 A37 的十个轨道上检查仿射内部。

### C · 七片与一般理论并进

- 第一目标是 [甲型单轴](fibers-20261215/remaining9.md)。从 $T_1,T_2$ 上接触 $(2,4)$、$\delta=12$ 出发，独立还原 [G121m–n](fibers-20261215/pair9.md) 的两条三次曲线，四中心列分别为 $(2,1,1,0),(1,2,0,1)$。真轴在平面上为十八次，中心重数 $(8,8,2,2)$。比较两种三次曲线限制到轴参数的零因子，允许中心无穷近。寻找与无穷首差、有限余项三不能兼容的条件。
- 乙型用 [G121l](fibers-20261215/pair9.md) 的两组三根，特征幂十三或十四，末近似根次数十四或十。丙型重建收缩后的三截面纤维化，$1/z=\tau^8$ 下首奇次幂只可为二十一、二十三、二十五。每项都要考虑光滑面上的尖点余项。
- 独立路线从 [G126](fibers-20261215/mass9.md) 开始，在主分量上的权参数阶大于一时求出新增主分量对投影的确切贡献。结合 [G118](fibers-20261215/genus9.md) 与 [G122](fibers-20261215/adjoint9.md)，探索不预设亏格和固定输入曲线的限制。即使解决当前六组也不可停止一般研究。

## 第九轮从第八卷接续

先对照 GitHub 默认分支、全部开放 PR、分支头及父链、标签和 Releases。第八卷分支 research/20261215-boundary 的论文提交为 ec07a44fec5e213541d50c892c5e3254bab3564a，索引随后提交。按祖先关系选最新可复核提交。读 [AGENTS](../AGENTS.md)、[状态](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md)、[失败记录](FAILED_APPROACHES.md) 和 [复算](VERIFICATION.md)，复核 [G116b](boundary-20261215/third8.md)。先运行常规脚本和 Lean，保留旧稿及原始归档。另开独立分支，三路并行。

### A · 专找下界的漏洞

1. 独立重建 G71a、G81–86 的截面、补盘、群作用和周期上下界。用退化椭圆曲线测试 G84a 的统一性。检查 G98 中微分除以两个底坐标的零除子，G99 额外一阶和 G100 的有限正规化恢复。
2. 另按 $m,a,b,g_y$ 反求 $h=\gcd(m+a+4,m+b+2g_y-2)$ 重建十三行。重审 G105 中央曲线，G108 换轴，G110a 的逆向爆破，G113 节点数和链系数，G114 树计数，G116a 截面限制。把每处假设及若失效后剩余的行列出。
3. A68 从最后约束的第一坐标逆向追踪，输出标有方程权与乘子编码的稀疏行组合。由独立递推检查模 $37$ 的和恰为 $b_9^{75}$。先在 $s=6,7,8$ 测试，再处理大例。避免仅重跑同一整数库。同步检查参数十的提升假设。

### B · 多分量及高次数伴随

从 [B6-16](boundary-20261215/bend8.md) 逐点重建同一正规化点上的标签组。先选一条高次分量，计算它在移动盘内的全部参数、重合阶及经线支撑，检查共同生成性，再扩到多条。另对 A37 的十个端部轨道试加仿射内部的周期或交型条件，勿重复用已通过的两项填充。

### C · 不固定曲线的统一约束

令 $g_x=G$。把 G103 的恒等式与 $(p-q)h=a+2G-b-2g_y$ 相合，在 $p>q>1$ 下检验 $g_y+b\le G+1$。这只是两个方向的比较。目标是找到可反复使用的降阶量，或用典范系和极点条件给出与下界相冲突的一般限制。

以 $G=4$ 作压力测试。G83 给 $p\le18$，G82 给 $a\le2+\lfloor8/(p-1)\rfloor$，$ph=m+a+6$ 且 $(p-q)h\le a+4$。$q=1$ 时 $p(m+2)\le m+a+6$，故 $p=2$ 且 $m\le a+2\le12$，应先重做低方向消项。$q>1$ 时逐外片匹配两种极阶及商图亏格，分开 $K>0$、$t_i>1$ 及多节点情形。寻找 G116a 七链论证对一般负定树成立的条件，并用 [G112](boundary-20261215/period8.md) 检查伴随周期。保留不满足假设的行，不能把搜索截断当成一般证明。

## 第八轮从第七卷接续

先查 GitHub 默认分支、开放 PR、标签与 Releases，核实第七卷研究分支 research/20261214-recurrence 的实际头提交及父链。论文提交 bb38a2dd070e5c09ed45815e7a418e2f4a1301f3，另有研究索引提交。旧 PR 未合并时按提交祖先接续，保留旧稿。先读 [状态](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md) 和 [验证](VERIFICATION.md)，再复算 [第七卷](recurrence-20261214/book.pdf)。三路独立推进。

### A · 挑战五次排除稿

1. 从 [G66](recurrence-20261214/link7.md) 独立重建顺时针一次越界的共轭、相对标架的指数、外围填充和 $-2\delta$。对 $(12,-7)$ 手工写出一个八换位代表和整数边矩阵，另用行列式或整格算法核对 $(1,4)$，摆脱共享的 Smith 例程。
2. 回查 [G57–64](recurrence-20261214/checkgeo7.md) 的 G60 后加枝、G61 平行时的颈部路径、G62 奇支交数、G63 的商中心及 G64 非一般横坐标。逐项标注必要输入。若 G61 失效，保留单真像论证并单独记录反例条件。
3. 从 [A47](recurrence-20261214/checkpivot7.md) 核对二进制双精度乘加的前提，尝试与另一种整数核基或乘积证书交叉核验 $j=6,7,8$，不把同一分块脚本重跑称为独立算法。

### B · 伴随和一般曲线

从 [B6-15](recurrence-20261214/checkbend_extra7.md) 所用的六个穿孔重建内外两棵接入树及第一次平移后的局部条件。五伴随继续区分同根双符号、非七次根及高次数。探查十二次表和无穷远近似根能否在不指定系数根表时给出有序分组。若遇阻，记录哪一个盘、哪一段和哪一项不等式失败。

### C · 一般检验及未解参数

1. 用 [G68](recurrence-20261214/form7.md) 推广到任意多条独立分歧直线，先证明可否在仿射有理、无单位的条件下自动得到边界同调有限，再导出多分量的经度修正矩阵。特别检查高阶横向指数及其余普通片。
2. 从 [A57](recurrence-20261214/degenerate7.md) 的降幂式与 [A62](recurrence-20261214/strict7.md) 的 $C^2S=CH+Q$ 入手。$j=9,\ p=37,\ l=10$ 时只剩 $s=7,8,9$。分别对 $\bar h$ 为零或非零规范化，保留 $\bar e,\bar\lambda$ 的消失分支，优先在剩余域代数闭包上给出理想含一或首层提升障碍。只遍历有限域元素不能排除其代数闭包的解。继续研究 $4j+1$ 合数时的分母及一般 $j$ 的次数下降。
3. [A63–64](recurrence-20261214/residue7.md) 适用于更一般的纤维。尝试将两端的留数与原坐标的整除耦合，先检验已知可逆例。

## 第七轮从第六卷接续

先确认 GitHub 分支、PR、标签和 Releases。以第六卷最新可复核提交为输入建立新分支，保留前卷及全部历史。阅读[状态](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md)、[验证](VERIFICATION.md)和[第六卷](levels-20261214/book.pdf)，复算该卷九个脚本和两份 Lean 源码。以下各路不互为前提。

### A · 首先独立复核

1. 不依赖现有代码，另从 [A42](levels-20261214/basis6.md) 的四个等式生成 [A43](levels-20261214/rank6.md) 的消元递推。复核 $E_0$、两个最高根、数域和非零斜率。对每个满秩证书校验权为 $D$ 的所有列和纯幂，最好给出独立的枢轴子式证书。
2. [G43](levels-20261214/audit6.md) 优先画出同色二高度在原竖直盘的两条接入弧，独立核算中间商 $U^{a_i}$ 的零除子、整枝支撑、中央填轴和法向轨道次数。若失败则退回第五卷 G39。[G53–56](levels-20261214/quarter6.md) 要核对统一化下降、配对商端点的符号、扭线丛与 $P,Q$ 的基点。不要把 G56 当成普通的四整除排除。

### B · 多分量与高次数

1. 从 [block6.md](levels-20261214/block6.md) 给出的阻挡区间单独隔离两条 $B$ 高度及一条 $G$ 高度。把直弧改为连续的弯弧，逐次记录绕行带来的共轭词。只有在同一基纤维上得到生成系才可处理剩下 560 组。高次数路线保留十二次表的导数与近似根条件。
2. 以 [G51](levels-20261214/budget6.md) 的普通提升接点等式为起点，把目标自交点分成不同参数。对五次中间域先分类真正分歧权，再检查局部容量，不直接照搬四片配对商。

### C · 一般理论

1. 先做 $j=6$，起点为 [eliminate6.py](levels-20261214/eliminate6.py) 中的 leading、reduce_system、rank。先定可约化的素数并逐分母核查，按 $m=13$ 的倍数找权，使用稀疏消元，防止把秩亏当作可解。更关键的问题是从 (42) 或 $E_1,\ldots,E_{2j}$ 对任意 $j$ 直接导出 $e=0$，例如求纯幂恒等式。另用 [A38](levels-20261214/divisor6.md) 的两个典范除子检查特殊纤维退化。
2. 把 [A31](levels-20261214/lower6.md) 的整数限制用于其他 $H\le r$ 极小节点，保留正号分支不止一个轨道、负号分支 $d_*>1$ 的情形。对负号第一分裂在 $T>0$ 的情况用 [A34](levels-20261214/extend6.md) 的整除条件。即使公因数十六整族排尽也不能据此推出一般二维雅可比猜想。

## 第六轮从第五卷承接

先核对默认分支、开放 PR 的提交祖先关系、标签及 Releases。第五卷若未合并，从其可复核的最新头派生独立分支。先看[第五卷](bounds-20261214/book.pdf)、[现状](STATUS.md)、[依赖](PROOF_DEPENDENCIES.md)和[验证](VERIFICATION.md)，复算该卷七个脚本。以下问题均没有一般性结论。

### A · 独立审核

1. 重建 [G29](bounds-20261214/end5.md) 的原覆盖端点。核对每条边界到目标正规化次数一、整枝交矩阵的支撑、原直线的极点和解消中后加的枝。单列 [G34](bounds-20261214/self5.md) 通往极点的路径与 [G38](bounds-20261214/center5.md) 中只有部分轨道允许填轴的论证。若 G29 不成立，保留 [G39](bounds-20261214/uniform5.md) 的单边自达分支，双严格接近时回退 G24。
2. 独立核查 [A23b](bounds-20261214/leading5.md) 对最高次系数高重零点的换底，以及 [A24](bounds-20261214/normal5.md) 的近似解与解析流。不要把自由切片的存在替换成预先指定的全局多项式切片。

### B · 四条和高次数

核对 [B6-7、8](bounds-20261214/seven5.md) 的域稳定子与几何经线，特别是反号实代表的双向避让。随后对四个不同三十一次根各取一相位的情形，先求稳定子的剩余轨道，再寻找共用同一内盘的代表。另在十二次高阶表保留导数和近似根约束，不从六次表的三伴随结果推出一般排除。

### C · 无固定曲线

1. 从 [A26、27](bounds-20261214/gap5.md) 的负下标首面开始。令 $F=Y^a(Y^k-\theta)^b$，逐权推导次级方程及各重根的有理极点。以 $g=z+y^k,\ f=g^b+y$ 作可逆对照。检查能否得到降次数的全局多项式变换，不要用局部解析平移替代。独立核对有限截断的量词。
2. 对任意非平行分量复核 [G36、37](bounds-20261214/singular5.md)。交数二时研究分歧直线的两坐标、轴上重数与第三分量限制次数的相容性。辅助二次对合是否能提升到原覆盖仍未知。
3. 完整两浸入分量先分严格自身、中心同阶和双严格接近。由 [G35b](bounds-20261214/self5.md) 的符号追踪中心圈与其余经线的共同轨道。对末端提升的自交数逐次计入支配前层边界的爆破，未经此步不可假设其平方至少为负一。

## 第五轮从第四卷研究头接续

启动时核对 main、最新研究 PR、提交祖先、标签和 Releases。若第四卷尚未合并，从其最新完整头派生独立分支。先读[现状](STATUS.md)、[命题依赖](PROOF_DEPENDENCIES.md)、[第四卷](seven-20261214/book.pdf)及[验证说明](VERIFICATION.md)。旧任务保留在下方。未通过最近一次复算时，先标出最早失败点。

### A · 审查两个新关键步骤

1. 从 [A14](seven-20261214/arbitrary4.md) 重建每个 $H_j$ 的停止簇，不预设兄弟簇使用相同标号。独立推出固定环带上的 Laurent 负幂，检查 $y^{M-1}$ 以上除法中剩余项和对全部参考孩子的等变性。复核 [A15](seven-20261214/passport4.md) 商表的分歧零点与极点，尤其 $(n-1)/k=1$。用新程序对照 C8 的独立消元，优先尝试含不动子簇的非二分树和有指定作用的否例。
2. 独立审查 [G24](seven-20261214/g24check4.md)。在 $R$ 正规化上取同一个法向轨道，证明两个交点的每个有贡献标签均可由管内环路接入。验证 $\tau$ 对指数一漏片的保持性。若失败，回退到 G23，保留等号条件。

### B · 三条及高次数匹配

复算 [B6-5](seven-20261214/pair31.md) 的 154 段严格界。优先把两个共轭 $U_{31}$ 和第三个实 $U_{31}$ 一起放入同一标记高度盘，双向检查实射线和共轭射线的避让，再检验共同纤维中的几何生成系。保留第三卷十二次解的导数与近似根检查。不要从双伴随结论直接推出三条排除。

### C · 优先推进无固定曲线的情形

1. 对完整两浸入分量，记 $N=2s+1$。从 [G22b](seven-20261214/g22check4.md) 的矩阵出发，以 G24 的末端交数估计非零类的负平方。明确区分末端匹配一对或多对高度。尝试得到同时含 $I,\delta_1,\delta_2$ 的有效界，先研究 $I=2$ 时两条参数曲线上的二次限制。
2. 审查[固定横向指数的一致界和有限线性参数族](seven-20261214/fixed_e4.md)，尝试独立生成 $e=7,8$ 的闭式结果，再向更高指数推进。对相同树首标允许不同分裂深度，返回全部可能的局部次数，接入第三卷 G6 求和。不得由局部存在推出全局反例。

## 历史起点 · 第三卷之后

先核对默认分支与所有未合并研究 PR 的祖先关系。第三轮从上一轮头 aa25217 派生；不要重复应用上一轮补丁。阅读 [STATUS](STATUS.md)、[依赖表](PROOF_DEPENDENCIES.md)和[第三卷](slices-20261214/book.pdf)。按[验证说明](VERIFICATION.md)复核。上一轮列出的 C8、同一四重轨道的相邻相位和 B12 导数审查均已有稿，下一步重点如下。

## A · 对第三卷的高影响步骤作独立审查

首先审 [C11](slices-20261214/tree.md)。不要假设每次分裂都以同一个分母展开。对父面重数 $s$，把 $z$ 换底为公共整数幂，显式证明 $f^{j/r}$ 的每一项可按新增斜率重新收集。分别检验原 $z$ 下界、子簇平移、$T$ 与面次数之别、无穷端首项 $Y^{1-s}$、有理部分在每个重根处恰有 $s-1$ 阶极点。先用前卷 C7 的 $(4;10,13)$ 和 C12 的三根例交叉核查，再找三次分裂的最小有理候选。如出错，标出对 C12、C13、C16 与 G6–G8 的影响。C8、C9、C14、C15 与 G1–G5 不依赖这一步。

## B · 多分量及高次数

- 重审 [B6-3](slices-20261214/adjacent.md) 中选择同一大位移和清除误差的论证。下一类为两个不同 $U_7$，先判定同时实化的可能性。若不能实化，就从 $B,E_1,E_2$ 三穿孔的判别式选出接入路，记录同一基点下的辫字及全部换片，不能假设两条路径自动相容。
- 对 [B12-R](slices-20261214/review12.md) 先检查三条消失弧是否能从同一个大纤维沿代数族输送。$\delta=0$ 的十三阶候选没有逃逸三交，不能取极限套用十一阶排除。可从 $a_3\ne0$ 开图做模素数饱和探测，需保留另外四个开图及特征零恢复问题。

## C · 不固定曲线的局部与整体

1. [C14](slices-20261214/rank.md)、[C15](slices-20261214/face.md)、[C16](slices-20261214/tree.md) 已分类至横向指数六。接着令 $e=7,B=mb$。C14 剩下 $M<B\le5M/2+1$，故 $2M/7\le\rho\le M/2$，首面在 $z$ 中次数至多三。临界时 $k\mid7,k\le3$ 迫使 $k=1$。由 $M-a\deg P\le1$，枚举二次与三次首面，先查缺失项方程能否取到非退化解。严格时考虑完全平方和完全立方，处理可能的零子簇。与 C9 的许可特征序列交叉对照。用 jets.py 的小例测试，不将筛选存活视为存在证明。
2. [G7–G8](slices-20261214/finite.md) 的假设不能覆盖所有完整非固有值集。另查所有有限分析支光滑、完整集合可约的情形。从 baseline/prior-source 内第五层 JC-plane-immersed-branches.md 式 (2) 开始，从整数权约束中选最小未排除构型。先确定任意两个交点的经线如何共轭，避免把不同基点下的支撑直接相交。

保留全部旧稿和证书。当前没有一般二维雅可比猜想的证明或反例。
