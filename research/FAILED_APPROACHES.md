# 失败方案与限制

## 第一百一十四卷 · 延拓和约化中的误区

- [G7736](./resonance-20270102/nogap114.md) 表明实际旧项自动满足对偶关系。把每层的余维一重复记作一个独立障碍，会夸大第一图的限制。另两图的负幂行需要单独检验。
- [G7785](./resonance-20270102/sampleaudit114.md) 指出 $(27,17)$ 不能照搬特征三十一的等权分类。即使良约化，也须分别验证权、归一坐标与每个主元。[G7779](./resonance-20270102/locallift114.md) 的提升仅对系数运算实施。
- 用有限层代替完整雅可比等式来传递两侧的正则性缺乏依据。[G7794](./resonance-20270102/topconstant114.md) 的常值轴还要检查线性首项，单凭常值限制无法消去极点。
- [G7799](./resonance-20270102/comparisonq114.md) 中 $L=0$，继续除以 $L$ 会遗漏临界层。[G7800](./resonance-20270102/excludedrare114.md) 的高层反解也不能在固定正特征中无限重复。[G7804](./resonance-20270102/residuesfree114.md) 的形式可解性没有推出多项式终止。

## 第一百一十三卷 · 已排查的错误推断

- 从 $g_5$ 是单位推断 $g_1$ 也是单位缺少依据。按 [G7653](./six-layers-20270102/largestweight113.md) 检验五个连续权再归纳。只验一个权有反例，此处 $h_{27}=0$ 而 $h_{28}=1$。
- [G7660](./six-layers-20270102/finitealgebra113.md) 中 $H/T$ 在素域点为 9 却是零因子。不得以一个点上的非零代替全部扩域点的单位性。矩阵消元只除以确认可逆的量。
- 仅知首式整，不可直接约化低层解。[G7686](./six-layers-20270102/sixsolves113.md)、[G7695](./six-layers-20270102/productlarge113.md) 对整系数表达式先做矩阵提升，再在复数域代入。
- 两种算法的行列式相同并不保证矩阵相同。第四层越界列的处置不同使第五行相差 $8BU$。按 [G7709](./six-layers-20270102/exactcorrection113.md) 修正后全部 49 项吻合。
- [G7716](./six-layers-20270102/degreeceil113.md) 在正特征中不能无条件从最高项消失推出次数相同。要使用公差、区间长度及素数界。[G7725](./six-layers-20270102/countslots113.md) 的越界行数也不能当独立方程数。

## 第一百一十二卷 · 已识别的假设缺口

- [G7582](./edge-reduction-20270102/totaldegree112.md) 严格反驳任意 $p^b$ 右端无条件可作良约化的说法。若原点两个消失阶共振，首次差在原点也可能共振。改用 [G7580](./edge-reduction-20270102/triplecollapse112.md) 的限制，线性右端不受影响。
- 搜索时暂取 $x_8=1$ 不足以给出复数域排除。必须在特征零中先有 [G7589](./edge-reduction-20270102/orderfour112.md) 的单位保证，再由 [G7593](./edge-reduction-20270102/identitytable112.md) 的八元恒等式核查每一次除法。最后一行是 $x_8^2$ 不表示最初的理想含 $x_8^2$，[G7600](./edge-reduction-20270102/powerbound112.md) 逐步回溯得 $x_8^{33}$。
- [G7619](./edge-reduction-20270102/reducednonzero112.md) 除以 $w_4B_4$ 需要非零假设。[G7623](./edge-reduction-20270102/residualfree112.md) 的零分支应在除法前单列。[G7625](./edge-reduction-20270102/obstructionroots112.md) 有非零权多项式也不能用实数的正性控制复数根和。
- [G7633](./edge-reduction-20270102/finitepath112.md) 的连续变形只在所有非空子集权和均非零时使用。[G7636](./edge-reduction-20270102/zerolevel112.md) 的退化配置说明不能直接把正参数计数赋给零参数。一般约化单射只保证下界，[G7644](./edge-reduction-20270102/weightend112.md) 另需最高权满秩。
- [G7645](./edge-reduction-20270102/comparecounts112.md) 的商环只编码首式，不能把零参数的行列式限制移到 $(11,7)$。消去新的未知量时仍须控制约化及各层的次数。

## 第一百一十一卷 · 防止消元越界

- 直接以 $g_1$ 归一会漏掉一次项为零的可能。[G7497](./quadratic-edge-20270102/certificate111.md) 的证书加 $g_5\ne0$ 才在最小参数允许这样做。对一般 $k$ 只用 [G7564](./quadratic-edge-20270102/sixrows111.md) 的齐次性。
- 首式有两组复解，见 [G7501](./quadratic-edge-20270102/firstroot111.md)。最高边单独不产生矛盾。第一层加法自由度要先消除，且 [G7521](./quadratic-edge-20270102/alternatelead111.md) 的两种规范不能当作同时成立。
- 不给未知复数参数直接取余。[G7533](./quadratic-edge-20270102/firstdet111.md) 与 [G7538](./quadratic-edge-20270102/minors111.md) 只对已固定的数域系数矩阵取余。[G7567](./quadratic-edge-20270102/valuationnext111.md) 的未知首式仍需良约化与代数闭包上的排除。
- 第二次修正的齐次解一般不等于 $D$ 的整数幂。[G7557](./quadratic-edge-20270102/nextorders111.md)、[G7558](./quadratic-edge-20270102/homogeneous111.md) 需作形式根截断并控制像的次数。[G7559](./quadratic-edge-20270102/capsecond111.md) 先固定 $q$ 按 $z$ 展开。
- 第 109、110 卷已提交的可选递归路径和第 111 卷最初生成的可选路径把日期末三位当成卷号，默认重放不读取此路径。已分别恢复正确的前卷目录，模板先替换卷号再插入目录名，[独立检查程序](./quadratic-edge-20270102/bridge111.py) 解析实际调用并重算摘要。

## 第一百一十卷 · 失败与修正

- 若直接把 [G7377](./root-jets-20270102/totalderivative109.md) 的多根插值移入混合情形，会漏掉 [G7415](./mixed-primitives-20270102/lowbound110.md) 的分数阶修正与极点。[G7420](./mixed-primitives-20270102/polecost110.md) 必须先清分母。[G7443](./mixed-primitives-20270102/exactatlow110.md) 的部分分式法只适用于有整数主因子的特征。
- [G7421](./mixed-primitives-20270102/cubicspecial110.md) 中一次 $h$ 允许非零常数 Wronskian，故不能用多根截面的矛盾排除 [G7425](./mixed-primitives-20270102/atone110.md)。[G7428](./mixed-primitives-20270102/fourhigh110.md) 中平移已固定低重根，再删去四次式三次项会漏解。
- [G7462](./mixed-primitives-20270102/diskcheck110.md) 的二次图像缺三点，不能直接使用整条直线的单射条件。[G7470](./mixed-primitives-20270102/qratio110.md) 的函数域相等也不能推出全部目标在 $P,Q_*$ 中为多项式。
- [G7481](./mixed-primitives-20270102/recoverx110.md) 给 $H=z$ 通过第一组整性、未通过第二组的明确例子。[G7483](./mixed-primitives-20270102/straightzero110.md) 的 $J_*^k W$ 扣去它在 $X=0$ 的极部后仍有 $X/s$ 项，表明放宽次数后只验 $X=0$ 不能控制全部负次系数。[G7476](./mixed-primitives-20270102/mixedleading110.md) 的两种最高权行列式实为同一个条件。

## 第一百零九卷 · 失败方案与修正

- [G7339](./root-jets-20270102/fullcount109.md) 的精度计数只保证到 $3v$。直接把终点改成较大目标的 $3u$ 会在一些参数上失败。旋转保持中心时仍要核对 [G7335](./root-jets-20270102/firsttwo109.md) 的原线均值和目标所有系数。
- 初算曾试图求逆三次提升的取值矩阵。[G7352](./root-jets-20270102/tworanks109.md) 给秩二，[G7356](./root-jets-20270102/remaininglift109.md) 保留 $r h$。$\beta=1/3$ 时三次平移幂和可有正中心一次项，故 [G7358](./root-jets-20270102/shortthreshold109.md) 用第四和第五次。
- [G7361](./root-jets-20270102/polynomialfive109.md) 的另一推导初稿误把 $6a_2^2$ 算成 $6P_2^2$，给错误的 $6120$。按 [G7350](./root-jets-20270102/lowermoments109.md) 四次倍数为 $456$，导数系数应为 $2520$。提交前已修正并与直接平移逐项核对。
- [G7379](./root-jets-20270102/nonstrict109.md) 给平方次数界取等的反例模型。模型只检验插值命题的一部分，不能作为 Keller 对。六根计算中方程倍式的秩 $661$ 小于列数 $682$，故 [G7392](./root-jets-20270102/weightedentries109.md) 只求表示目标 $A^{17}F_{15}$。还要另查 $A=0$，不得只算 $A=1$ 的仿射片。

## 第一百零八卷 · 易错环节

- 按某个底值的公因数除过质量，不能在别处继续使用这一单位。[G7264](./local-quotients-20270102/localfour108.md) 的四单位判断需要先证 $g=1$ 才能接回 [G257](./rulings-20261219/four18.md)。短边四本身仍然开放。
- [G7291](./local-quotients-20270102/localresidues108.md) 至 [G7294](./local-quotients-20270102/sumdrops108.md) 要保留缺省零方向的余类和允许为负的整数。删除虚设零方向会破坏余类总和。末端总量可以对照，两张树不要求逐点对应。
- [G7315](./local-quotients-20270102/strictidentity108.md) 初稿中临界导数乘子曾误取 $\lambda_c^3$。代入 $C_j(c)=\lambda_c^j$ 后系数分别为 $3\lambda_c^4,-2\lambda_c^3$，所以 $M$ 前只乘 $\lambda_c$，在提交前已修正。临界处也不能用严格次数界强迫差恒为零。
- [G7317](./local-quotients-20270102/exactforms108.md) 固定的是目标首根，$i=0$ 时常数项的导数消失。[G7323](./local-quotients-20270102/quarticdet108.md) 在三次幂和中保留 $h'$ 项。[G7326](./local-quotients-20270102/centeredjets108.md) 得出的均值反射尚不能直接代回目标。

## 第一百零七卷 · 已排除的推断

- **同距离不保证同解空间**　[G7186](./balanced-disks-20270101/twomodels107.md) 给出距离、尺度和 $\delta$ 完全相同的两族形式圆盘，次项改变后可从多项式代数变为只有常数。该样本没有对应的 Keller 对。[G7185](./balanced-disks-20270101/defects107.md) 的第一层线性方程不能只看指标。
- **极阶与线丛**　极除子的公共因子不直接给函数开根。[G7179](./balanced-disks-20270101/poleorders107.md) 须检查全部极曲线，[G7181](./balanced-disks-20270101/thick107.md) 要保留幂零理想，[G7244](./balanced-disks-20270101/nozeros107.md) 要对允许共用分量的有效分拆证明正交数。
- **消去高次幂**　改中心后只删去低次单项式会遗漏高次项在非零根上的值和导数。[G7194](./balanced-disks-20270101/formalpower107.md)、[G7195](./balanced-disks-20270101/killremainders107.md) 逐层对完整多项式取余。[G7199](./balanced-disks-20270101/multiplylow107.md) 需要至少一个本组一次低项，不能照搬到 $N<s$。
- **重复计算回路**　[G7219](./balanced-disks-20270101/directional107.md) 的各顶点收缩可能保留同一条回路，不可全部相加。[G7240](./balanced-disks-20270101/regional107.md) 在同一水平顶点的互异方向内分开计数。[G7230](./balanced-disks-20270101/thirdshare107.md) 的低重根结论作用于方向公因数，不必有原线质量小于一半。
- **范围**　[G7203](./balanced-disks-20270101/exactsplit107.md) 的精确亏格并不保证第一层一定有元素。[G7237](./balanced-disks-20270101/smalllast107.md) 不排除 $B_0=3$ 且 $\delta\ge2$。[G7241](./balanced-disks-20270101/threequotient107.md) 的局部公因数不必同时整除其他底值的质量。

## 第一百零六卷 · 已剔除的错误推断

- **辅助坐标**　[G7095](./graded-sections-20270101/parameterplane106.md) 给双有理性。若 $D>1$，另一个单极函数直接显示坐标环还可能欠缺多项式。[G7101](./graded-sections-20270101/crossinterpolation106.md) 的商在零组上可有恒零剩余，须用 [G7105](./graded-sections-20270101/smallaxis106.md) 限制例外数。
- **遗漏整条曲线**　[G7108](./graded-sections-20270101/planechart106.md) 逐个排查竖直线。[G7146](./graded-sections-20270101/polynomialvalues106.md) 只有短点时存在需要另查的特殊值，不能把辅助平面上所有缺失图像一律当成直线。
- **计算订正**　[原函数检验](./graded-sections-20270101/primitive106.py) 中若原函数写成 $H/D$，其导数通分到 $D^2$，目标分子须有各极点的 $e_i-2$ 次因子。初稿误用常数，单极高阶样本即失败。修正后 39 组通过。[G7141](./graded-sections-20270101/integersector106.md) 的扇形宽度须严格，等角可能相消。
- **树中误判**　两个标记重数均为一，中间仍能有重数二。[G7155](./graded-sections-20270101/divisibilitytree106.md) 需要三方向，[G7158](./graded-sections-20270101/closest106.md) 需先最小化共轭代表间的距离指数。[G7165](./graded-sections-20270101/twoedges106.md) 的补轴到像的次数一不等于 $P$ 在该轴上一次。
- **结论范围**　[G7151](./graded-sections-20270101/universalpencil106.md) 没有给所有满纵次元素都证明亏格零，[G7161](./graded-sections-20270101/twoprimitive106.md) 没有限制 $f>1$ 的全部轨道数。矩形上的 $\Delta=0$ 尚未证明为必然。

## 第一百零五卷 · 容易失效的推断

- **并列主项**　[G7011](./paired-branches-20270101/tiearithmetic105.md) 的整除筛选留下 $e=145$，须用 [G7016](./paired-branches-20270101/areaexact105.md) 的面积差。近支有相同方向时，直接把两个不同斜率令成相同会丢掉差商信息，见 [G7022](./paired-branches-20270101/paireddivided105.md)。
- **指标与维数**　[G7043](./paired-branches-20270101/globallattice105.md) 中二阶差恒等式只对指标成立。[G7061](./paired-branches-20270101/indexdefects105.md) 的余核、低项亏损和最高纵次空缺须分别追踪，单凭指标无从断言满射。[G7053](./paired-branches-20270101/extension105.md) 在端点已有一维限制核。
- **轨道长度**　[G7046](./paired-branches-20270101/shortroot105.md) 的短轨道不能按满周期计算。[G7078](./paired-branches-20270101/genusidentity105.md) 的正组根数不能直接代替点数，重合时还要减去组内接触损失。[G7082](./paired-branches-20270101/integralboundary105.md) 的局部最小值未保证各组能同时在一个全局多项式上达到。
- **有理性**　[G7086](./paired-branches-20270101/rationalpencil105.md) 需要分歧取等和逐轨参数限制。光滑完备模型亏格为零仍容许仿射部分删去多个点，不能据此套用坐标判据，也不能认定 $F,G$ 的一般曲线有理。

## 第一百零四卷 · 有限逆判据与错误的换底

- [G6938](./conjugate-differences-20270101/compositecontrol104.md) 的合数例表明整相位消失只保证有非平凡右因子次数整除指定数。不能据此推出存在该确切次数的因子。
- [G6982](./conjugate-differences-20270101/beyondtriple104.md) 只否定一项放宽估计。抽象距离、正极阶和根数相容，不能代替真实多项式映射。不能从 [G6979](./conjugate-differences-20270101/triplerange104.md) 逆推开根截断的次数上界。
- [G7002](./conjugate-differences-20270101/uniquefour104.md) 简单图线的初稿误取一次换底。$A/B=t-1/3$ 强制三次，面积指数为 $B-5$，[G7004](./conjugate-differences-20270101/twosimple104.md) 重新检查了全部简单方向。[G7007](./conjugate-differences-20270101/splitfour104.md) 二次换底的中心参数由 $2(e-2S\theta)=e-\theta$ 给出。辅助整除式也修正了符号，见 [局部核验](./conjugate-differences-20270101/ShortRows.lean)。
- [有限样本](./conjugate-differences-20270101/short.log) 出现 $e=p=145,q=109,k=55$ 的潜在并列，尚须检查，不能把它解释为反例。两次历史整链中断已分别记录，不能以期望文本代替真实输出。

## 第一百零三卷 · 移项错误与两个不能省略的检验

- 第三行在 $c=3$ 时曾误用 $6-e$，正确系数为 $e+6$。[G6872](./simple-directions-20270101/noninteger103.md) 得到 $e=21,\ p=21,\ q=11,\ k=27$，不能删去同权项。[G6888](./simple-directions-20270101/resonant103.md) 和 [G6889](./simple-directions-20270101/tiedremainder103.md) 保留完整常数行并另证矛盾。
- 低次数与非常数都不足以保证 $x,Z$ 生成。先核对 [G6904](./simple-directions-20270101/commonfactor103.md) 的旋转及非零项，或直接使用 [G6911](./simple-directions-20270101/anyaux103.md) 的充分条件。不能仅凭 [G6912](./simple-directions-20270101/averagedcoefficient103.md) 的局部相位消失宣布有全局中间域。
- [G6921](./simple-directions-20270101/edgeexception103.md) 的单个小组未必预先指定为零方向，只用共同中心和首面整数条件。[G6923](./simple-directions-20270101/lostheight103.md) 的交叉正超额是上界，不能把它认作实际极点。共同平移要处理全部根且明确常数域。

## 第一百零二卷 · 插值和旋转中的错误推广

- 将 $\delta>0$ 的边方程结论直接沿用到负宽度会漏掉有理解的极点。必须如 [G6833](./rotating-centers-20270101/negativewidth102.md) 与 [G6834](./rotating-centers-20270101/noroots102.md) 检查可能的极阶共振。
- 只检查 $W=0$ 不够。[G6826](./rotating-centers-20270101/ordinarydivision102.md) 给出乘任意高幂仍在该值消失的例子。只做截断而不检查负一次项也不能达到 [G6820](./rotating-centers-20270101/powersum102.md) 的所需精度。
- [G6838](./rotating-centers-20270101/borderexample102.md) 的 $P=z^4(z^3-w^3)^2+w^3-z^3$ 否定把 [G6827](./rotating-centers-20270101/abstractobstruction102.md) 的严格权界换成非严格界。它是辅助判据的反例。
- [G6844](./rotating-centers-20270101/enlargedorbit102.md) 的 $2e$ 元首面不能外推为整个多项式对的 $2e$ 阶旋转。[G6799](./rotating-centers-20270101/roottwists102.md) 的端点轨道数也不能直接当作全局不可约分量数。

## 第一百零一卷的失败尝试和修正

* 在 [G6667](./vertical-centers-20261231/gapbetween100.md) 把左括号和 $\partial_v$ 混用会反号，[G6691](./quadratic-bases-20261231/bracketorder101.md) 已统一采用右括号。对面积积分必须保留这个区别。
* [G6701](./quadratic-bases-20261231/onlypoles101.md) 说明主部若保留简单极项，有限极点阶数比较不够。先用 [G6694](./quadratic-bases-20261231/residuetrace101.md) 的各分支留数。
* [G6745](./quadratic-bases-20261231/integralshortcut101.md) 不可用 $\mathbb C[z,u]$ 自身整闭直接推出 $r$ 在其中。必须先知道分式域归属。[G6747](./quadratic-bases-20261231/generaltest101.md) 记录高次平移展开试算耗时过长，改用链式法则并完成复算。
* [G6757](./quadratic-bases-20261231/monodromyformula101.md) 的六次例子表明，相同指标群和相同根数可以给出不同的旋转核。只沿临时开根后的底算环路也不能直接推出原底上界。

## 第一百卷的失败尝试与限制

* [G6639](./vertical-centers-20261231/singularpoints100.md) 表明单用两种重数的最大公因数会高估商点上方的分裂数。还需除去稳定子引起的剩余次数。
* [G6661](./vertical-centers-20261231/degreesample100.md) 的整数表区分局部允许、单个坏值造成的同余和全局总分歧预算。这些表未经几何实现。
* [G6673](./vertical-centers-20261231/charttest100.md) 的整除性保证上层出现一些直线。平面图还要恰有重数一的选择。[G6681](./vertical-centers-20261231/sheartranslation100.md) 的例外平移也没有被形式缩放方程排除。
* [G6685](./vertical-centers-20261231/nofields100.md) 无法直接用于本原情形，[G6686](./vertical-centers-20261231/intrinsicproblem100.md) 也不能在二次式上先假定中心多项式或下层有两张平面图。

## 第九十九卷的失败尝试和限制

* [G6533](./double-origin-20261231/residuezero99.md) 的留数只排除简单极项。对更高主部，[G6520](./conjugate-intersections-20261231/bracket98.md) 已给全局原函数，仅靠正合性不会产生矛盾。
* [G6552](./double-origin-20261231/exactprimitive99.md) 直接给出高亏格伴随曲线上的有理原函数，故不能只由亏格为正及某个微分正合断言不存在。
* [G6569](./double-origin-20261231/ratioboundary99.md) 转移次数比要用共同的不固有值曲线。孤立漏点和任意开集内曲线都不足以替代。[G6570](./double-origin-20261231/literature99.md) 所核对的已知无分歧平面映射方向相反。
* [G6581](./double-origin-20261231/cone99.md) 中的底极阶二与系数纵次数 $2m-2$ 一般不同。[G6600](./double-origin-20261231/evenrealize99.md) 和 [G6561](./double-origin-20261231/reconstruct99.md) 在相同商开集上给不同极化。[G6598](./double-origin-20261231/quotientcone99.md) 的取积论证只能直接用于整个线丛，不能任选一个非首项把积当成下层系数。
* [G6606](./double-origin-20261231/blocklattice99.md) 的上层列表依赖两个分支循环支集仅交一个字母。它没有分类 $I$ 以下的域，不能当成一般原始扩张的分类。

## 第九十八卷的失败尝试和限制

* [G6462](./conjugate-intersections-20261231/fourfields98.md) 的交叉式由可交换的平均投影得到。不能把任意两个子域当成完整方格。[G6467](./conjugate-intersections-20261231/gridcheck98.md) 中的数值可行例不保证几何实现。
* [G6468](./conjugate-intersections-20261231/opens98.md) 的两个开集可相差整条曲线。[G6472](./conjugate-intersections-20261231/cyclic98.md) 中有限正规覆盖的上方也可能包含更多曲线。直接以两边已知的基本群阶相除缺少依据。[G6489](./conjugate-intersections-20261231/normclass98.md) 不能只凭保持边界就断定保持极化。
* [G6514](./conjugate-intersections-20261231/rationaltest98.md) 的有理性不能在 $n=2m$ 时排除四次项。实际只用一次、三次及五次项。[G6524](./conjugate-intersections-20261231/swapped98.md) 交换变量也可能失去最高系数的归一。
* [G6516](./conjugate-intersections-20261231/recenter98.md) 在 $s=1$ 时不再严格下降。[G6520](./conjugate-intersections-20261231/bracket98.md) 中无简单极项时二形式已经正合，单独的上同调类不能排除该环。[G6522](./conjugate-intersections-20261231/otherbranches98.md) 的局部分支数不能直接解释成整条轴上的全局分量数。
* [G6525](./conjugate-intersections-20261231/modelcheck98.md) 的有理测试对含负幂。早期逐项展开整式使计算量激增，现改为显式递推主部和多项式系数运算。中断的历史回放只按实有日志记录。

## 第九十七卷的失败尝试和限制

* [G6370](./companion-contacts-20261231/formalreview97.md) 的形式逆若没有纵次数界，会出现含自由参数的高阶项。[G6375](./companion-contacts-20261231/orientedgerm97.md) 的光滑局部式不能直接用于被分歧覆盖的着落支。
* [G6383](./companion-contacts-20261231/openinclusion97.md) 只保留有非竖直仿射提升的素曲线。没有这种提升也可能有竖直仿射提升。[G6406](./companion-contacts-20261231/targetchart97.md) 的原目标开根图未必含更高层的函数域。
* [G6410](./companion-contacts-20261231/degreeinequality97.md) 的有限态射是等号的后果，反向仍须数值比例。[G6427](./companion-contacts-20261231/pairindex97.md) 给交数加权的总和，不能直接逐个有向轨道约去求和，也不能把相切看成多个不同参数对。
* [G6433](./companion-contacts-20261231/nodetwo97.md) 的四次斜率需另查对偶最小阶。[G6439](./companion-contacts-20261231/cuspweight97.md) 用整个新平面上的多项式性，不能从有理参数式移用。[G6444](./companion-contacts-20261231/halfexception97.md) 只排除了没有发生半阶抵消的极点，[G6445](./companion-contacts-20261231/excludeone97.md) 仅处理 $a=1$。

## 第九十六卷的失败尝试和限制

* [G6307](./conjugate-traces-20261231/rationaltest96.md) 中有一元不变量能推出 $m=k$，反推缺少依据。[G6318](./conjugate-traces-20261231/residuetest96.md) 的例子说明剩余有理函数允许低重分歧，不能省掉 [G6309](./conjugate-traces-20261231/lowcritical96.md) 的实际共轭分析。形式角点变换也未必保持原函数域。
* [G6330](./conjugate-traces-20261231/ordinaryend96.md) 先在下层小盘固定一张解析片。不能把指定片上的普通根计算移到所有片。[G6366](./conjugate-traces-20261231/rankordinary96.md) 特别要求较低层满足 $m=k$。
* [G6355](./conjugate-traces-20261231/twocharges96.md) 中两片盘边恒等仍可能有两个交换，须用真实标记预算及正的差阶。[G6361](./conjugate-traces-20261231/arithmeticlimit96.md) 在 $3:2$ 仍有两组局部整数解，不能只靠终式整除推出不存在。
* [G6364](./conjugate-traces-20261231/highcharge96.md) 只迫使至少一处高重根。它可以出现在有限参数的另一补轴，不能都算成参数无穷。[G6367](./conjugate-traces-20261231/differentialmodel96.md) 的二次横坐标模型满足原函数和若干极阶条件，尚不构成 Keller 映射。

## 第九十五卷的失败方案和边界

* [G6216](./omitted-exponents-20261231/twoblocks95.md) 给出缺少上层轨道传递或商层非平凡性的失败模型。商已不保留所选真像时不能直接套 [G6209](./omitted-exponents-20261231/exactpreimage95.md)。
* [G6230](./omitted-exponents-20261231/deficit95.md) 不可将空零方向算作普通标记，也不可只从首面的一个单零推出整个上层连通关系。[G6245](./omitted-exponents-20261231/localized95.md) 的显式族表明逐节点的次数下界可以取等，也可以严格。
* [G6254](./omitted-exponents-20261231/passshift95.md) 在穿过段要保留恰好该次的平移项。[G6256](./omitted-exponents-20261231/markedcount95.md) 在一上方须指定一个可能无分歧的点。[G6267](./omitted-exponents-20261231/phasecheck95.md) 发现仅两条整数条件会错误放行 $(2,1,1,2,0,1,0)$，实际首面还给 $e\mid n a_r+q_r$。
* [G6263](./omitted-exponents-20261231/entryheight95.md) 的模数一不能按通常正代表处理。[G6273](./omitted-exponents-20261231/firstexcess95.md) 只在选中的节点排除它。[G6286](./omitted-exponents-20261231/lowestlost95.md) 的极限有理函数未自动给出中间域元素。[G6284](./omitted-exponents-20261231/uniqueaxis95.md) 中 $k=E$ 有一元底但不保留末真像。

## 第九十四卷的失败方案与适用边界

* [G6129](./residual-sheets-20261231/finitecost94.md) 的有限奇性修正带正号，不能为了取得上界而删掉。[G6142](./residual-sheets-20261231/minimalresolution94.md) 的典范类符号要用相对极小解消。[G6143](./residual-sheets-20261231/allcritical94.md) 逐轴估计也不能随意删除有接触的真轴。
* 在 [G6166](./residual-sheets-20261231/rotationinside94.md) 中，由共轭相同直接推出置换相同会漏掉中心化子。[G6172](./residual-sheets-20261231/outeronly94.md) 用实际盘边和底圈求幂，绕开这一步。盘外各轨道参数未证明相同时不可混用。
* [G6179](./residual-sheets-20261231/squaregroup94.md) 必须同时保留多条标记和有重数的纤维。若遗漏原仿射线，或把每盘片数再乘一次分母，主除子计算失效。[G6185](./residual-sheets-20261231/reviewgroup94.md) 的 930 个取等模型说明非严格版本不足以排除整指数情形。
* [G6199](./residual-sheets-20261231/periodtypes94.md) 的等周期不推出所有经线与返回交换。[G6202](./residual-sheets-20261231/translations94.md) 有多个零中心轨道时只能分别相加。[G6206](./residual-sheets-20261231/arithexample94.md) 是对差值必须超过一个周期这一过强要求的算术反例，不能作为 Keller 映射反例。

## 第九十三卷的失败方案与补正

* [G6055](./corner-valuations-20261231/nearroot93.md) 的单根取等与整组取等要分开。[G6062](./corner-valuations-20261231/gapratio93.md) 给出次数大时端点取等但零权不取等的来源。[G6066](./corner-valuations-20261231/layerpolar93.md) 必须容许首个负特征数之前有稳定子固定的负次项。
* [G6079](./corner-valuations-20261231/separatec93.md) 的逐系数消去止于严格次数界，边界上可有非零倍数。[G6101](./corner-valuations-20261231/normalclosure93.md) 的传递性仅对全部群共轭成立。不能把 [G6094](./corner-valuations-20261231/noright93.md) 的接入路直接搬到多图线补集。
* [G6104](./corner-valuations-20261231/tailcompare93.md) 指出直接用尾项绝对次数舍弃全部高层缺乏依据。须将每个尾项也作替换，先估计两套级数之差。[G6109](./corner-valuations-20261231/lastwindow93.md) 的临界商相容本身不足以构造参数，因此 [G6110](./corner-valuations-20261231/quarticparam93.md) 另作反解。
* [G6114](./corner-valuations-20261231/activelevels93.md) 只在相同几何中心比较局部标记。不同子方向在一个外基点上仍可能有交集。[G6119](./corner-valuations-20261231/sumbound93.md) 的逐项大小只能用非负向量测试。[G6123](./corner-valuations-20261231/residualpair93.md) 的剩余片系数可为负，[G6127](./corner-valuations-20261231/twosigns93.md) 的跨层核本身也非正半定。

## 第九十二卷的失败方案与修正

* [G5981](./critical-products-20261231/vandermonde92.md) 只看低权空间可能漏一维，直接按秩上界相加会留下三个极点。必须在漏维时先证明横坐标为常数，再把矩阵秩降一。[G5991](./critical-products-20261231/topresidue92.md) 显示临界权本身有非零矩。
* 一次底参数没有 [G5965](./triangle-families-20261231/threecomparisons91.md) 所需的非整倍数扰动。[G5986](./critical-products-20261231/largedend92.md) 改为只补一个方向。$q=2$ 时三次外层的五向量不独立，[G6001](./critical-products-20261231/cubicgaps92.md) 另取两行。$S$ 非线性时，不能把 $Q(R)-S$ 直接当作不动点方程。
* [G6014](./critical-products-20261231/actualm92.md) 表明最低元排除不会自动排除另一不可分解次数。[G6021](./critical-products-20261231/quarticfamily92.md) 恢复该例以外的自由参数。[G6026](./critical-products-20261231/nearupper92.md) 说明只多一个系数不足以用算子次数闭合。[G6028](./critical-products-20261231/shortlayers92.md) 必须计入已约化过的高次项。
* [G6032](./critical-products-20261231/windagain92.md) 不得在闭路回到终点前合并新旧点绕数。[G6035](./critical-products-20261231/exactpairs92.md) 不能将同支撑的支对加入非对角交数。[G6042](./critical-products-20261231/otherlifts92.md) 的其他上层部分还可有下层看不到的分歧。[G6044](./critical-products-20261231/prefixcost92.md) 的片数只在同一目标盘内相加。

## 第九十一卷记录的失效步骤

- 四次模型的存在不能推出它能独自承载 Keller 分歧。[G5917](./triangle-families-20261231/nobranch91.md) 排除这种表示。另有分量时，[G5918](./triangle-families-20261231/normal91.md) 只能推出相应正规子群传递。
- 仅在固定紧区域跟随旧结点会遗漏从无穷远来的交点。[G5960](./triangle-families-20261231/lostnode91.md) 有一组倒数参数比给出明确例子。要另外处理 [G5927](./triangle-families-20261231/exterior91.md) 或 [G5946](./triangle-families-20261231/windextend91.md) 的外部环路。
- 从经线置换取单个轮换不一定仍在原群，也不必保持原分块。[G5944](./triangle-families-20261231/windcorrection91.md) 用盘内绕数差定义新的同态，[G5956](./triangle-families-20261231/passblocks91.md) 单独论证其支撑如何投影。
- [G5953](./triangle-families-20261231/lastreal91.md) 在真像末层才可把小盘缩到实际覆盖盘。更晚层附加的正指数可能严格低于 $1/d$。[G5940](./triangle-families-20261231/jetmap91.md) 的局部坐标在非浸入处也会有核。
- 高次时原权的首混合系数可能是常数。[有限复算](./triangle-families-20261231/tilted.log) 实际遇到 130 例。[G5964](./triangle-families-20261231/tiltweight91.md) 改变权以后再取主元。若所有混合系数都是常数，这个办法没有适用的主元。

## 第九十卷修正和否定结果

- [G5811](./cubic-minors-20261231/lengthcheck90.md) 的例子表明临界商中的平方整除会丢信息，不能倒推出归一化环上完整的整除。
- [G5852](./cubic-minors-20261231/fivevectors90.md) 至 [G5854](./cubic-minors-20261231/constantrow90.md) 不能预设某个消去五列的行在常数列非零。[特化记录](./cubic-minors-20261231/sixrows.log) 有三个例外。改为假定存在这样的行并推导矛盾，再让所有消去行作用于同一向量。
- [G5856](./cubic-minors-20261231/firstloss90.md) 和 [G5857](./cubic-minors-20261231/secondloss90.md) 中的系数还依赖参数，不能逐项当作常数。两次比较由严格有序的次数及余项界保证。
- [G5870](./cubic-minors-20261231/derivativechecks90.md) 区分临界截面与两偏导商的长度。混用会错误减少可用行或条件数。
- [G5884](./cubic-minors-20261231/smallcliques90.md) 否定仅凭次数比和交数就排除三角形的想法。任何更强排除需要引入其他假设。

## 第八十九卷排除的捷径

- **忽略拆开中心。** [G5729](./trace-interpolation-20261231/allnoise89.md) 中五个根分开后可逐个选，不能一概当作五个一起的迹。[G5730](./trace-interpolation-20261231/latemark89.md) 的较迟扰动还需单列一次偶部。
- **把整闭包当成原环。** [G5758](./trace-interpolation-20261231/polarlagrange89.md) 用共轭插值证明回到原坐标环才有后续整除。在重根上直接除以导数没有意义。
- **有限计算当成全部倍数。** [G5788](./trace-interpolation-20261231/universalbounds89.md) 的初始范围要配合 [G5789](./trace-interpolation-20261231/characterrec89.md) 的特征递推。未经行首系数归一的两次消元因有理数增长停止，采用逐项乘回和次数界，详见 [G5794](./trace-interpolation-20261231/polarreview89.md)。
- **从光滑接触外推到奇异支。** [G5801](./trace-interpolation-20261231/contactindex89.md) 只在局部开根时用经线幂。一般接触只知共轭乘积、指标上界和奇偶性。
- **把不同分量的固定片相加。** [G5805](./trace-interpolation-20261231/commonword89.md) 对每个分量分别限制同一置换的幂，固定片集之间并无已证的不交性。正规闭包传递仍不保证指定经线一次取遍即可传递。

## 第八十八卷排除或修正的做法

- [G5651](./outer-parity-20261231/firstodd88.md) 到 [G5659](./outer-parity-20261231/oddvanish88.md)。仅追踪 $K$ 的非零性不足以处理退化。改为找平移函数的第一次偏离，并选其导数不消失的行。
- [G5681](./outer-parity-20261231/highchecks88.md)。$E=9$ 的算术条件保留 11 组数据。不能靠次数筛选结束论证，另用 [G5678](./outer-parity-20261231/responsefour88.md) 与 [G5679](./outer-parity-20261231/ninecontradiction88.md) 的真实参数差异。
- [G5688](./outer-parity-20261231/reviewresult88.md)。二次表的三次图改参时曾把 $-32/9$ 写成 $-64/27$。重新分解后修正，原曲线方程不变。
- [G5696](./outer-parity-20261231/branchlength88.md)。在 $P=0$ 处不能直接除以 $P$，用乘法矩阵和局部长度。[G5700](./outer-parity-20261231/conicderive88.md) 的七次截断不能用于 $d=1$。
- [G5710](./outer-parity-20261231/tracereproduction88.md)。整系数的常数公因子不构成重根。递推中空和产生的零也要用分数除法。高次乘积的符号秩计算已停止，二重乘积的精确子式已足够。
- [G5724](./outer-parity-20261231/goodprime88.md)。模后等式不自动上推到特征零，须先证明次数上界并检查良约化。[G5725](./outer-parity-20261231/layercost88.md) 的额外高倍数分量不能从补群中省略。

## 第八十七卷的失败与修正

1. 以描述标号的最小模数直接断言首个幂和非零，遇到 [G5600](./split-centers-20261231/largestsupport87.md) 的模十二例子就失败。改取不消失频率的最大阶，并逐行保留可能的其他阶。
2. 第一类中心的总误差小，仍不足以直接排除分取。要先用 [G5584](./split-centers-20261231/etaodd87.md) 的原参数三次项，且 [G5623](./split-centers-20261231/halfbelow87.md) 中负半整数幂有时必须先在第二部分消掉。
3. 不同标号的首次数未必互异。[G5634](./split-centers-20261231/quartertest87.md) 只给次数碰撞，不能推出真实系数相消。[G5637](./split-centers-20261231/rotinterpolation87.md) 的插值比较直接对相消后的实际阶进行。
4. 在 [G5644](./split-centers-20261231/determinant87.md) 中，归一首根的反解也会贡献导数。只取显式系数会漏掉减项。[分圆样本](./split-centers-20261231/mirrorcoeff.log)中有零和非零的 $K$，样本均未通过低偶标号条件。
5. $a=1$ 时 [G5638](./split-centers-20261231/orderdigits87.md) 的余数上界失去严格性。参数变化后仍有正奇幂时，也不能仅凭出现负次就否定多项式性。

## 第八十六卷 · 需避免的推断

* 只从某个固定参数倍数等于一就认定 $h_\Gamma\le0$ 会漏掉更晚分层。[G5491](./separated-heights-20261231/trichotomy86.md) 还要检查本层唯一性及最后分离的位置。
* 不能在中间正规化表面将所有横向一次曲线都作为原平面的漏轴。[G5494](./separated-heights-20261231/unbranchedaxis86.md) 检查了使用原平面边界基的条件。
* [G5543](./separated-heights-20261231/cubiccase86.md) 的三次外层、三倍参数初次编写回代脚本时把三次项的因子误用为 8。精确断言失败，重算改用因子 64，归一化后三次系数为 $-64/81$。只保留通过原方程回代的版本，参见 [cubicfamilies86.py](./separated-heights-20261231/cubicfamilies86.py)。
* 保持曲线集合的二次对合未必提升到上层。[G5551](./separated-heights-20261231/limits86.md) 分别给出不能提升及提升阶数加倍的例子，不能据此直接排除 Keller 映射。
* 用 $A$ 单独估算平方根尾项只能得到原界。[G5557](./separated-heights-20261231/earlier86.md) 需同时使用 $h$，再由 [G5558](./separated-heights-20261231/projectiontail86.md)–[G5559](./separated-heights-20261231/firstpart86.md) 分开奇偶误差。即使可以逐条写出某个中心的 Laurent 根，部分簇的扰动也不能套用整簇上界，见 [G5567](./separated-heights-20261231/opensplit86.md)。

## 第八十五卷的失败与限制

* [G5448](./extra-meridians-20261231/wronggrid85.md)用有理数和代数数比较否定固定余弦网格在整个参数区间交替符号的判据。该例不是极小内根，不能据此否定实根性。[G5449](./extra-meridians-20261231/oscillator85.md)至[G5451](./extra-meridians-20261231/allnodes85.md)改用随分支点移动的网格，仅覆盖极小内根。
* [G5439](./extra-meridians-20261231/closurelimits85.md)的三张片表示说明，全部共轭传递不能推出一套固定接入路的经线传递。不得据此直接累加生成族的指标下界。
* [G5455](./extra-meridians-20261231/paircoordinates85.md)的多对变换不能对每条额外曲线直接套用。必须先证它有不交伙伴。[G5469](./extra-meridians-20261231/smallcatalog85.md)列出的只是互素次数的抽象候选，[G5470](./extra-meridians-20261231/bigmandatory85.md)仍要求更高倍数的真分歧像。
* [G5478](./extra-meridians-20261231/cutoff85.md)的最后一项在辅助多项式一次和非一次时不同。[G5482](./extra-meridians-20261231/selflevels85.md)计算自身判别式时需删去恒等旋转，正幂未分开其余共轭时有负修正，不能一律取等。

## 第八十四卷的失败与限制

1. [G5333](./translated-contacts-20261231/shiftinteger84.md)至[G5340](./translated-contacts-20261231/shiftchecks84.md)记录竖直平移引起的常值差分量。把它当作有限映射用分歧公式会漏掉修正项。无穷有界非零极限也会改变总交数。
2. [G5368](./translated-contacts-20261231/outeraction84.md)仅有同调迹不能代替几何交图。多重相交可能方向相反。[G5380](./translated-contacts-20261231/tree84.md)先用字长与几何交数排除回路，再计算连通分量。[G5385](./translated-contacts-20261231/individual84.md)必须逐片计，单纯比较对称差大小不足。
3. [G5398](./translated-contacts-20261231/twodiscriminant84.md)中判别式次数二仍允许二次和三次系数抵消。排除须用平面唯一分解性。[G5399](./translated-contacts-20261231/quarticsurface84.md)和[G5400](./translated-contacts-20261231/exactaxes84.md)给出每个 $4k$ 次数的等号曲面，说明两支支撑不交和一般纤维传递本身不会导致矛盾。
4. [G5406](./translated-contacts-20261231/withdrawal84.md)核对 Jelonek 预印本的版本和前提。误把光滑假设下的正欧拉数移到一般奇异连通曲线上，将产生不成立的解答。不能直接用撤回版本的摘要。
5. [G5407](./translated-contacts-20261231/continue84.md)保留第三曲线引入的额外穿孔。未挖孔曲面的几何最小交数不保证在挖孔曲面上可实现，原先的基本群满射也不足以生成新增经线。

## 第八十三卷的失败与修正

- [G5268](./branch-moments-20261231/count83.md)的 701 组有理不可约性检查不能外推到任意次数。[G5273](./branch-moments-20261231/jetcount83.md)至[G5276](./branch-moments-20261231/cross83.md)发现部分留数矩阵有额外缺秩，不能以所有列必满秩为前提。最终只在[G5302](./branch-moments-20261231/threesmall83.md)三组小参数中用有限域证书。
- [G5278](./branch-moments-20261231/boundedterms83.md)说明有界支不能一概从高次迹中略去。[G5291](./branch-moments-20261231/errortrace83.md)、[G5293](./branch-moments-20261231/matching83.md)在整簇上分开偶部与其余扰动，先扣除不随首根改变的高次项。未证整簇性时不得对任取子集使用同一估计。
- 互逆特征标的配对会掩盖符号错误。[G5317](./branch-moments-20261231/signtest83.md)的三阶商例中权一增量为二，改用 $c+a$ 就只得一。厚轴旧格通常不对 $t$ 稳定，[G5305](./branch-moments-20261231/twoduals83.md)先以 $t^m$ 为底作对偶。
- [G5320](./branch-moments-20261231/jointlength83.md)在商点没有预设所有剩余曲线都由一个方程定义。同一全局像的不同分析支要另计粘合长度，[G5323](./branch-moments-20261231/orderedpairs83.md)将两个有序分歧项与无序交长逐项相加。

## 第八十二卷的失败与修正

- [G5189](./quartic-descent-20261231/fifthremainder82.md)在只处理两列后试除重建 $k$ 的分子，仍有非零余式。须保留最后的兼容式。[G5224](./quartic-descent-20261231/shiftback82.md)用极点阶数证明全相容时确能除尽。
- [G5215](./quartic-descent-20261231/gcdcondition82.md)中在公共单根直接约掉 $A$ 会漏掉 $2uW/3$。平方关系还允许另一支，须保留精确整除条件。
- [G5229](./quartic-descent-20261231/octhigh82.md)中最高权系统允许次数下降，即使提高截断仍会出现额外方向。先用 $C_7 d_4\ne0$ 把最高三项关系降权。[G5230](./quartic-descent-20261231/octmat82.md)的 45 个自由列不代表 45 个候选。
- 在[G5239](./quartic-descent-20261231/octsix82.md)和[G5244](./quartic-descent-20261231/sevenend82.md)中单份核维数分别为 107 和 970，均不能直接排除解。应比较来自同一组取值的不同倍式。两种平方根只检验一处可能遗漏分裂情形，见[G5238](./quartic-descent-20261231/tworootlift82.md)。
- 当 $z<j-1$ 时，互补因子的支集可能多出原空缺中的一项。[G5247](./quartic-descent-20261231/resmoments82.md)改查选中部分的附加留数，还没有证明这些条件总是充分。

## 第八十一卷 · 失败与修正

- 商点处取厚轴的不变部分会给出错误的整数阶。[G5106](./outer-cycles-20261230/differentweights81.md)中该取法给八，实际为十。必须追踪对偶的特征标，按[G5097](./outer-cycles-20261230/exactdisc81.md)扣除 $\lambda_{e-1}$。
- 直接把同像对的下界转成局部分歧下界会忽略高接触下的退化，见[G5123](./outer-cycles-20261230/heightlimits81.md)。平移产生的额外交长也不能并入真正同像对数。
- 删掉两份轴后直接把三个近支当作完整五重簇，不能保证所需的取迹精度。[G5125](./outer-cycles-20261230/innerreview81.md)和[G5126](./outer-cycles-20261230/nearagain81.md)先查奇系数再补齐。选择模八的部分余类时 $S_2$ 可为零，[G5148](./outer-cycles-20261230/maskcheck81.md)有 32 个这样的最小选择。
- 小 $z$ 时照搬前 $N-1$ 个幂和会越出精度范围。[G5156](./outer-cycles-20261230/shorttraces81.md)改取前 $3z$ 个，[G5161](./outer-cycles-20261230/edgeequal81.md)处的两行比较仅到 $2s-2$。[G5162](./outer-cycles-20261230/negativealpha81.md)先去常数避免误用零二项指数。全积要先保留独立目标值，再按[G5163](./outer-cycles-20261230/normsparse81.md)确定次高项。

## 第八十卷保留的失误与限制

- [G5070](./ramification-traces-20261230/evencensus80.md)起初在 $w/T$ 有非零极限与发散两类中合计，少了 $j$ 个解。[G5071](./ramification-traces-20261230/boundedroots80.md)在 $w$ 趋于非零常数、$X$ 与 $T^s$ 同阶处补足。检验符号时这些点都不分歧，故只查奇偶发现不了漏项。
- [G5033](./ramification-traces-20261230/selfsign80.md)在同支一次参数上给正号。秩零处不能据此推出没有非平凡的偶置换。
- [G5047](./ramification-traces-20261230/scalarbudget80.md)显示高交数可以只贡献很少分歧。直接用总交数估计不同参数对数缺少每对上界，[G5051](./ramification-traces-20261230/imagegroups80.md)另比较切线。
- [G5079](./ramification-traces-20261230/clustertrace80.md)按整个中心取迹，[G5082](./ramification-traces-20261230/normouter80.md)按全部外侧解取积。只取一部分时需要另证精度及指数整性。[G5086](./ramification-traces-20261230/outeraudit80.md)的矩阵样本也没有给出实际搭档。

## 第七十九卷保留的失败方案

- 仅对平移量的个数计数会漏掉同一阶的多个表示。[G4941](./shift-relations-20261230/alternations79.md)只处理最高次支集共线，[G4955](./shift-relations-20261230/twoconstant79.md)另用首项符号和下一阶偏差。
- 在分母消去后只算有理函数的零点会丢失竖直偏导的公共长度。[G4961](./shift-relations-20261230/exactlength79.md)须计入非零公共根处的贡献。
- 将参数四次映射的四个共轭只按奇偶性分类会混淆不同系数。[G4995](./shift-relations-20261230/slots79.md)先在四次扩张的基上分解，再按[G4997](./shift-relations-20261230/whichvisible79.md)的精度逐项比较。
- 断言 $W=1$ 的投影重数总为五是错误的。[G5003](./shift-relations-20261230/checkprojection79.md)在 $q=2,\rho=-1$ 时给出六重投影。[G5001](./shift-relations-20261230/complement79.md)按实际点而非不同投影值计数，中心本身的长度仍为五。
- [G4984](./shift-relations-20261230/transpositions79.md)给平面单值群，不能据此宣称沿临界像的剩余覆盖可迁。[G5002](./shift-relations-20261230/onecomponent79.md)还需独立的迹论证。

## 第七十八卷的失效步骤

- [G4868](./sparse-root-scales-20261230/multipleroot78.md)表明逆微分方程的解可能有重根。非平方性只依赖奇数重数，不能用平方自由性替换。
- [G4883](./sparse-root-scales-20261230/tailblock78.md)越过常数项时出现修正列。把前 $N$ 个系数的递推直接向后延长会漏掉它。[G4895](./sparse-root-scales-20261230/normalvectors78.md)先对全部列共同缩放，以免丢掉唯一非零的极限坐标。
- [G4900](./sparse-root-scales-20261230/twopositive78.md)在公共根处从逐根覆盖推不出乘积整除。[G4921](./sparse-root-scales-20261230/quadraticcover78.md)至[G4922](./sparse-root-scales-20261230/quadraticmatrix78.md)只在固定二次型中核实其余单根，尚不能推广至一般次数。
- [G4907](./sparse-root-scales-20261230/geometriclabels78.md)需要真实的单项式比例。沿一条整数线的负实根结论不能按线相加，[G4924](./sparse-root-scales-20261230/signchanges78.md)的符号判据也尚不能处理反复交替的系数。
- 得到次数有限性后，前卷只剩的 $D=2,3$ 无界序列已由[G4865](./sparse-root-scales-20261230/sparsebound78.md)统一排除。继续逐个计算短段的更高阶展开不再是这一结论的必要步骤。

## 第七十七卷 · 必须避免的推论

- 一元关系给平面反例的充分条件，不自动满足其存在性。只从条件构造出显式公式，不能宣称反例存在。
- 在 $r=0$ 曲线上目标直线少一个参数值，不能因此判定全平面遗漏该值。[G4772](./adjacent-coefficients-20261230/missed77.md)只用多项式恢复第一个输入的矛盾。
- 把高次齐次递推一直当成真实系数会遗漏[G4809](./adjacent-coefficients-20261230/chartdrop77.md)的常数修正。[G4811](./adjacent-coefficients-20261230/columncondition77.md)保留 $2N-L=1$ 项。[G4819](./adjacent-coefficients-20261230/finitedifference77.md)先将差分移给测试函数，再丢弃小项。
- 近似平方根的误差界不能在乘 $q^2$ 后直接使用。单个短段系数需另设[G4834](./adjacent-coefficients-20261230/shortnorm77.md)的二阶差分界，跳跃之和 $D+1,2D$ 不可忽略。
- 原始复系数不享有正序列的不等式。[G4841](./adjacent-coefficients-20261230/smoothweights77.md)、[G4842](./adjacent-coefficients-20261230/exponentiallim77.md)用变动测试函数和移一格的恒等式处理复等比因子。
- 固定间距出现二重根时，[G4843](./adjacent-coefficients-20261230/fixedgap77.md)的极点数会减少。$D=2$ 的三阶非多项式部分甚至可全部消失，不能无条件约去。
- [G4846](./adjacent-coefficients-20261230/jointstatement77.md)的有限性未提供可用的截止次数。有限域样本不能补足这一缺口。

## 第七十六卷 · 失效的判据和工具更正

- [G4694](./odd-obstructions-20261230/twoshapes76.md)的两类约化都满足剩余域关系。最高次数为奇数指约化后，原次数可能更高。
- [G4716](./odd-obstructions-20261230/threesupport76.md)的半群在间距一、二、三且互素时已包含所需区间。还须比较实际系数。[G4727](./odd-obstructions-20261230/trigap76.md)在 $q=8,\ D=4$ 存在两种贡献，漏加一项会误用唯一表示。
- [G4739](./odd-obstructions-20261230/secondranks76.md)的 $q=7$ 初试中，权 43 时有 4965 行、4935 列，但秩只有 4729。秩证书用提高权以后的满秩和余下坐标检查。行数本身没有排除力。
- [G4755](./odd-obstructions-20261230/realray76.md)在 $z_0<0$ 时须取水平一。[G4765](./odd-obstructions-20261230/lastadjacent76.md)中的实轴结论要求 $m$ 实，尚不能直接用于复参数。
- 第一次整卷检查发现[TopSupport.lean](./odd-obstructions-20261230/TopSupport.lean)中 `positive` 与带撇号的同名定理都已编译，但生成打印命令时截掉了撇号，重复报告了第一个。第二个已改名 `lastPositive`，重新生成[topsupportlean.log](./odd-obstructions-20261230/topsupportlean.log)，更正后单卷再验通过。数学内容未变。

## 第七十五卷 · 更正与不充分的推法

- [G4622](./residual-poles-20261230/firstverify75.md)在十一进样本中可忽略的常数在二十九进并不为零。提取 $Z^{M-c_0}$ 后，Euler 对数导数必须加回 $M-c_0$。保留相对系数后四组重算通过。
- [G4630](./residual-poles-20261230/crosslength75.md)不能把曲线与补线当作横截。[G4631](./residual-poles-20261230/twoevaluate75.md)即使两个特殊水平相同，仍需用 $A$、$A-1$ 分别计算。[G4634](./residual-poles-20261230/twonorm75.md)的范数可能带负幂，不能补零根后再按普通多项式的端点推断。
- [G4654](./residual-poles-20261230/sevenrecheck75.md)记录一次实际失败。旧数据中同一首指数可以含不匹配的首系数。重数等式是[G4640](./residual-poles-20261230/samebase75.md)与七次条件推出的新筛选，已改正原断言并重算。[G4650](./residual-poles-20261230/logcount75.md)只对完整乘法群的光滑嵌入成立。
- [G4670](./residual-poles-20261230/centercheck75.md)首轮给 $K=1$ 的平移坐标固定正号，奇 $M$ 时会错误改变 $w$。已修正模型。[G4673](./residual-poles-20261230/allflags75.md)中的两种 $\chi$ 都需检查，[G4679](./residual-poles-20261230/twobases75.md)使用常行列式前须已有双有理逆。
- [G4682](./residual-poles-20261230/highweight75.md)的最高项成幂要求权次数严格大于 $2q+1$，不能用于等号。[G4686](./residual-poles-20261230/oddcheck75.md)的两组 Gröbner 基不推出任意 $q$ 时的结论。

## 第七十四卷 · 不足以推出结论的步骤

- [G4531](./punctured-graphs-20261230/projections74.md)、[G4542](./punctured-graphs-20261230/edgereview74.md)中 $p$ 可以为负，投影到 $z$ 的次数 $Q+p$ 此时小于一般度数 $Q$。[G4533](./punctured-graphs-20261230/specialorder74.md)的 $Q=rj$ 要用全部非零有限值都在平面中取到且不漏外部原像。若有额外有限缺点，例子给 $Q=2,\ r=4$。
- [G4549](./punctured-graphs-20261230/normleading74.md)中 $d-r+1$ 可为负。把真实外积范数当作关于 $v$ 的多项式会错误排掉材料所需的 Laurent 项。[G4558](./punctured-graphs-20261230/implicitcongruence74.md)也只能断言 $H^r$ 整除，因 $Y=0$ 已是逃逸方向。
- [G4578](./punctured-graphs-20261230/axislimit74.md)至[G4583](./punctured-graphs-20261230/axistest74.md)说明 $S\to\infty,\ z\to1$ 未必给出真正补点。$B^k$ 与 $B^k+AB^{k+1}$ 的固定轴限制相同，后者多出一个逃逸分支。须用体积比核对。
- [G4596](./punctured-graphs-20261230/firstpole74.md)刚到权 $a$ 时不能沿用开区间的严格不等式。[G4597](./punctured-graphs-20261230/terminal74.md)需要先对末层变量求导再代入 $T^{\pi^i}$，反过来会使导数消失。
- [G4605](./punctured-graphs-20261230/excess74.md)中 $\pi=11,\ n=71$ 的约化交叉式被 $(y^2+3)^3$ 整除，但两原多项式互素。初式的整除只给必要条件。

## 第七十三卷 · 误算与不适用的简化

- [G4455](./digit-edges-20261230/obstruction73.md)给出 $\pi=2,\ M=2,\ C=3,\ A=-3/8,\ A'=-25/8$ 时 $X=16/5$ 的共同根。同余单位论证中的严格赋值不等式不能原样用于二。
- [G4473](./digit-edges-20261230/short73.md)至[G4474](./digit-edges-20261230/five73.md)中，五进斜率 $3/10$ 的第二次修正可能与目标权竞争。仅查一次修正不够。[G4479](./digit-edges-20261230/smallbound73.md)还须留下两个同余同时发生的例外，不能把共同因子次数界无条件延用。
- [G4503](./digit-edges-20261230/recheck73.md)给出 $f-1$ 被坐标 $a$ 整除的例子。把环面的本原方程原样搬回平面可能多出不该有的整条轴。
- [G4507](./digit-edges-20261230/criticalgraph73.md)和[G4514](./digit-edges-20261230/graphreview73.md)修正零平移时的外积误算。由 $b^L g=bf+\kappa b$ 求导漏掉 $\kappa\,db$，会将整条被压缩的直线误认为另一个临界水平。[G4509](./digit-edges-20261230/missingvalue73.md)改查环面中像集补集的闭包。
- [G4517](./digit-edges-20261230/laurentedges73.md)不能省去 $(1+z)^Q$。[G4521](./digit-edges-20261230/pairedhole73.md)的交点也不能直接作光滑横截处理，需用[G4519](./digit-edges-20261230/localdegree73.md)的局部长度。[G4525](./digit-edges-20261230/limitingnorm73.md)只取指定的非零乘积项，不能预设全部临界值互异。

## 第七十二卷 · 未奏效的简化

- [G4383](./coordinate-support-20261230/mixed72.md)给出满足两个对合矩阵恒等式、加权次数也为负而仍有正项的一行。对多条支撑直接套用两行矩阵的符号会误判。[G4376](./coordinate-support-20261230/tensor72.md)改用加权微分。
- [G4387](./coordinate-support-20261230/twobranches72.md)中同一无穷方向可包含两个相切的不同分支。仅凭最高齐次项只有一个方向，不能认成只有一个补点。需比较正规化后各分支的投影阶。
- [G4414](./coordinate-support-20261230/residue72.md)若先在曲面上取三形式，等式两边都为零。须在环境余切空间中保留关系式的微分。[G4419](./coordinate-support-20261230/smoothproduct72.md)也需单独核对删去的点，开集同构不足以推出光滑。
- [G4427](./coordinate-support-20261230/discriminant72.md)中判别式最高次项可能抵消，直接取六次会漏掉一次、二次。[G4429](./coordinate-support-20261230/smallD72.md)用体积倍数和原底的极阶处理降次。
- [G4446](./coordinate-support-20261230/limits72.md)的模五例子表明两个偶数有限和可能有公共零点。[G4443](./coordinate-support-20261230/firstorder72.md)保留小于一的修正和两倍最低正权。若把乘数增到 $(\pi+1)/2$，原先的整块边已失效。

## 第七十一卷 · 几种不能省掉的条件

- [G4306](./quartic-support-20261230/axisextension71.md)需要沿补线控制分母。多支撑时某个因子在其他补线上的阶须先核对，不能直接沿用单支撑的 $-1$。
- [G4312](./quartic-support-20261230/fiberpoles71.md)的相对微分保存极点对和零点。只算亏格无法识别这几个点。在代数闭包中先给 $D/v^2$ 开根也会失去[G4313](./quartic-support-20261230/fifthpower71.md)的整除矛盾。
- [G4342](./quartic-support-20261230/minors71.md)的二十组里有一组首项相容。仅靠最高次子式没有排完，还需要沿删线检查一次极点。
- [G4350](./quartic-support-20261230/polecounter71.md)给出两种外积正则却仍有函数极点的例子。[G4353](./quartic-support-20261230/discretezeros71.md)两根间含整数尚不足以推出间距大于一，需要[G4354](./quartic-support-20261230/spacing71.md)的差分式。
- [G4358](./quartic-support-20261230/realwarning71.md)在 $q=29$ 时构造负轴共同根。它不满足 $n-1=(2a+1)h$。[G4365](./quartic-support-20261230/localexample71.md)以 $q=15,\ p-i=198$ 纠正三进阶的误判，必须分别计算公因数和缩放参数的阶。

## 第七十卷 · 不能沿用的推断

- **只解首项就宣称形式可积。** [G4253](./axis-contact-20261230/obstruction70.md)在 $V=YX^2+Y^3$、$m=3$、$E=1+Y$ 下给出反例。首项通过，轴由偶次部分唯一确定，奇次部分仍有非零余式。[G4241](./axis-contact-20261230/lift70.md)也不能保证指定不动的轴可延拓。
- **在权递推中假定两个参数均正。** [G4256](./axis-contact-20261230/outside70.md)涉及负参数。先用倒数对称，再用正配对权。[G4240](./axis-contact-20261230/separate70.md)的虚部论证需要额外处理非负实根。
- **把所有层都按同一个行列式求逆。** [G4269](./axis-contact-20261230/firstsystem70.md)的最后一层有 $\gamma$ 修正，[G4270](./axis-contact-20261230/latesystem70.md)中整数幂列可能全零，第 $q$ 层还有非齐次项。
- **把其他第三张图的四次下界直接移用。** [G4285](./axis-contact-20261230/smallpair70.md)中 $S^2T$ 可以抵消 $S$ 的极部，只能先推到三次。需另用 7 和 11 的整除矛盾。[G4287](./axis-contact-20261230/summary70.md)不排除单条四次支撑。
- **以一次复算覆盖所有大行列式。** [G4217](./axis-contact-20261230/degree70.md)的次数界只支持四个多项式恒等式。后续差分正性和几何输入仍各自承担证明义务。

## 第六十九卷 · 保留的错误入口和修正

1. 不可把 $\gamma=1$ 与 $d=1$ 同时作为已有自由度。[G4166](./mixed-cubic-20261230/homogjet69.md)先确定齐次次数，然后恢复 $d=0$ 和 $e=0$。在无穷方向必须读差商的最高列。
2. 对三式的差商矩阵直接要求满秩会失败。[G4171](./mixed-cubic-20261230/fivejets69.md)与[G4172](./mixed-cubic-20261230/highcols69.md)给出七个已有方向。[G4173](./mixed-cubic-20261230/eighthvector69.md)用两个泛函分离第八个方向。高次列的三阶子式不必在每个参数处非零，先在函数域证四阶子式恒零。
3. 未提出公因子时，用普通幂系数直接检查 $\mathcal D(5+i,10+2i+j)$ 会出现负系数。[G4174](./mixed-cubic-20261230/triangulardiff69.md)、[G4175](./mixed-cubic-20261230/integergrid69.md)改为核对每个公因子的正性，并对剩余行列式做二元差分。差分只在整数格点上给出所需结论。
4. 一次分母中，不能在第七层漏去 $c(n-3)J_{5,3}$，也不能把[G4184](./mixed-cubic-20261230/bothproducts69.md)里的 $E_0$ 或 $E_3$ 当作处处非零。[G4183](./mixed-cubic-20261230/excepttwo69.md)只证明它们不能同时为零，故四个乘积要联合使用。小整数处的结果式变号多次，不能从 $h=2$ 起统一使用正差分。
5. 真轴和末端 $u=0$ 的直线未必重合。[G4200](./mixed-cubic-20261230/singcontact69.md)中轴参数 $t$ 和覆盖参数 $\eta$ 相差 $m$ 次幂。奇点没有分母贡献不保证斜率非零。[G4205](./mixed-cubic-20261230/doublenodes69.md)中若少计最后的 $W$ 平移，会抛掉随根位置变化的一次项。

## 第六十八卷 · 作废推断与有条件的检查

1. [G4058](./punctured-chart-20261230/antidiagonal68.md)涉及的反对角方向可能对应有限中心。非线性底改用[G4075](./punctured-chart-20261230/reversalcost68.md)的最高方向导数，不沿用固定符号。[G4096](./punctured-chart-20261230/summary68.md)也不允许将单支撑等同于有幂次方程。
2. [G4089](./punctured-chart-20261230/scalefifth68.md)以 $A=F^{\alpha-1}/l$ 为基，$z_3=c_3/(c_0\alpha)$。再除以 $l$ 会重复归一化。[G4097](./punctured-chart-20261230/fourless68.md)至[G4099](./punctured-chart-20261230/twomethods68.md)的独立复算需保留到 $n-10$，最初截到 $n-9$ 时长度断言失败。
3. [G4091](./punctured-chart-20261230/threeeq68.md)中 $r_0$ 可以为零。消元时保留交叉乘积。[G4105](./punctured-chart-20261230/reduced68.md)的 $h=2$ 不能从一般结果式直接排除，先去掉不允许的因子 $u$。$n=7$ 时用[G4088](./punctured-chart-20261230/twocase68.md)避开负下标。
4. [G4107](./punctured-chart-20261230/extra68.md)的 $A_5$ 可以非零。把它省略会误用第二个七次式。[G4115](./punctured-chart-20261230/newminor68.md)保留 $2J_{5,3}/3$ 并计算第七层。[G4113](./punctured-chart-20261230/merger68.md)的两个残差始终相关，漏掉[G4111](./punctured-chart-20261230/gammaterm68.md)的最高次修正会错误推出 $\gamma=0$。
5. [G4123](./punctured-chart-20261230/nonreal68.md)只在比较两个区间的虚部后才取实参数。[G4124](./punctured-chart-20261230/dirichlet68.md)的边界值为零，端权仍必须计入对角项。[G4126](./punctured-chart-20261230/allodd68.md)需要同图齐次，不能仅通过删去低权项取得。

## 第六十七卷 · 易错的推断

1. [G3974](./conjugate-axis-20261230/single67.md)只有一个根时，微分方程的解仍可能含高次齐次项。不可自由更换完整展开给出的解。[G3993](./conjugate-axis-20261230/forced67.md)的第二个特殊值也不能直接删去。
2. [G4014](./conjugate-axis-20261230/parallel67.md)两个不交因子中有一个为坐标，不保证另一个平行。$ab-1$ 与 $a$ 无公共点，需用[G4031](./conjugate-axis-20261230/mixed67.md)起的环面计算。
3. [G4017](./conjugate-axis-20261230/euler67.md)一条固定线加一个孤立点的 Euler 数与两条固定线相同。忽略孤立点会读错商面的根重数。[G4027](./conjugate-axis-20261230/equalunits67.md)中两个长截面交换时，同极阶也不足以证明首项同号。
4. [G4034](./conjugate-axis-20261230/meeting67.md)和[G4046](./conjugate-axis-20261230/shortlist67.md)提醒两开集仍可共同漏点。[G4045](./conjugate-axis-20261230/fixedlevels67.md)的可约水平集必须单列 $b=0$，漏掉会错删三行。[G4047](./conjugate-axis-20261230/exit67.md)只对幂次且线性模型有效。

## 第六十六卷 · 保留四个失败判断

1. [G3942](./volume-form-20261230/sharpness66.md)的取等族有六次函数域扩张且 $I=1$。它说明只用乘积环和导子次数界不能严格改进，也不能拿它满足二次 Keller 层的条件。
2. [G3946](./volume-form-20261230/intersect66.md)中的 $2N_R$ 先扣除全部已知底线贡献。换元以后 $W=0$ 本身可能含分歧像，不能继续用初始图的等号。
3. [G3954](./volume-form-20261230/twoends66.md)需要体积比在一份赋值有极而在另一份有零。一般直线到其像双有理，不能代替这一步。
4. [G3962](./volume-form-20261230/sole66.md)中群的另一个固定点可能映到有限值。[G3966](./volume-form-20261230/twoexamples66.md)给出分母为 $\xi^2-1$ 的相容局部数据，不能根据首项微分方程把参数 $a$ 直接置零。

## 第六十五卷 · 三个不足以闭合的判断

1. [G3817](./double-model-20261230/cases65.md)给出竖直阶之和。和为零不能排除各处正负相消。要在每个中心分别核对二次正规化的分歧与交数。
2. [G3845](./double-model-20261230/truncated65.md)在最小例子出现两个平方比值，其中一个大于一。不能用实数区间去筛复系数，也不能把首项有解提升为完整行列式有解。
3. [G3883](./double-model-20261230/snormal65.md)恢复了仿射环，未确定初始平面、漏掉的曲线与体积零阶。直接套用[G3872](./double-model-20261230/fullgroup65.md)会把有限变换串的假设遗漏。固定目标根后两个圆柱的比较也要保留[G3880](./double-model-20261230/firstjet65.md)中的平移常数。

## 第六十四卷 · 三个失效的简化

1. 不相交的两个根组盘不足以控制开根的多项式部分。[G3793](./split-scales-20261230/badexample64.md)取 $N=b>2a$，在第二组中心原根式有界，多项式部分有 $N-2a$ 阶极点。[rootpart64.py](./split-scales-20261230/rootpart64.py)仅复算代数现象。应使用[G3792](./split-scales-20261230/principals64.md)的额外宽度。
2. 从双图的一次相交宽度读出的既约分母可以小于整个截断分母之比。[G3799](./split-scales-20261230/phasejoin64.md)按完整相位数 $f$ 计，而不把多个相同首项误并成一项。
3. 一般 $V$ 曲线上次数二不自动给仿射有限二重覆盖。[G3789](./split-scales-20261230/canonical64.md)可用极阶等号排除逃逸，[G3804](./split-scales-20261230/degreeexact64.md)存在短端时必须另查。即使已知正规二次模型的典范 Weil 除子平凡，双有理收缩仍可能改变竖直阶。

## 第六十三卷 · 不应沿用的推断

- 底圈轨道只在盘外群下保持。未经检验直接在商集上加入盘内经线，可能把不同轨道的片误并。[G3650](./intermediate-orbits-20261229/orbits63.md)至[G3656](./intermediate-orbits-20261229/summation63.md)只对盘外作商。
- 不能把局部高斯图上的三元组支撑除子全当作 Cartier。[G3695](./intermediate-orbits-20261229/weilpair63.md)用解消的数值拉回。光滑秩零时沿坐标轴另有贡献，删去这一项会低估费用，见[G3700](./intermediate-orbits-20261229/extrapair63.md)。
- 圆柱开集本身不能指定仿射底。[G3713](./intermediate-orbits-20261229/affineruling63.md)另列旧卷正合性与退化纤维的前置条件。
- 单纯倒推正后继的次数允许永远看不到负后继。[G3721](./intermediate-orbits-20261229/missingfinite63.md)另用两种一般纤维的次数和非空特殊纤维。倒推时也不可把零方向的空缺当成实际负后继。
- [G3725](./intermediate-orbits-20261229/seventeencut63.md)中的负差不能作为可实现的例子。十八次也没有被该步排除。尚无由高次首面计数直接推出全部猜想的依据。

## 第六十二卷 · 不可直接使用的步骤

- [G3577](./pencil-monodromy-20261229/pencilrestriction62.md)一般只读到一元方程逆根的子集。若未按[G3584](./pencil-monodromy-20261229/primitivepencil62.md)补入目标上的代数常数，不能直接取整个分裂域群，也不能对每个分歧值强制保留全部单原像。
- 仅知道盘边阶为六，不能断言出现六轮换。二轮换和三轮换可以共同给出此阶。[G3594](./pencil-monodromy-20261229/euclidean62.md)先用本原性及交换正规子群分析点稳定子。
- 有公共首因子时，仅在盘边看极限比值不能控制盘内。[G3604](./pencil-monodromy-20261229/diskgenus62.md)–[G3606](./pencil-monodromy-20261229/pointstabilizer62.md)先保证一般纤维在盘内有正次数，再对商曲线的带边界部分作亏格比较。
- 四次的配对商是辅助正规覆盖。不能把它当作源域内的三次扩张。[G3623](./pencil-monodromy-20261229/squareone62.md)的数值等价也不能直接当作线性等价。[G3624](./pencil-monodromy-20261229/vanishing62.md)限制到整个有效总变换，用消失定理提升截面。
- [G3620](./pencil-monodromy-20261229/threerows62.md)第五行不能只看经线至少有一个不动点，五标号上的双换位也有一个。必须用盘内群同时逐点固定两个标号。
- [G3640](./pencil-monodromy-20261229/tangent62.md)–[G3641](./pencil-monodromy-20261229/ranktest62.md)中的秩五不证明存在域外根，特殊直线的秩降也不证明函数域上的秩降。对重根必须先取无平方因子部分。七次混合样例说明整式的秩与真因子的秩可能不同。
- [G3631](./pencil-monodromy-20261229/rationaldescent62.md)仍允许每个域外元素的系数域都为二维。一维相对代数闭包相等本身不能当作已证 $F=L_0$。

## 第六十一卷 · 易错步骤、纠正及方法边界

- [G3542](./terminal-covers-20261229/threerays61.md) 初稿将选向写成正行列式，但两行 $(A,-B),(C,-D)$ 给 $BC-AD$，须选负。已在 `ce29d1b` 更正，并在 [G3559](./terminal-covers-20261229/edgecombined61.md) 说明。后续使用的 $AD>BC$ 本身正确。
- 不可由标号数至少七直接断言有交错群。[G3477](./terminal-covers-20261229/exceptions61.md) 的九、十标号例分别只有阶 504、720。[G3562](./terminal-covers-20261229/supportaudit61.md) 给出只有长轮换和固定片数时的非本原群反模型。
- 不可把所有底圈都置为恒等。[G3484](./terminal-covers-20261229/model61.md) 中底圈可有阶三。[G3497](./terminal-covers-20261229/redundant61.md) 证明的是可由两端轮换生成。也不能在同组图里任意独立平移。
- [G3563](./terminal-covers-20261229/twocolumns61.md) 的两个未命中行集可以不同。直接分别取两个换位乘积会暗中增加群元。需先在群内同时共轭，取平方消去成对命中，再用 [G3564](./terminal-covers-20261229/twospare61.md) 的五点乘积取回原行。
- [G3515](./terminal-covers-20261229/integerlift61.md) 中不能无条件提出分数幂。[G3546](./terminal-covers-20261229/integerzero61.md) 的根在轴外可能为零，[G3550](./terminal-covers-20261229/homderivative61.md) 的根还可能有极点。分别保留 $J/S$ 与 $V^{d-2}F'$。[G3553](./terminal-covers-20261229/linearprofile61.md) 在 $D=B$ 时不可假设 $u\ne0$。
- [G3558](./terminal-covers-20261229/contactformal61.md) 给出若删去接触阶便不足以矛盾的一组整数。单次计算不是几何实现。[G3559](./terminal-covers-20261229/edgecombined61.md) 也未将一般的最小多项式化为四面体一棱关系。
- 历史递归曾因缺少指定 Python 包路径、进程非零退出和会话中断而未能完成。已补齐运行路径，单独重算第 19 卷大矩阵并核对摘要。新一轮递归的状态以 [验证记录](./VERIFICATION.md) 和实际退出码为准。

## 第六十卷的纠错与未奏效方案

1. **在 $r=2$ 时照搬二阶位移。** 一次修正会改变后续系数，不能丢掉 [G3397](./axis-20261229/displacement60.md) 的线性项。[G3395](./axis-20261229/operator60.md)–[G3402](./axis-20261229/twomarks60.md) 另用第三个原函数。六阶时组内两次偏移相乘还可能留下分母。
2. **把同像轮换拆成独立的块置换。** 一条经线只能整体投到块上。[G3422](./axis-20261229/crossing60.md) 用指标分摊，要求四次标记之外的来源确实跨块。[G3436](./axis-20261229/blocktests60.md) 还显示失去整盘固定片后，整张图可被压到一块。
3. **在多图上直接使用单轮换定理。** [G3438](./axis-20261229/exterior60.md) 只对每图单独引用。两对互异固定标号需要四片，[G3437](./axis-20261229/smallterminal60.md) 的极限有理函数仅给三片。[G3442](./axis-20261229/detect60.md) 通过一次共轭借用移动列，再按 [G3443](./axis-20261229/isolate60.md) 的指定顺序取交换子。
4. **把所有块内作用视为循环群。** [G3455](./axis-20261229/groupchecks60.md) 的非正规模型说明有限群条件不够。还需使用几何输入。只在 [G3454](./axis-20261229/smallkernel60.md) 的指定最小性下调用 G345。
5. **在共线棱上预设所有商为多项式。** [G3461](./axis-20261229/doublecost60.md) 的双根使部分商有极点。[G3464](./axis-20261229/logarea60.md)–[G3467](./axis-20261229/arbitraryedge60.md) 改用有理对数微分和不同素因子的实际重数。若只保留弱上界，[G3468](./axis-20261229/edgecheck60.md) 的二十一组等号数据无法靠该比较排除。
6. **把不同输入的检验混用。** [G3469](./axis-20261229/axisreview60.md) 的两个单位不一定同时取到，[G3470](./axis-20261229/hessianreview60.md) 的 Hessian 奇异时梯度阶可失控。[G3471](./axis-20261229/homogeneousreview60.md) 保留齐次次数的校正，[G3472](./axis-20261229/phasereview60.md) 区分固定频率和固定幂参数。

## 第五十九卷的纠错与未奏效方案

1. **只对一个初值使用极点比。** 这不能证明本原格关系。[G3334](./five-terms-20261229/facecritical59.md)–[G3335](./five-terms-20261229/radial59.md) 对每个提升分别解变形方程，保留有限核中的单位根。
2. **把两支首项相同当成可共用全部级数。** [G3341](./five-terms-20261229/twoends59.md) 还需要同一不可约提升支配同一个多项式参数分量，在目标光滑模型上只有一个无穷地方。
3. **以不同点的数目替代交数。** [G3349](./five-terms-20261229/nilpotent59.md) 的梯度代数只有一个几何点但长度三。[G3346](./five-terms-20261229/cubic59.md) 在商以前求导，再将系数模交点理想。只对商环恒等式求导会丢失信息。
4. **把正次数三项的商全部当作轴因子乘积。** 这个初稿判断错误。[G3357](./five-terms-20261229/endpair59.md) 的式 (3357a) 说明 $h=1$ 时轴外零因子仍可贡献 $k-h,n-h$。[G3358](./five-terms-20261229/feworders59.md) 只在无轴外零点时使用原四项化简。[G3359](./five-terms-20261229/positive59.md) 和 [G3364](./five-terms-20261229/firstdegree59.md)–[G3365](./five-terms-20261229/integerout59.md) 另处理余下情形。
5. **把代价一的端点也当作被整轴整除。** [G3378](./five-terms-20261229/fouractive59.md) 中该端点可能在另一分量阶为零。[G3379](./five-terms-20261229/othercolumn59.md) 先在需要整轴整除的情形证明该轴只有一个实际阶值。
6. **把光滑首项的微分上界直接用于奇点。** [G3384](./five-terms-20261229/formalorders59.md)–[G3385](./five-terms-20261229/tworanks59.md) 重算梯度损失。只有 Hessian 非退化、根方向高次矩满足所列条件时才可使用相应界。三点共线时这一条件必须重新检查。

## 第五十八卷的失败路径与更正

- [G3208](./contracted-lines-20261229/smallwedge58.md) 中 $J=V/D$。初稿漏掉 $V$ 后得出的 $p+q\ge2d+2$ 是错误的。完整外积只给 $p+q\ge2$。该分支改由 [G3212](./contracted-lines-20261229/dualexclusion58.md) 的共同根整除处理。
- [G3236](./contracted-lines-20261229/monicsecond58.md) 中 $U$ 提取 $Q$ 的幂，$V$ 提取 $P$ 的幂。初稿的 $P^{rk/n}$ 需改为 $P^{r(n-k)/n}$。在 $k=n$ 时检验可立即看出差别。
- [G3272](./contracted-lines-20261229/correctedmoment58.md) 的二阶位移和不能设为零。$r=2$ 允许保留 $D_1u$。[G3275](./contracted-lines-20261229/nextcoefficient58.md) 的旧标题误称三次曲面。$v^3w$ 在 $(u,v,w)$ 中总次数四，固定一般 $w$ 后才是平面三次纤维。G3276 的二重覆盖和两个无穷点仍针对纤维。
- [G3285](./contracted-lines-20261229/blockdeficit58.md) 的支撑条件不能从同像轴的总分歧量推出。横截四次轮换的乘积未必保持分块。单个换位的端点轨道也不能套用到几个换位的乘积。
- 把 $P,Q$ 换成正整次幂后，轴上的导数可能不为单位。固定参数会出现[整条重根轴](./contracted-lines-20261229/twokinds58.md)。一般参数的一个解恒落在轴上时只能给固定点。判别式可能[恒零](./contracted-lines-20261229/degreegap58.md)，不能由此将外积中的 $T$ 置零。只知道某个根号可以提升，不能推出所有相位都可以提升。
- 中间方程的判别式可能混入正规化后消失的碰撞。[G3313](./contracted-lines-20261229/tracedescent58.md) 必须先将非零幂根倍数降回原域。[G3317](./contracted-lines-20261229/factororbit58.md) 中不可丢弃非最小方程的轨道因子。
- [G3327](./contracted-lines-20261229/mincheck58.md) 给出重复端点时未经修正的最小值规则失效的例子。五项时矩阵核不再为零，四项时的可逆性证明不再适用。

## 第五十七卷的失败路径与边界

- G3075 的负幂空档不能由取多项式部分替代。若 G3077 的余项仍依赖 x，对 V 求导就会多出一项。仅凭各分量分别给出的数值数据也不能取得共同的平面多项式。
- 不得把局部单值群的传递性延伸到所有伴随曲线。一般点的全分歧不足以直接使用商点回路，G3146 先核实纤维只有一点。G3182 显示多个简单极点时 b₁ 不一定模 p 余一。
- G3151 的二阶矩依赖次数损失。W=3、n=2、r=2 时该损失不足，直接套用 G3156 无效。取若干偶数作互素性检验不能替代相位证明。
- 有理自由项的极点要按齐次化后一阶差计。所有有限极点因子都须在 G3164 中保留。不应把 Q 的部分因子 Q₁ 与整个 Q 混同，也不能默认包络每个幂根都能来自同一张源片。
- G3178 的 S 往往有零因子，使用原目标时的常数结论会漏项。G3180 中 w=P/Q 是 P²−w²Q²=0 的真实解，因此将结论加强为两个幂的子域中必有解，或断言完全无解，都不正确。只排除新增有理根。
- G3172 与 G3180 都没有证明任意有限扩张中必然出现特定支撑的关系式。用本原元定理代替这个缺失的步骤无法闭合一般证明。

## 第五十六卷 · 已定位的错误与限制

- **错误推断已修正。** [G3034](./local-fibres-20261227/nodechecks56.md)给出各 J 都为一、总和为四、e 为二而 J 为十的整数输入。仅凭符号、整除不能推出 e 乘正贡献至少为 J。该界来自实际有理函数的次数。脚本保留违反次数界的输入，分别统计。
- [G2964](./local-fibres-20261227/torsionfamily56.md)、[G3043](./local-fibres-20261227/unboundedratio56.md)表明首多项式的公共幂、零极点重数公因数和曲线上函数的开根不宜互换。[G2967](./local-fibres-20261227/signsample56.md)提醒传递的正规子群仍可留下非平凡商。
- [G3054](./local-fibres-20261227/patheproducts56.md)允许相乘的是互不相同的指数。同一指数在多个根出现时只取最小公倍数。[G3056](./local-fibres-20261227/fourbase56.md)说明相同指数可以有不同斜率。
- [G3038](./local-fibres-20261227/sufficiency56.md)只解决允许选择位置的单层方程。由此不能认定给定位置可用，不能推断两张首面可拼接，也不能把 [十七个四元组](./local-fibres-20261227/slopetable56.md)当成十七个反例。有限检查没有取代全称论证。

## 第五十五卷 · 失败方案与限制

- 只解逐层有理原函数方程不能保证在全部有限点正则，也不能保证展开截断。相反，只用 G2835 一侧次数界，余核相容检验会自动满足，见 [G2839](./laurent-moments-20261227/automatic55.md)。增加计算层数本身无助于排除。
- [G2814](./laurent-moments-20261227/three55.md) 中的分裂表明固定轴像可以有多条高次普通伴随。柱面不满足原平面的正则性。G2818 直接排除该族参数的有理代入，不能从柱面构造宣布反例。
- G2875 不能把同一截断的每个单根各算一图。[G2882](./laurent-moments-20261227/twoloops55.md) 中绕小盘给 h/d 条轮换，返回中心的参数圈才有整轮换。把两者混用会错误地排除分组。
- G2892 程序首版把商前表示数传给商后加和，断言检出后已修正。G2891 的平方整除不迫使 D₀ 大于一，更不排除所有域次数。

## 第五十四卷 · 失败方案与限制

- 经线位移总和相同不保证闭路位移同步，见 [G2579](./synchronized-blocks-20261227/example54.md)。实际同标号提升另用几何分裂和标号运输。把不同路径独立改写为共轭经线会丢失同步条件。
- 只有整轮换正规化时先得到核不变，恢复自然标号还要检查 G2638 的指定共轭。没有证明任意传递覆盖都带这种整轮换。
- 局部大参数盘和常系数对数外积不足以迫使增量为零。[G2693](./synchronized-blocks-20261227/unbounded54.md) 可实现任意增量。连零高度的分子也不能消去全部极点，见 G2695。对首式直接套 G2696 会漏掉整个第一坐标的后续项。
- 不要由一个特征模素数的等式断言系数只差符号。G2699 还使用相反特征。G2702 对第二列的 Q 幂逐次计数，不能无故删掉。G2704 的较宽候选会多保留六处，见 G2707。
- 固定分组数时，第二个素数可变，G2724 只对 Y 和 Z 使用固定素数集合的整性。没有证明 G2720 的消元可在任意长度启动，也没有由有限检验推出所有分拆成立。

## 第五十三卷 · 失败方案与限制

- [G2518](./affine-sections-20261227/sixth53.md) 否定在任意横截指数下均有 b_P≥μ−e。严格保留低指数假设，改用 G2519 的全局差商处理最低权。没有据此否定两图系统的全局结论。
- G2473 的低层必要条件误收 r=2、u=−3、x=−5。特殊纤维能排除此零平移。G2464 的剩余代数可能有零因子，误差不为零不足以排除各个远标号，必须检验为单位。
- G2527 的特殊纤维上缺一次项时，两个素因子的不同格可选择不同方向。零一格只给局部周期，未必有全局周期。G2529 的变形关系是额外必要条件。模一个素数奇异也不能推出有理矩阵奇异。
- 对任意分块，块稳定子可能扩大商像。G2539 只沿正规轨道递归。G2556 的不变比例在第一个不动字母加入时下降，必须另算初值。G2559 的不动划分允许整个块运动。只看单个固定块会漏计。
- G2566 要先按核去重。不可把一套商的亏格下界逐块多次扣除，也不可对不同目标盘直接相加片数。G2560 对单次分裂缺少输入。

## 第五十二卷 · 失败方案与限制

- [G2434](./far-orbits-20261227/correction52.md) 记录 G2360a 初稿的行列式指数错误。用每行相同界相乘多出因子二。已逐列估计，保留原来的较强结论。
- 只比较置换阶不能识别分歧不足。阶为六的三轮换乘不相交的换位，指数只有三。G2409 的两倍系数在直积传递作用中达到。G2411 的严格次数上界在无序点对作用中失效。
- 抽象群有给定商不足以使用支撑估计，须经考察轨道的实际置换群满射。有限经线的列表还要加入边界经线才能在球面上使用 G2423。对单次分裂，商曲面亏格为零，G2422 不能给正的下界。
- 路径算法只能保证存在一条合适轴。整数模型中其他末线可以违反上界。对固定 v 的三阶迹，重复取点只在提升为乘积曲线恒等式后有效。不能在实际标号上先令若干点相同。$m=3$ 时不能直接删掉 G2395 的一次项。

## 第五十一卷 · 失败方案与限制

- G2220 在 D(1)=0 时不能约掉该因子。G2231–2233 只能留下满足严格阶界的较晚差分。G2244 在厚点的零阶低于 K−1 时不能只取最高幂系数。
- G2249–2265 的初次非对称项可能只在有限精度可见。G2267 须取真实换元第一个非零项，且先证明 G2266 的范数非零。G2269 不推出最低指数为一。G2277 不允许把一般点上的分离性直接特殊化。
- [G2284](./mixed-traces-20261227/transfer51.md) 在子方向内不能直接代入外圈反演。G2293 必须使用分裂深度的整除条件，只有接触矩阵时存在 [G2316](./mixed-traces-20261227/computational51.md) 的两叶反例数据。
- [G2299](./mixed-traces-20261227/assemble51.md) 需要先剔除每个子盘外的简单支。各子盘在同一基点上的活动标号可以重叠。G2306 的局部循环旋转未延伸为整个平面的代数变换。
- G2307 的限制像不直接产生固定补集的置换。G2309–2311 给出阻止孤立所需的同步条件，群阶、临界值集与经线阶相符仍不足以证明同步。

## 第五十卷 · 失败方案与限制

- [G2211](./boundary-orders-20261226/rouche50.md) 对 (N,n)=(2,6) 与 (9,6) 均找到单位圆内非平凡根。不能用模长大于一替代 G2191 的范数和素位论证。
- [G2188](./boundary-orders-20261226/excludeb50.md) 的原函数作差时，已知端点在 t=0 也可能有极点。只计未知端点会低估上界。
- [G2193](./boundary-orders-20261226/remainder50.md) 中插值点虽然互异，差可能具有很高赋值。直接把 Vandermonde 行列式视为单位会丢失分母。改用整首一多项式的余式。
- [G2205](./boundary-orders-20261226/common50.md) 对合固定点可有三重根。只考虑两个不同原像会漏项。
- [G2208](./boundary-orders-20261226/traces50.md) 的迹需要同时控制所有支。混合分量有近支贡献，另一像也没有相同的首次非整幂保证。
- [G2175](./boundary-orders-20261226/descent50.md) 要区分开根后的周期和原图周期，零方向需单独处理。G2216 的两条目标像中可以有一条来自原平面直线。

## 第四十九卷 · 失败方案与限制

- [G2037b](./axis-defect-20261226/generators49.md) 的二重轴中，来自 z 的整个理想在模参数后为零。不能把任一正规化基的补向量都选为原幂零理想的元素。
- [G2048](./axis-defect-20261226/kernel49.md) 表明两交环的自然比较映射可以不满。只计算核会漏去余核。G2049–2050 四支例的损失无法分配给固定的逐对权重。
- [G2098](./axis-defect-20261226/subsetcheck49.md) 的单光滑轴例中，十条短支与厚轴逐支交长和为 50，整组交长为 42。单独处理一条长支也不能把长支总交长对半分。
- G2058 的共同远标号须加 β。G2078 的首值常有多片，略去尾部分裂会算错 G2081 的 Milnor 数。G2072 的一次支计数不能移到秩零点。
- G2103b 所剩周期通过所有 s<p 的一阶检验。G2109 先选最小变化频率再约去高位。G2115 没有在剩余环直接相除非零分圆整数。二阶变分只适用于特殊化附近截断恒等的情形。

## 第四十八卷 · 失败方案与边界

- [G1965](./slice-differences-20261226/defect48.md) 的四线删一例给 τ=2，而逐支最低阶之和为 3。把两者相等视为普遍公式会多算一。把厚轴先约化又会在 [G1966](./slice-differences-20261226/thick48.md) 少算 h(e−1)。
- 真分裂只是特征层的一部分。只数真分裂会遗漏普通提升。异支的零首值可能有[较短周期](./slice-differences-20261226/shorter48.md)，把它和非零首值统一处理会改变周期表。
- [G1999](./slice-differences-20261226/progression48.md) 中不能从一个因子的最大阶直接断定乘积的最大阶。G2001 草算把 d=17、t<d 的统一下界记成 2400。精确检查发现最小值介于 2003 和 2004，定稿改用 2000。
- 在模 q 的分圆环中不可随意除以非零元素。[G2005](./slice-differences-20261226/nonconstant48.md) 先去掉常数坐标，再只消去素域中的非零标量。[G2015](./slice-differences-20261226/bounded48.md) 在纯方向上须先取差再除以 P。
- 辅助素数集合非空通常不足以证明 [G2012](./slice-differences-20261226/ratio48.md) 的全群生成条件。九例与充分大结论分开验证。G2007 的有限满秩现象不能外推。

## 第四十七卷 · 失败方案与边界

- [G1877](./terminal-pairs-20261223/radial47.md) 的径向方程只在首式相同时才使用。非对称端点不能无条件照搬 G1846。
- [G1902](./terminal-pairs-20261223/precision47.md) 有一次最低赋值系数为零而下一次又非零的实例。一次消失不足以停止递推。渐近阈值未知，未证明二百万以后的每个高度。
- [G1907](./terminal-pairs-20261223/product47.md) 中约化后可能有零因子，须用整数系数上界或独立基展开。[G1926](./terminal-pairs-20261223/mixed47.md) 的混合差需控制四项，不能复用两项的跨度。
- [G1920](./terminal-pairs-20261223/touch47.md) 反驳只凭一阶变化即可分离所有短截断的断言。前六个幂和与一阶变化完全一致，[二阶](./terminal-pairs-20261223/crosscheck47.md)已不同。这对子集没有给出无限参数族。
- [G1931](./terminal-pairs-20261223/audit47.md) 强调，排除无限多个参数仍可能剩下实际参数。固定分裂图的一元方程无法单独解决一般猜想。

## 第四十六卷 · 失败方案与边界

- [G1793](./critical-axis-20261223/tail46.md) 指出半整数幂的尾项会返回多项式部分。整次消去的矛盾不能直接外推。
- [G1814](./critical-axis-20261223/cosets46.md) 有不同子集共享低次截断，须比较变分。[G1840](./critical-axis-20261223/degeneracy46.md) 给出删去公共部分后无剩余公共元素时的整族解。
- [G1825](./critical-axis-20261223/asymptotic46.md) 没有有效起点，不能与百万以内的有限计算拼成全称命题。无限参数投影的论证不排除单个正参数。
- [G1836](./critical-axis-20261223/padic46.md) 先用完整陪集保证提升后幂和精确相同，才能除以参数差。仅有模素位相等不够。

## 第四十五卷 · 失败方案与修正

- [G1698](./odd-moments-20261222/limits45.md) 仅取末项可能错过空缺内的非零系数，三阶根也不能直接套用第一种三进伸缩。
- [G1731](./odd-moments-20261222/actual45.md) 给出分裂重数无界而长度为一的多项式芽。G1732 指出两向求导在第 e 阶已有非零差。
- [G1738](./odd-moments-20261222/rows45.md) 的有限表不能排除所有 v≥2。G1724 的例外与 G1709 的分裂不能等同。
- [G1749](./odd-moments-20261222/residue45.md) 说明给定首式与整除可构造局部解析解，却不能保证固定第一函数和体积时有解。对不同点使用 G1750 必须各减本点轴值。

## 第四十四卷 · 失败方案与修正

- G1610 在 N=6 的清分母估计可能只给常数，需另查二次式整除。G1634 有共同零点时先处理极点。
- G1642 不可无根据地删除早期非整幂。G1646 第二种图的移动坐标无单根，要合并首边的三倍整性和后继的四倍整性。
- G1660 三重组只能先令总和为零。G1669 两个四重组的第八层仍影响二次主部，遗漏会改变抵消方程。
- G1673 中若只用三次根及其平方，最后矩阵的试算秩为 25，无法固定 26 个未知数。补入四次幂并在九次域内直接核对。见[复核边界](./linear-center-20261222/losses44.md)。

## 第四十三卷 · 失败方案与修正

- G1547 的模十一约化丢失最高两项，不能证明原五次式不可约。改以四十三核对次数和不可约性。G1548 等号时若忽略有理函数的导数会产生错误整除。
- G1551 的四次因子一行不能增加总次界。G1565 的两个三重根组确实允许抵消。G1566–1568 改用两次最高式消去。
- G1574 的模素数代入必须先检查主元。G1576 的负三次系数随参数变化，G1579 中也须保留移动中心。
- G1592、G1600 在零附近不能约去可能为零的因子。K=1 时不能沿用一次以下的首层平移。详见[复核记录](./remainders-20261222/checks43.md)。

## 第四十二卷 · 失败方案与修正

- G1453 的两条临界截面无法沿用单一四次幂的旧障碍。有限域内搜索到一个点也不能代替分歧表给出的类数上界。G1464 先限制到分母可逆的子环，再传递非零子式。
- G1492 中将四个额外方向全部保留会引入可积列，必须先减去两个有理导数。G1495 的第一项非零需要终点次数缺口。
- G1515 的一次项若少用宽度零处的唯一性，迹分子可能二次。G1519 只看分裂前的六重圆盘无法得到总次七的界。G1520 中最高项本身是平方，不能照搬单因子矛盾。
- G1522 的除法要求明确的负幂余项界。G1525 的单独取整仍容许三次余式，须结合微分计算排除。G1529 只能独立复核计算实现。

## 第四十一卷 · 失败方案与修正

- G1342 的高度次数与固定第一点的覆盖次数不能交换。G1353 每个互素首阶产生的共轭团都要计数。无穷中心相同不足以判定两条像相同。
- G1396 的九十九维矩阵不能整体除以最高系数。须限制到两维不变子空间，再以转置块检验左评价向量。G1414 的正性样本不足以归纳。
- G1426 左端与右端需沿同一支开根。预先减去临界幂会破坏 G1427 的有理性。真分裂的下降不适用于单根平移和低重根。G1439 的八次短边不能省略内部节点。G1443 的取等条件不能以向上取整后等号代替。

## 第四十卷 · 失败方案与修正

- G1256 的积分常数不能在次数整除时直接取零。G1263 的三元模型未必正规，判别根不一定给真正分歧。G1279 不能把域交平凡当成线性无交。
- [G1295](./action-20261222/det40.md) 的外积换序在初稿中漏掉负号，已改正。有限根的阶数不受影响。有多个径向分量时 G1300 的首项不能任取一个分量替代全部根。G1310 遇到轴因子必须分开检验。
- [G1316](./action-20261222/binary40.md) 的一次系数项需查二进加法进位。G1314b 固定原点，不可在平移后沿用。G1329 模素数得零不能判定有理函数在圆分域为零，c=19、阶 35 在模 281 得零，改用 421 得非零。
- [G1327](./action-20261222/endpointmom40.md) 遇 η=1 全部退化。只由若干低次项对称不能推出整个映射有对称性。

## 第三十九卷 · 失败方案与修正

- [G1179](./critical-20261221/first39.md) 不能先断言最小阶的首个负幂系数非零，须同时留两个相邻位置，再用 G1183 的一次传递。两底值时 G1164 的次数严格性也不成立。
- [G1195](./critical-20261221/fourth39.md) 的导数不能直接把 J₂ 换成 x²。G1215b 消元时第一式贡献 −b²，完整结果是 (1+λ)b²=(3+4λ)j₀。用乘法行列式固定 G1205 中范数的符号，另与降次后的结式核对，避免交换奇次数多项式时的符号混乱。
- [G1222](./critical-20261221/slopes39.md) 的横向极阶斜率未必为正。先取纵向导数，再比较首系数。若极点处降阶，不能默认分母仍有预定极阶。
- [G1237](./critical-20261221/moving39.md) 中固定高度的 Laurent 展开不能未经估计用于高度也变化的极限。G1246 的首一模型不保证正规。带极线的有理式也不能用多项式不动点结论排除。

## 第三十八卷 · 失败方案与修正

- [G1087–1093](./moments-20261221/four38.md) 否定所有有限处系数必正则的推广。只有未分歧的断言足以用于一次分量。G1115 否定把严格界中的二提高为任一更大实数。
- [G1113](./moments-20261221/extra38.md) 说明开根后只数无重根首式会漏算。八次模型在零上的总次数为十九，无重根首式只给五。G1108 要保留不同尺度之间的偏导误差，G1124 不能删去非退化条件。
- [G1141](./moments-20261221/constant38.md) 给出维数 h−1 的恒值族，不能假设整个代数集纯二维。G1156 的缩放只控制齐次数据，特殊纤维连通不能代替一般纤维的验证。
- [G1152](./moments-20261221/gamma38.md) 的开根坐标下不能漏掉第二坐标的变化。投影分歧不表示分量奇异。G1155 的一般纤维次数也不适用于全部自由系数为零的特殊纤维。

## 第三十七卷 · 失败方案与纠正

- [G1039](./germs-20261221/earlier37.md) 纠正新旧结论的范围。一般投影的局部树构造早已有之。对非一般投影，单有子簇重数和旋转同余未必通过 G1020。中心位置还要计入共同平移。
- 非本原情形下，G1048 给出复合参数的移动方向，不能作有限长度相乘。在 G1060 的三次例，即使 d=1 且对全直线有限，矩曲线也可约。G1059 的总长度不必来自同一分支。
- [G1062](./germs-20261221/integral37.md) 必须取两个根上的原函数差。恰有简单极点时，首式的有理解并不自动矛盾。未中心化时 G1065b 给出有理系数带极点的直接例子。
- [G1074–1075](./germs-20261221/bezout37.md) 在除去 B 后仍须减去四个例外点的交数，再按有限自由换底次数还原。普通总次数和标准基的高阶试算过慢，改用权 2、3、4 及连续四阶为零的停止条件。三种算法共用前端，未视为完全独立的证明。
- G1079 中的无极点区间不能照搬给公共三重根。G1026 两层式的首个非整幂可能较早。G1067 的单值群也不能替代原映射在平面上的单值群。

## 第三十六卷 · 失败方案与纠正

- G939 的有限权矩只处理指定 m。G944 已给出整族退化解，不能要求满列秩。G973 即使有一个非零子式，仍须处理未入选的五列。
- 单底值的多个无穷图合并时，等重情形的[距离表](./lines-20261221/rotation36.md)对一份与两份的分离不适用。G958 不能给第二组直接加五阶根距，须吸收二次偏差。
- [G982b](./lines-20261221/collision36.md) 在重临界根分裂时给出临界值阶 3/2。不能把 G980 中的整除推广到每个重根。仅在 r=±1 取值会落在行列式零集，不能用来排除 G990 的对称性。
- 反向端的负幂对第三次下降已经有贡献，(992) 含另一端的一次系数。独立核对时曾在第二阶算子中漏掉 A²，已从原式校正，见 [G1002](./lines-20261221/audit36.md)。第四阶的两种残差还相差上一项的倍数，不能直接判为不符。
- 在有限域上单独得到行空间中的一个向量，不保证特征零成立。G996 逐步使用整数多项式行组合，约整行因子时另查其全部相关整数零点。

## 第三十五卷 · 失败方案与界限

- [G874](./single-20261221/nondegenerate35.md) 的留数配对非退化只保证测试因子在交环内。没有证据表明它总能取自目标子代数。二项截断的常数留数在指数不整除 k 时可自动消失。
- 两个全局计数都依赖 [G882](./single-20261221/local35.md)。在单零点按一个额外极点估计会失去矛盾。右端的幂分给两条直线时，直接沿用 G881a 没有依据。
- 多个无穷中心不能共用单中心的权界。u=3、M=3 时的二次插值留有常数自由度；直接保留 b=0 作[有限域消元](./single-20261221/formal35.md)，偶数 c 的除数会不可逆。另用幂和排除这个对称构型。对 n 偶数时的 (920)，素数二必须单独平移检查。
- G922 的第 59 权尽管余列为零，γ 的四次幂却在第 60 权。须核查支撑或继续消元。有限矩阵不能推出无限族无解。

## 第三十四卷 · 失败方案与更正

- [G804](./six-20261221/axes34.md) 在亏格式中是 6c∞=3−9+S∞。若误用 S∞=3+6c∞ 会错误删去两种极轴图。两条不同的极轴没有共同的高阶中心，不能直接套用 G807。
- [G828](./six-20261221/scope34.md) 展示单用总次数表无法排除五次参数的三重方向。二重方向的平方差落在 V_{p+1}，不应擅自改用 V_p。
- G836 的三次和四次线性系统奇异而相容，未产生排除。G837 临时放宽 γ 仅作必要条件。[G844](./six-20261221/vanish34.md) 需要先按 v 的符号区分半整数幂。G845 的 N 在 r=1 不能提前丢弃。
- [G852](./six-20261221/quintic34.md) 的最高五次式在 r=2 可约。只取一个模根不能覆盖另一有理因子。G857 的指数二子域本身不排除非本原情形。

## 第三十三卷 · 失败方案与更正

- [G776b](./rotation-20261221/contact33.md) 原先把单根的 R s 无条件当作整数。零首根的轨道长度可以是一，n=7、ℓ=5、J=14 时有 G=z(z²−1)³ 和满足方程的 L，而 R s=−5/2。改用既约分母 d/d_i。G782、G786 用 G776a，不依赖错误条件。
- 母图某条开根展开未必可代入子图。[G778–780](./rotation-20261221/product33.md) 改用全部不同旋转的乘积，在新图比较因子。首个高重根的单步表不可直接代替合数 B 的全部树。
- [G772](./rotation-20261221/outside33.md) 的混合样本阻止将 G793 外推至外侧。[G794](./rotation-20261221/mixed33.md) 消去一个系数后仍剩两个尺度同时取等的端点。
- [G792](./rotation-20261221/puncture33.md) 返回 Keller 平面后，直线缺少一点，不能使用要求整仿射直线的引理。对平方行列式省去 (791) 时也未得到平面多项式。
- 验证器曾把定理名称中的 second_error 误识别为错误信息，已更名并复跑。以逐条声明的真实输出及退出状态核对。

## 第三十二卷 · 失败方案与更正

- 固定 H 的无穷展开中两份首项可以相消。[G692](./trees-20261221/face32.md) 另取 H 为一般常数乘 U 的负幂，才可确定判别式的整条最高面。
- (714) 的路径分子为一，(713a) 的分子为累计行列式。枚举程序初版按枚举代价排序而触发前缀断言。改为沿链排序后通过。同一位置有多个分量时仍逐项保留。
- (740a) 中守恒量是 ρ+k s。早期文字与两步测试把 k 乘到了 ρ 上，样本 B=4、ℓ=2、k=3、S=5、下一重数二即报错。已用原坐标缩放重新推导、改正文与代码并重跑。严格上界 (744) 使用的比值与正确式一致。仅首轮有 ρ=B(D_b−s)。
- 前几卷的个别入口把 G489 与非固有值集和单值群并称为同一问题。核对[原文](./widths-20261220/length25.md)，G489b 讨论所有首坐标的递推首次归零长度。非固有值集与拓扑单值群另列。

## 第三十一卷 · 失败方案与限制

- 不同底值才可直接用 (667a) 的单根限制。底值相同会出现[二重最高系数](./split-20261221/triple31.md)。二次投影此时要重证，不能在重根上套用单根提升，也不能默认两张图的常系数截断相同。
- [G674b](./split-20261221/period31.md) 的半整数端点未必闭合。n=3 时端点差模 ρ²−ρ+1 为 12−24ρ。唯一性定理另用雅可比子式。
- [G681c](./split-20261221/second31.md) 说明指定 χ(Y) 后根集可能不再对旋转封闭。一个常根时也不能把早期系数的线性无关性从二次函数域直接传到剩余域。
- [G683](./split-20261221/balance31.md) 的次数和含 k−z_* 的有符号贡献。没有一般性证明 z_*≤k 前，不可一律舍弃。
- 第二十九卷原 previous.log 第一行记录了 relations-20261220 而应为 vertical-20261220，对应摘要也隔了一卷。影响第二十九卷起的 --previous，不影响单卷计算或数学推导。已保留原件、修正引用并复算。仅有单卷常规检查通过，不能断言全部递归记录一致。

## 第三十卷 · 失败方案与限制

- G602 只对不交曲线精确，不能拿两条不同轴的结式代替[同一轴判别式](./discriminant-20261220/finite30.md)。必须删去对角并计入局部附加项。奇重原点还有 1−1/k。G636 的同余间距估计要求 N_i 为整数。
- [G634](./discriminant-20261220/matrix30.md) 的差向量论证不能把多重分量的复制图直接当成独立分量。极端矩阵另有同组根首系数，漏掉会改变 (640a)。
- [G622](./discriminant-20261220/frobenius30.md) 给出特征三解，阻断把 l=3 的消元直接外推。余式的解还需检验原点和提升。G631 得到的若干右端未同时解出 U,V。
- G647 只完成 G593 情形 I 的次数归约，二次分裂情形和更高投影次数仍独立。

## 第二十九卷 · 失败方案与限制

- [G577](./reconstruction-20261220/residue29.md) 给出在任意右端下，B(0)=0 时只验证奇次递推仍会漏掉留数的例子。
- 只看单个二进首面不足以控制整个次数，三进外侧比较须保留大常数和等号。特征三枚举不足以排除代数闭包的点。[G592](./reconstruction-20261220/faces29.md) 证明两个单位理想，扩至 l=3 的直接消元运行约三十分钟处理器时间后停止，无结论。
- [G604](./reconstruction-20261220/squares29.md) 排除第二个有限根，没有由此推出辅助微分方程只能有一次解。求同一曲线的判别式也不能把 G602 的不交条件去掉。
- 不能将等号平面性用到 B>mr+1，也不能由 G608 的充分条件宣称已处理所有几何候选或已有反例。

## 第二十八卷 · 失败方案与限制

- [G548](./vertical-20261220/nodes28.md) 只能推出 N 不整除 v，不能改写成互素。奇重端点 k=1 也不能套用 k>1 的唯一切向。
- [G554](./vertical-20261220/nilpotent28.md) 的首项消失不等于整个导数消失。三次伴随系列中首项三步遇零，实际纤维次数为 3K。
- [G564–565](./vertical-20261220/index28.md) 的同一首系数需重复 a 次。奇点处曲线交数须除循环群阶，不能将 T 的次数直接当作 P₀ 的次数。
- [G561](./vertical-20261220/weighted28.md) 的 γ 系数必须保留 −3γwB² 的贡献。模素数恰好变零的 b 行不一定在特征零也为零。只有目标权的单项式全部消失还不够，需核对每个 γ 支持能否生成该权。两种秩程序共用方程，另做了单变量求导核验。
- [G566](./vertical-20261220/divisor28.md) 的整除只得 C=g，不能先令 C=1。[G571](./vertical-20261220/residue28.md) 的留数消失只恢复 Laurent 环中的偶次部分，仍须检验负幂与其余方程。

## 第二十七卷 · 失败方案与限制

- [G525](./relations-20261220/product27.md) 的多个组可给同一个齐次因子，要按覆盖次数和增长率合计再除中间扩张次数。最高权项来自一个组时，不能先断言关于 H 首一。
- [G526](./relations-20261220/both27.md) 的 n=pq 边界允许一个取整上界多一。脚本已修正。单用亏格也不能先排除 m=1，排除需要收缩分量的重数。
- [G543](./relations-20261220/collision27.md) 的 p=7、q=5、m=3、c₂=1/5 使两个参数支同取 (1,1)，去平方前的判别式会把自交也算入。相同整数参数还允许其他系数根。
- [G534](./relations-20261220/odd27.md) 的一个终式根不等于一条收缩曲线。不同底值可聚到同一首根。G540 的 Y 在源上有分母，不能把中间坐标直接当作原平面坐标。
- [G536](./relations-20261220/paired27.md) 中两个相同因子给恒零极限判别式，不能沿用两个不同一次因子的 j 上界。

## 第二十六卷 · 失败方案与限制

- [G491](./remainders-20261220/chain26.md) 说明核与像可有非零交，[G516](./remainders-20261220/limits26.md) 给出梯形内长度任意的非常数右端。不能据此判断常数一。
- 先按 x 插值需要已经证明 x 次数小于 a。短边反向除法中的常数商也不可漏掉。G499a 的微分代价只在极端使用，有限根另证。
- [G505](./remainders-20261220/quotients26.md) 的远组估计对非常数项严格。没有额外间距不直接保留常数项。两组算例只核验局部除法。
- [G513–514](./remainders-20261220/exclude26.md) 需要分母分析和任意底值的横向比较，不能从一个一般纤维有理直接推可逆。高次代数关系还有额外的分歧因子。
- G515a 的总和使用 A。若只知最大增长率来自某个高重根，不能在整个式子中用它的局部重数替换 A。

## 第二十五卷 · 失败方案与限制

- 低重根处的原直线进入固定横盘，处在 z=0 且 u 非零。它占片，不能加入 u=0 的分歧轴。见 [G471](./widths-20261220/center25.md)。
- 将陪集平移后平均会损失逐高度信息。改用实际陪集不能逐对重新选择起点。单轴改进在异高度全分开之后也不能靠任意加深截断制造矛盾。见 [G476](./widths-20261220/diagonal25.md)。
- 六列受限方程在 k=3 增广秩比系数秩大一，[七列系统](./widths-20261220/model25.md)可统一求解。项的线性余数须先合并，不能逐单项宣布失败。固定首坐标和轴方程时，行列式允许乘局部单位与强制等于轴方程的幂有区别。见 [G482c](./widths-20261220/module25.md)。
- 每条纤维各自有解不够。U=x+x²y 有解到每条纤维，但分量常数不同使最小分母为 T。见 [G487](./widths-20261220/obstruction25.md)。固定递推首次出现非零线性关系只能得到有理解，人工幂零矩阵也不保证来自多项式输入。

## 第二十四卷 · 失败方案与限制

- 用同一分歧高度的总片数代替各个轮换所在的同余类会丢失信息。多轴之间没有固定的共同相位。见 [G444–445](./layers-20261220/kernel24.md)。
- 亏格为零不意味着外盘只有一圈边界。把循环曲线先当连通再计算 Euler 数会漏掉 G448 的连通部分数。G451 还须区分非零值的旋转轨道。
- 只要求 G386 给出的局部次数为整数不够。例见 [G457a](./layers-20261220/mixeddegree24.md)。多特征对时首次分裂未必选第一个特征指数。[G460](./layers-20261220/later24.md) 中 r=6，两个指数为 9 和 13，选中后者。
- 对任意横截指数，仅用全轴行列式的逐阶条件推出幂形不成立。[G461](./layers-20261220/formal24.md) 在指数六时有两个临界值。构造的系数沿轴是多项式，但未控制横向截断，不能充当实际反例。

## 第二十三卷 · 失败方案和复查点

- 早期小盘中存在相同前缀，不足以把各轴的旋转起点选成一致。G420b 必须保留相位。若只计算各自对角损失，则不能据此估计有混合项的平方。
- [G432](./packets-20261220/primitive23.md) 中无零根且只有一个完整非零轨道可以满足微分式。删掉这行会漏掉正后继。内部节点可能有 $l>m$，不能套用首面 $l<B$ 的限制。
- [G433](./packets-20261220/weights23.md) 不能漏掉特解的额外根或在约分前直接比较次数。小样本 $(5,15,4)$ 的原始结果还包括 $(0,0,13)$，已纠正初稿将筛选后集合当作全体的测试。局部整数可行不足以推出全局映射。
- [Orevkov 定理 A](https://www.math.univ-toulouse.fr/~orevkov/fg.pdf#page=2) 的节点和无穷远条件均需核查，2003 年增注已撤回其中提及的雅可比猜想归约。相交处的局部交换关系也未给出一套同时适用的全局接入路。

## 第二十二卷 · 失败方案和复查点

- [G391](./ramification-20261220/multi22.md) 多次爆破不能直接按两次独立抽样。行和给出正半定下界，额外例外分量会改变交数。不能把非整数有理上界自动向下取整。
- [G397](./ramification-20261220/pencil22.md) 若临界纤维降次，首一化换元未必正则。仅凭局部参数重合也不能认定有全局甲板变换。G394 的临界值分离只在多叶有效。
- [G406–407](./ramification-20261220/loss22.md) 较早截断处各标记可能置换，须先证局部群保留共同片集。忘掉内部片组会损失约束。单叶两底轨道不可按独根直接处理。
- [G412](./ramification-20261220/polygon22.md) 第二份递推草稿曾传反长短边，导致起点全部被当成终点。丢弃该输出，改用命名实参和断言，加入非空对照及逐起点包含关系。旧版逐个列出有序分拆耗时过长，已停止两项旧草稿，改用同重数和同贡献保留最少轨道数的递推。最终日志全部由修订版复算。

## 第二十一卷 · 失败方案与限制

- [G349c](./orbits-20261220/remote21.md) 临界像上已知解在分歧处。直接套另一条像的局部逆排除会漏掉恒等式。G363 的两叶证明要先有真分裂，不能只假设截断重合数为二。
- [G368c](./orbits-20261220/crossing21.md) 必须在同一局部标号下取两条经线。一个置换分解成若干轮换，不保证每个轮换都属于群。单一像的自身分离高度下界也不能照搬到被其他像迫使继续吹起的情形。
- [G375](./orbits-20261220/matching21.md) 同一像芽的多个二重提升共用一次根标号。正规闭包的局部交数除以总次数后再乘提升数会重复计数。[G379a](./orbits-20261220/end21.md) 表明丢弃混合项会放过额外数值候选。该候选没有几何实现证明。
- G378 的下降固定目标比再最小化矩形两边之和。单用域次数最小无法推出相同的下降结论。
- 历史复算曾分别在第十二卷 Lean、第十四卷 graded14.py 和第十六卷 general16.py 异常退出。分段尝试也曾在第十一卷 verify.py 以状态 3221225773 中止。当时系统可用虚拟内存多次接近耗尽。未将任何这些中断算作检验通过。

## 第二十卷 · 失败方案与证据限制

- 直接对 $r=8$ 首矩阵调 FLINT 的高内存进程未留下秩证书。第十九卷 --large 单项成功后，与另一大矩阵并发时，递归复算在第十三卷出现内存不足。将前卷常规项目分开重跑已通过。甲行改为低内存分块得到两份完整秩结果。不要据未完成进程作排除。
- 层方程给的唯一性没有推出残差为零。某一权满秩只消去下标整除它的变量。要逐次限制到剩余变量，不能把 $r\le8$ 当作所有参数的结论。
- [G332](./contact-20261220/bad20.md) 给出单个常数项检查失效的局部反例。它们缺第一图多项式性。G328 的单位根论证只除去特定首项相消，同权多项合并仍要处理。
- [G340](./contact-20261220/torus20.md) 的秩一及模二行空间允许第一行为零，不能先定 $m$ 奇。$m=\pm2$ 必须保留至消去阶检验。即使一条弧的简单极项留数为零，后继高次项仍可能相消。G342a 显式要求二次项系数在族中变化。
- [G344](./contact-20261220/shrink20.md) 换底后的函数域次数可能增大。用 $A+B$ 下降须先证明次数比不变及新的矩形顶点实际出现。未先取极小者时，不能把 G345 的全部中间域分类直接套到任意反例。

## 第十九卷 · 2026-12-19

- G265 的直接多变量结式额外试算运行三小时仍未完成，已停止。采用[带次数界的精确插值](./square-20261219/cubic19.md)及 G267c 的另一种方阵逐项比较。不能把固定若干点的拟合当作恒等式。
- G274、G291 的齐次方程行数够多仍可能不满列秩。十五重根 $n=7,8$ 的权 37、47 均不足。首个满秩也只能直接消去权整除该级的变量。模素数的单项式行组合不自动提升到特征零。
- G293 的秩零点可能不止一个。第二行在原点外还须有秩零点。把所有临界点当成秩一会破坏 Euler 等式。
- G300 的二十二重根，三次余式的下界一度在脚本中只算出十三。若重根组只选中一根，应直接使用所有已知跨组接触，不能靠整行下界减去过大的组内上界来验证十四。已更正[脚本](./square-20261219/projection19.py)并复算。
- G304c 的形式变量 $W$ 含低权项。先在形式变量中消去高权差，再取实际权六。G305 的对合在原图可能有极点，不能按处处正则的仿射自同构直接排除。
- G309 的严格性须与高重根处的界相加。G310 的局部插值存在性没有给出跨全部底值的一致有理系数，也没有给出满足雅可比方程的目标多项式。

## 第十八卷 · 2026-12-19

- [G241b](./rulings-20261219/ruling18.md) 给出存在正合无零二形式和完备底纤维化的例子。不能直接排除完备底，须另构造仿射底纤维化。
- [G242d](./rulings-20261219/choose18.md) 在同一组循环商上同时达到两项插值界。仅增加共轭采样不会自动得到严格不等式。
- [G251](./rulings-20261219/edges18.md) 最后一条正宽度边的低端横坐标可能为正。把它预设为零会删错。终点短轨道也不能全部按最大分母计重。
- [G259](./rulings-20261219/approx18.md) 先投影再代入。单独保留某个因子的负幂，然后在接近其根组的位置直接估计，无法推出全组有界。两个二重根需要二重覆盖的对合，不能当成一个二重根来用。
- [G263b](./rulings-20261219/audit18.md) 给出任意 $k\ge3$ 的有限芽，行列式为 $-2x^2$ 但原点微分秩零。故横向三重时不能用纯秩一的 Euler 同余删去候选。
- [G261](./rulings-20261219/square18.md) 的行列式恒等式仍须附带坐标正则性。只验最高权或只验 $z=0$ 正则都不足以产生反例。

## 第十七卷 · 2026-12-19

- 不能直接把主腿末重乘特殊次数当成首项阶。重序列 $1,1,a$ 时系数是 $a+1$。G220 改用两列行列式。
- 亏格一内片可能有非正极阶。G231b 按系数符号改变分母，G232 不要求 $J'D_i$ 非负。删去首项节点判据时实际余 72 组，不能将其误报为 12 组。
- G230b 的纤维中心不能预设全在不同普通点。后续中心可在新叶与旧线之间。改用 $t/u$ 在真轴上无有限极点，保留 $b_1=0$ 的情形。
- G233c 的四次接触、局部亏格三有首重二和三两种。只用首重三会漏掉二次换底。前者须检查 $u=s^2$ 上的两值留数，并单查一个标记为零。
- G236c 中双圆环带的 Euler 数为零，不能套用单圆的常数一。G234 证明几何亏格不增加也不能略掉端数变化或先在解消上取全部严格变换。
- 低亏格表的排空没有给出一般反例的统一亏格上界。G221 只在特定归约和赋值下使用，不排除全部多项式对。

## 第十六卷 · 2026-12-19

- **收缩末线。** 第 29 行不能由总例外交数非负直接推出每次均非负。被收的末线可成为例外的一部分。[G211a](pencils-20261219/other16.md) 保留秩四，分别处理两个无限近和两个相异中心。
- **漏掉的导数。** 第 29 行秩四相异时，$vU^3/R^2=(v/R)Uw$ 在第三中心贡献一次项。旧试算的 $P_1''(1)=0$ 错误。[修正](pencils-20261219/b4sixteen.md) 为 $P_1''(1)=2p_0N_1'(1)$ 后重新消元，四次余项仍非零。
- **错误的平移自由度。** 第 13 行 $s^2Y$ 在 $s^3$ 的纯常数由留数决定，不能按低阶方法抹掉。抹掉它会产生错误的三次满秩。修正后须用 [G212e](pencils-20261219/jets16.md) 的四次条件，秩六补到六次得列秩 28。另勿遗漏主线两分子共有的 $z^3$ 因子。
- **少算一秩。** 第 34 行 $b\le6$，七个中心的交数条件有 1680 组带序数值对。直接靠二截面计数不够，须另算五重支的正规化商长。
- **一般路线。** 不再用有限次数界直接排斥所有低层核。Q210e 的次数矛盾在 $2m+3\le n$ 时可失效，进一步的模 $Q$ 推导仍需复查，尤其是除二后的误差。
- **链的行列式。** Q217 的无轴腿从主线向内递推，链行列式与附着点的邻重一般只互为模附着重数的逆元。$1,1,m$ 链的行列式为 $m+1$，不能用邻重一代替。改用整除和同余，并另证重三极阶二及重四的分组。

## 第十五卷 · 2026-12-16

- **互素条件。** 第 1 行有 $\gcd(an,6)=2$ 的情形。直接引用 G185c 的互素结论不成立。G204b 改从 G199a 重算每支的端阶并加权，才使用负二链差分。
- **截面配置。** 在 G204i 中三次项已由 $V^3-V$ 消失，$X-cY$ 消去的是二次项。G204j 初稿把两种 $\sigma$ 互换，误写 $\Delta_+=-2(\alpha+1+\sigma)$。由 $h_B-h_C=2(t-\alpha)(t+1+\sigma)$ 得 $\Delta_+=-2(\alpha-\sigma)$。已补两图差的断言并重新计算。
- **重中心。** G204o 的 $BC$ 型不能要求 $\alpha$ 上两位置相异。第二次若插入重二分量，权为 $(2,1)$，原三次和二次整除式仍适用，须允许重根。G207 的 $H$ 中心重合也须按权区分普通末线与极线。
- **秩证书。** 模素数找不到根不能推出没有复根。G207k 先在特征零证明次数上界，选择约化可逆的消元主元，再提升非零满列子式。只插值不证明上界会漏掉高次项。不能把四十九条带标号数据加到片数分配上。
- **一般路线。** 在 (183a) 下排除临界最高项还允许 $m_0=\deg b<n$。以 $m_0$ 取代 $n$ 会使第一类中的 $w^2 b$ 可能被 $H_1$ 吸收。原次数矛盾不能照搬。
- **秩三的第六式。** G207j 只用五个主元，不能在代回前把第六式当成恒等式。直接重算的初版断言在此失败。已保留该式作单独的二元约束，并验证整个系数矩阵。

## 第十四卷 · 2026-12-15

- [Q201c](triples-20261215/first14.md) 在桥上换元消掉一个臂上的有限极点时，还会在同一零纤维的严格变换上生极。原先拟用的次数六、二及三、六的亏格排除不成立。必须逐分量计算整纤维。[Q201d](triples-20261215/pairs14.md) 重新从原有理函数出发，暂未独立审查。
- G198 中极支撑连通只控制连接主线的核心，无法直接涵盖尾。若轴只接到残块，单有 $b-a\ge0$ 不足以得 $D^2+QD\ge-1$。应保留指定点及主线，使用 (198c) 的整重数修正。分叉重数大于一时首非常数系数可能多值，不能直接使用有理函数次数。
- G196 中 $d_2\ne0$ 不能无条件加强下标界，须检查 $\eta e_2$。G196h 的修正项含 $Rw^2B^2$，余式 $C$ 次数上界为 $2n+2$。使用模四第三类最小指数三才得到所需矛盾。
- [Q200](triples-20261215/four14.md) 的四常截面需要两次三截面中心。秩四只得一次，不能沿用四次首一方程的四个平方纤维。

## 第十三卷 · 需保留的失败及纠错

- **桥正交不等于轴无桥修正。** 所有桥与典范交零时，严格闭包和整个临界除子的平方依然不同。[G185c](nodes-20261215/dual13.md) 需加 $Z_0$。不同的解消后接入点也可能在原正规面上方对应同一接点。
- **只比首值不足以比较临界位置。** [G186b](nodes-20261215/lattice13.md) 在缩放图上先验证有限性、穿孔同构和正规化分支，再按换根轨道辨认。无该步骤不能用位置的分母整除全部端阶。
- **截面交换改变坐标次数。** G189c 保留 $H$ 作无穷截面时，$U/t^2$ 在 $S_0$ 上消失，给 $\deg U=10$。换向得到的是十四次，不能代入同一近似平方。有限范数的偶性也须独立验证。
- **首面第三类不能直接推到总次数模八。** [G183c](nodes-20261215/travel13.md) 的 $w^3+w^7$ 确实满足该层有理方程，下一层才排除单根。[G183e](nodes-20261215/cross13.md) 在非零奇重根至少三时尚无矛盾。正偶项到边界估值后不能继续略去。
- **有限域矩阵有使用条件。** 必须先保证递推分母为单位、至少一项约化非零，并覆盖所有不共轭的根。[G183d](nodes-20261215/odd13.md) 的大行组合仅给 $e_{21}^{46}$，不能声称整矩阵满秩。

## 第十二卷 · 2026-12-15

- **撤回第二次吹起后的二重根假设。** 在 G166b 的第一张图，$wX$ 和 $wY$ 的限制在第二中心取零即可。要求 $P''H+R'=0$ 是额外条件，由它推出的行列式和切向判断均不采用。改用 $Q'H+S=0$、$P''H^2+2R'H+2T_2=0$。
- **已更正局部展开。** 在 $\chi=z^2$ 下，G166 的二次修正为 $Az w^2/2$，早稿的 $Aw^2/(2z)$ 漏了 $\chi^2$ 中的因子。已从原式重算 $i,j_0,K,A$ 和两个剩余系数，并在 [quartic12.py](contact-20261215/quartic12.py) 中将展开代回检验。保留的两个因子是 $3a^2-1600$ 和 $a(a^2-320)$。
- **不能把同一目标值当成同一源点。** G165d 必须检验两图在正规化后仍分开。G169c 的上界必须先有局部有限满射，不能只数伸缩图内看得到的轴。
- **边界交数随中心改变。** 第 130 行的链到达 $[-1,-1,[-2]^6]$ 时交数首两项为八、二。换方向吹下再吹回时中心重数为八。不能由错误的重数二得到末交数五十八。正确为二十二，转入 G120b 的 $k=5$。
- **不得在第 121 行无条件令 $b=0$。** 以 $x$ 平移 $t$ 会破坏另一个极阶。保留 $b$，重算 $d=0$、$b=0$ 和 $bd\ne0$ 三种情形。
- **第 53 行尚待复核。** 一次吹起后必须从十三扣去三。直接沿用十三会遗漏三次多项式 $R$ 满足 $t-R^2$ 为一次的可能。参见 [Q177c](contact-20261215/seed12.md)。
- G164 在负估值层同时要求控制 $S$ 与 $S/2$。当 $1-4p$ 触及首层时误差未必消失。G167 的 $3\bmod8$ 只约束达到指定尺度的项，不能直接写成整体次数限制。

## 第十一卷 · 2026-12-15

- **重复的次数起点。** G151 内部的下一个 $n=8$ 已属 A42 的 $j=7$。两套次数编号曾遮住 A71 的成果。保留 G154b 作为交叉验证，继续从 $n=11$ 做。首次试算在变量已清空后还列了一个多余权，程序终止断言正确拦截，删去多余目标后按 50、48 干净重跑。
- **不能整矩阵盲算。** A66 的退化轴仍在。模 41 的 $s=10$ 含权一变量，不能照抄前三个分支的权上限或固定宽度机器字编码。试权 89 有约三百万列。先估计内存、分块和乘法编码，再决定是否生成。没有得到这个分支的秩或行组合。
- **遗漏反对称项。** $P(-1/t)=-P(t)$ 允许 $t^2-t^{-2}$。删除该项所得三次临界方程不完备。G157c 重写为 $(t+1/t)(z^2+b_1z+c_1)$，G157d–e 对一般三次分子重证。奇数层的两个相反值可能共轭，只凭值不同无法排除。
- **只比较目标值。** 两个临界方向即使给出相同射影值，也可在源正规化上分开。G157f 检查图闭包投影纤维，G159e 先换底再取商。另一方面，G137c 不直接比较同一条长轴的所有共轭，G157i 的单长轴必须另算正规化商长度。
- **错把换根阶当成值轨道长度。** G159 的首次枚举中互素断言在 $f=3,N=6$ 失败。应取 $N/\gcd(f,N)$，此处为二。已改程序和正文。双支商长度二也不一定给平面相切，须保留仅粘合常数项的非平面局部环。
- **二进的截断。** 不能把赋值正与被二整除等同。G160g 在整个赋值环模二用幂零元；G160h 中偶部恒为一会使线性算子有核，不能无条件除去。
- **曲线计数的适用域。** 固定相位下的中心总数需计稳定子。共同截断的摄动必须保留误差中两个参数，生成树输送须在同一比较盘操作。分别换引路取得的分离不能拼成共同单值群的分块。

## 第十卷 · 保留修正和未奏效的试验

- G135 三线插值中曾把 $P/L_a$ 的 $-bw$ 写为 $-baw$。原三角形的两多项式互素算式作废。现在先验证乘回 $P$，修正后三次项为 $27/512$，共点四次项为 $81/1024$。G135d 从平面坐标独立重算。
- G121i 的有限数值拉回不能直接解释为所有无穷桥上的系数为零。G133d 逐点解桥。G137 在正规化上的唯一接点也不能排除解消后的分离。
- G136 例外线取到八次时有两个结式的最大公因式次数四。保留可能丢失的最高系数情形，加入第九次及第三结式后才得到单位。未以有公共因子证明存在解。
- G140 的系数映射在尖点处可能退化。$X=t^3+3zt/2,\ Y=t^2+z$ 的雅可比是 $z$ 的非零常数倍，$z$ 和 $-z$ 给不同的像。撤去浸入条件后不能用同一局部对合下降。G141–143 另用顶权和纤维增长。
- G144 得到的多项式对依赖尚未构造的中间面，不是实际反例。只有检查完多项式、常非零 Jacobian、次数和不可逆性，才可计为反例。
- 从完整分母已满的浸入曲线直接再重描，前段固定时只有原重描解，提前一项分裂会违反 A2。B6-29 改从共同低次种子同时解各层。$m=11$ 三十万次、$m=17$ 十二万次浮点初始化未给可验证种子，均不表示不可解。
- G145 中间折点一度漏计一个 $L$。从 $4\lambda=3/r+3(\lambda-\alpha_*)$ 重算为 $\lambda=3L-3/r$，撤销旧式 $2L-3/r$。两圈单值作用再排除余下中间项。G146 不能从 $X$ 在底 $z$ 上一次增长推出 $3q$ 个一阶极点，必须乘轨道长度，得到 $(p,p,1)$。
- G147 的四条方程还须补 G148 的零点正则条件，否则倒数变换可能残留负幂。按 [G152](seven-20261215/abel10.md) 的形式例，局部消极点无法推出文献所印的 $-2\eta E''(0)$ 附加项。形式解不证明多项式解存在，也不推翻全局等价关系。
- G151b 中 $n=3,\lambda=-1/4$ 的齐次消元容纳 $E=w^3+\eta,\ D=-E^2/4$ 的退化解，不能要求所有权的矩阵最终都满秩。此处 $d_1=d_2=0$，必须使用非零条件，G151a 采取了独立结式证明。其余五个次数的满秩没有给出无限族结论。

## 第九卷 · 已修正的误判和适用界

1. **桥的交数和系数混淆。** 在第一、四行，$K+6B^*$ 与桥交数为零，不足以令桥在该除子中的系数为零。早期仅看 $n=1$ 的推断撤回。[G121h](fibers-20261215/more9.md) 起解线性方程恢复桥系数，保留第四行甲型 $n=2$ 单轴。
2. **光滑不消去余项。** G53 对横向二重分歧给 $\ell=d=1$，但像支重数 $r$ 时 $\mu=r+1$，仍可能有局部余项 $r-1$。第八行改用 [G127a、c](fibers-20261215/triple9.md) 的有理函数次数与算术亏格。三支解消中还要单独排除自交负一、算术亏格一的例外。
3. **交矩阵维数变化。** 三片的四维插值矩阵行列式应为负。保留桥后的 $N$ 阶矩阵则应取符号 $(-1)^{N-1}$。开发时固定负号漏掉三个构型，修正与复算后 [G129](fibers-20261215/fork9.md) 的六个构型全部保留到最后的次数检验。第三行的模二关系也不能仅由自交奇偶排除，须比较模四和格体积。
4. **局部参数的单位。** 第四行丙型的 $1/z=\tau^8$ 不能借用二次参数的首奇次幂。七个共轭差中六个为二阶，余一项是 $2\delta'-5$。[G121l](fibers-20261215/pair9.md) 的初步维数法没有得到矛盾。
5. **不完整支撑的伴随系。** G127b 要求支撑覆盖全部边界。若漏掉一条曲线，仍可能有与所取除子正交的负一曲线在遗漏处伸向无穷，不能套用有限极小性。第五、十三、二十二行未采用这一捷径。
6. **认证边界。** 一条行组合能证明对应多项式属于理想，不能独立证明矩阵秩或特征零结论。数值寻找的实根须经过整数认证。高次伴随族不允许任意混合不同截断的成员，$u=1$ 的十二次小簇也不能直接加入旧表分量。

## 第八卷 · 失败和更正

1. **G61 的颈部。** 仅有第二环有一个不动点，不足以推出两个二元集互换。[G71](boundary-20261215/audit8.md) 使用第二环也是对合，且颈部以外的两组能在同一邻域连续分开。
2. **端部同调并非充分检验。** [G78](boundary-20261215/cable8.md) 有十个端部轨道同时给出预期的两项填充，同调阶为三和一。即使具体参数已由算术排除，端部仍可通过。无非常数单位也不能代替 G72 的平面支配。
3. **漏项的典范交数。** G106 草算漏去 $-B^2$。正确式为 $K_S\cdot B^*=-2-B^2+\sum(1-1/r)$，第八行为 $-3/5$。单独使用正方向只给 $K_S^2\le9/5$，改用[全边界负定补](boundary-20261215/weighted8.md)得严格上界一。G109c 根和需取 $S_1=(aL+L^2)/c$，故一次系数给 $d_3=-a d_2$。已按修正符号复算。
4. **单外片与双外片。** 中央曲线可约时，直接套 G105 的单曲线光滑性会漏节点。节点链给出的两项修正 $(n-1)/n$ 和 $1/n$ 合计为一，整数性不能迫使 $n=1$。第二行消去中链后还应保留 $D^*=D+kL$ 的桥系数，原先把 $K_B^2$ 直接写成 $2-n$ 的草算错误。[G113b](boundary-20261215/double8.md) 的值为 $2(2-n)/(4-n)$。
5. **两条备选路线。** [二次投影演算](boundary-20261215/alternate8.md) 的全局复原尚未核准。G116a 改由七链和线性系排除，不调用该模型。G111b 中不能假定 $X\,dY$ 闭，须先积分雅可比并扣除全微分。
6. **满列秩目标失效。** A66 的剩余系统含退化 $e$ 轴，即使真实提升已排除此轴，矩阵仍可有非零核。改查所有核向量在目标幂上的坐标。摘要和秩均不能单独验证这一点。

## 第七卷 · 不能省略的步骤

- [参数八的记录](recurrence-20261214/eight.log)在权 61 的零度为 1228。不能据此判有解；也无需等到下一倍数 68。权 62 用混合单项式先杀掉除权六外的变量，再用十七权关系。单个模素数下的零系数不能提升为特征零恒等式。
- [一次缩放](recurrence-20261214/reduction7.md)允许 $\bar b=\bar A=0,\bar D=x^{2l}-4\bar e x$。直接按次数断言不可能会漏掉此支。第二尺度要同时保留 $b$ 和 $\lambda$ 的可能首层。A60 也不能预设 $D$ 在 $b$ 的根上没有重根。
- [整数表](recurrence-20261214/checkgeo7.md)有三行还原的最后首差未严格下降。余下 15 行中五行满足传递和固定条件。只检验无穷远辫不够，需分开计算 $Z$ 和 $X$ 的边界。法标架经度若直接取 $W$，会在四行漏掉 $-2$ 次的经线修正。平方判据还遗留阶四，须再用 $K_Z$ 的特征性。
- [第六卷阻挡](levels-20261214/block6.md)仍成立。分组法没有证明被挡的那条原弧可用。第一次平移后不得把覆盖当作新的 Keller 映射，也不能直接将解析接入路径逐点作系数共轭。须先传递有限正规化的局部参数关联。

## 第六轮

- G51 中两条普通提升可能仅在另一条分歧曲线上相接。局部 $v^2=u^2$ 的两提升在参数上均不分歧。必须把接点数本身加进 Riemann–Hurwitz。目标有重合参数时还可能在投影局部同构处相接。
- G55 的数值等价不直接推出线性等价。新稿使用实陈类、指数正合列及第三条曲线上扭覆盖的分裂。去掉正平方或第三条曲线后论证不再适用。
- 严格单项式雅可比和轴上取值不足以换回原多项式。A39 的 $P=tZ+Z^2/2,\ Q=t+Z$ 通过这些检查，却有负幂。保留所有 (39) 或改用 A41 的基。
- A44 在 $j=2,q=1,D=10$ 的秩为 6/7，尚不构成矛盾。提高到 $D=20$ 得 20/20。取别的 $D$ 前须保证单项式列含所需纯幂。只验证模素数无根也不足以推出特征零下无根。
- [另一条高度阻挡直弧](levels-20261214/block6.md)。第四个七次根标记沿射线可接至简单横交，但途中参数在 $(0.947,0.948)$ 内时 $B$ 的另一支穿入直段。不能套用同心小盘论证。接入路同痕或绕行造成的经线共轭仍可另查。

## 第五卷新增的勘误、反例和失效边界

- **A16 外和重复误算。** 第四卷同段的前两份误用 $8+28/153$。八片之外只有 1216 片贡献 $1/153$，尚有四片贡献 $8/153$，所以外和为 $416/51$。见 [A20](bounds-20261214/audit5.md) 和[独立展开](bounds-20261214/audit5.py)。原末阶和两个局部次数不变。
- **用曲线方程代替法向坐标。** 共同末端上 $f_i$ 绕数为 $-I$，并非原参数法向框架的绕数。有限自交贡献 $2\delta_i$，[G28](bounds-20261214/end5.md) 得 $h=2\delta_i-I$。只用交换无法控制指数一漏片。
- **忽略同阶。** [G35a–b](bounds-20261214/self5.md) 的曲线算例有交数 $10$，不能把双严格时的四整除套到同阶。也不能在换底后的面上把同一条原边界重复计数。
- **由曲线生出时的平方估计最终平方。** 末端提升出生时自交为 $-1$。沿通向原直线的旧边继续爆破时，新分量可能支配前一层目标边界，未证明它们全被收缩。不得据此宣称原正规化上的平方至少为 $-1$。
- **由规范解代数性推出多项式性。** [A21](bounds-20261214/audit5.md) 的 $a^2(1+a)=z^2$ 有解析分支却无非常数多项式解。局部保体积变换也未证明具有全局多项式逆。最高系数有零点时，未中心化的首权符号不足以排除高重零点，见 [A23b](bounds-20261214/leading5.md)。
- **反用可逆充分条件。** [A26](bounds-20261214/gap5.md) 的 $g=z+y^2,\ f=g^2+y$ 可逆且截断含 $-t^{-1}/2$，负下标并不能证明不可逆。
- **沿裸实段直接输送。** [B6-6](bounds-20261214/triple5.md) 中小参数处共轭穿孔交换半平面。改在 $|q|\le1/100$ 包围整个内盘，再沿外段接入。不要复用全段无碰撞的假设。

## 第四轮

| 误用 | 首个问题 | 处理 |
|---|---|---|
| 将特征指数个数当作每条路径的分裂次数 | A16 的 $1224$ 片示例在同一输入下可以跳过 2142，局部次数由 18144 变到 17920。 | 搜索所有允许树，指定最大深度时另作限制。 |
| 在退化节点直接求检验基逆 | A12、A14 的位置在零点合并，检验多项式不再线性独立。 | 在非零底换基，先除去积分公因子，以三角系统在零点使用隐函数定理。 |
| 只在 C17 改动 $z^3$ 系数 | 第五项出现阶 $-1$ 的极点。 | 同时改变 $y^{p-1}z^2$ 和 $z^3$ 系数。 |
| 边界同余足以指定作用 | $(4;6,7),m=2,e=7,\ell=2,h=1$ 满足同余，不动二片簇的返回阶为四。 | A17 逐层检查返回置换。 |
| 把单值移动数当成漏片权 | 指数一的漏片不移动。 | G14 用全部域嵌入的像作标记，G22a 再取支撑受限元素的并。 |
| 仅凭有理性和不交排除平行纤维 | G15 的 $y^2-T_3(x)=\pm1$ 是两条不交有理节点曲线。 | G19 必须在同一覆盖上逐个几何交点比较，G20 另证树形。 |
| 由同调基直接推出基本群生成，或任取紧化后排除竖直曲线 | 多重交点和分离环会改变几何并集，额外爆破可产生竖直分量。 | G18–G20 对有限盘取唯一端图，对无穷值另行解消。 |
| 将 B6-4 外部实线段不加检查地送回无穷远 | 选中偶参数小根的虚部在靠近极限的段变号。 | 在 $t=.2$ 附近改用已证居中的共同内盘，避免逐点绕障。 |

## 第三轮

| 尝试 | 失败位置 | 修正 |
|---|---|---|
| 只要求 $q_e$ 极点不超过 $M-1$ 阶 | $f=y^2+z,H=s^5,e=2$ 通过弱条件，但雅可比除以 $z$ 后常数项为零。 | C8 要求精确极点阶。 |
| 在 $(6;10)$ 的实现中总固定 $A=\lambda y^3$ | 若目标另有非零十一阶项，两个四次导数多项式互素。 | 允许 $A$ 的四次项变化，用 C9a 的单根和隐函数递推。 |
| 将 C10 临界边的整除性用于所有多特征对 | C7 的 $(4;10,13),e=8$ 有严格斜率，十三不整除三十二或八十。 | C11 首面可标晚于 $b$ 的特征指数。 |
| 按单根的 Puiseux 分母推断 $b$ 整除 $I(f,g)$ | $f=y^3-z^3y$ 的光滑根与另外两根接触阶为 $3/2$。C12 给出 $b=4,I=18$ 的反例。 | 对全部根按接触树求和，勿遗漏统一化因子 $\ell$。 |
| 仅用 C13 的不变零子簇筛当作判定 | 首次测试留下 $(4,10,m=1,e=7,c=11)$。非零二片簇的分母违反轨道长度。 | 补查非零轨道。即使筛后仍须用 C8 或另证存在。 |
| G2 删除正部、保留全部有符号差 | G3 末尾局部族 $a\ge7$ 时得到错误不等式 $4\le9-a$。 | 取目标根积时保留每一项与权阶的最小值。 |
| 由十二次解析单解的半径直接宣布拓扑排除 | 整数证书并未控制逃逸区的三重近碰，更未涉及 $\delta=0$ 时结点消失。 | B12-R 分别记录系数半径、未定量的小参数区与有限例外外的一般值。 |
| 将同轨道旋转延伸至两个不同的 $U_{31}$ | 同时实化、半径和相对转角的条件都不再自动成立。 | 未覆盖的 7524 对仍列为开放问题。 |

## 2026-12-14

| 尝试 | 首个问题及检验 | 可继续的修正 |
|---|---|---|
| 在 $\beta<1$ 时直接传递零标号 | $1-\beta j$ 可以为正。$(X^2Y,2/X)$ 在 $X\ne0$ 上有常 Jacobian，但首系数 $2/z$ 在零处有极点。[精确测试](contact-20261214/audit.py)只否定局部推理。 | 保留 A1 的原量词。若要加强必须用到多项式的全局条件。 |
| 由 Jacobian 矩阵秩下降推断参数存在正维族 | 切空间可含幂零方向，不能由此推出约化维数。另有重复描点造成的真正正维族。 | 先用 A3 分离本原与重描。十二次高接近中先饱和，避免对整个理想求零维商。 |
| 直接以高接近加浸入排除十二次 | [B12](contact-20261214/degree12.tex) 已认证非空性，且固定小的非零第十一阶系数仍有许多候选。 | 改查单值、共同支撑、源边界等额外必要条件。数值 Newton 停机也不构成存在证明。 |
| 把单伴随判据对每一对反复使用 | 多一个穿孔后，分别得到的两条弧可能来自不同的共轭。 | 必须在同一个盘内构造共同接入和生成元。只对已验证相对转数的组合使用半扭。 |
| 将两个解分别选成实代表 | 不能任意拼接两个域嵌入，特别是同一不可约多项式的不同根。 | 混合轨道用奇次扩张、局部非平方与范数检验；同一轨道按实际对称单独处理。 |
| 对每个多特征对支断言 $\nu\ge2$ | [C4](contact-20261214/general.md) 给出支 $(4;6,7)$、局部次数八且 $\nu=1$ 的解析芽。 | 保留 C3 结点例外，再用 C5、C6 处理较高层。该局部例不满足全局 Keller 条件。 |
| 以第四层的雅可比方程作为局部矛盾 | [C7](contact-20261214/realization.md) 在 $2d<h$ 下给出整族局部模型，首例的恒等式由精确消元直接通过。 | 此层要排除全局实现，须加入紧化或其他边界关联约束。 |
| 由指定 B 的条件排除推出一般猜想 | 缺少任一反例必须含 B 的归约，且 B 的高次数伴随也未排尽。 | 继续独立研究 C 路及其全局适用条件。 |

以上包括对论证方式的反例、证据不足和仍未解决的情形。原卷第一、二章比较与严格不等式在保留原假设时，本轮未发现应撤回的结论。
