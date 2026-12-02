# 参数 3/5 补群的有限商与五维复表示

2026-12-02。令 $G=\pi_1(\mathbb C^2\setminus B_{3/5})$。对任意非循环有限像 $H$，其最大可解正规子群 $R(H)$ 满足 $|H/R(H)|\ge40320$。特别地，$G$ 在 $\operatorname{GL}_4(\mathbb C),\operatorname{GL}_5(\mathbb C)$ 及相应射影群中的有限像均为循环群。这是关于抽象补群的结论。同期的 Keller 全次数几何排除独立于本计算。

令 $a=x_1,b=x_2,c=x_4,d=x_5,u=c^{-1}bc,v=d^{-1}ud$。先前证书给出 $A_3(b,c),[b,d]=1,A_5(d,u),[a,c]=1,A_3(a,d),[a,v]=1$，并证明 $b=c$ 即迫使全像循环。$A_j$ 表示两侧长 $j$ 交替正词相等。四个经线共轭于同一个元素。对下面各个新的有限目标群，固定每个共轭类的一个 $b$，在该类内遍历 $c\ne b,d,a$，依次检验所列关系，确切结果如下。每行给固定各类代表后的总数；不乘以共轭类大小。

|目标群|类数|满足三阶关系的 $(b,c)$|再满足交换与五阶的 $(b,c,d)$|全部六式的四元组|
|---|---:|---:|---:|---:|
|$\operatorname{P\Gamma L}_2(16)$|17|171|172|0|
|$\operatorname{P\Gamma L}_2(25)$|24|486|198|0|
|$\operatorname{PSL}_3(4)$|10|344|1842|0|
|$\operatorname{PSp}_4(3)$|20|468|604|0|
|$\operatorname{PGSp}_4(3)$|25|635|674|0|

半线性群由全部分式线性变换合成各个 Frobenius 幂构造，程序又用生成元作独立闭包。$\operatorname{PSL}_3(4)$ 通过 $\mathbf F_4^3$ 的初等矩阵在 21 条直线上生成，大小与相应射影特殊线性群阶相等。辛群由 $\mathbf F_3^4$ 上的变换 $x\mapsto x+\langle x,t\rangle t$ 在 40 条直线上的作用生成，并以辛基计数独立核验群阶 25920；加入乘子为 $-1$ 的对角变换即给全部相似变换的射影像。三个程序分别是 verify_A35_semilinear.py、verify_A35_psl34.py、verify_A35_psp43.py，最后一个从第一份导入置换运算。用 Python 3 逐个运行即可。全部运算在整数或有限集合上进行。

由上轮 [有限根基引理](JC-plane-A35-finite-radical.md)，可取 $H/R(H)$ 的阶最小非循环商 $Q$，其唯一极小正规子群为 $Q'=S^t$，$S^t\le Q\le\operatorname{Aut}(S^t)$，且 $15\mid |Q|$。理由是所有真商循环，故每个非平凡正规子群都含 $Q'$，而 $Q'$ 完美且自身中心平凡。其中心化子亦平凡。归约作用在商群 $Q$ 上，未要求 $H$ 的任一单组成因子本身都是 $G$ 的商。

另外，对任意有限域令 $m$ 为经线在线性部分模掉之后的域自同构分量的阶。设其像在 $\operatorname{P\Gamma L}_2(q)$ 中非循环，则一个经线 $x$ 满足 $x^m=1$，或 $x^m$ 是奇特征的半单对合。事实上，$x^m$ 是线性射影变换。非平凡幺幂元具有唯一不动点；半单阶大于二的元有一对不动点，线性中心化子逐点固定这对点。因此两个交换的共轭经线若其 $m$ 次幂为上述类型，两个幂的不动点集合相同。五条已认证交换关系在 $x_6,b,a,d,c,c^{-1}x_3c$ 上连成一棵树。每个半线性元保持自己 $m$ 次幂的不动点集合，故整个群保持同一个点或点对。集合可在代数闭包上取，Frobenius 延拓的选择只差一个保集的绝对 Galois 元素。相应稳定子的线性部分是可解群（点稳定子或射影直线上一维环面的正规化子），它的域自同构商循环，因而整个稳定子可解。前篇已证 $G$ 的可解像循环，得矛盾。

核查 $|Q|<40320$。有限单群小阶表在此严格界内列出下面各项。

- $S=\operatorname{PSL}_2(q)$，其中 $q=5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43$。若 $t=1$ 且 $q$ 素，整个自同构群为 $\operatorname{PGL}_2(q)$，用先前的任意域二阶定理。$q=8,9$ 的整个自同构群忠实作用在至多十点，应用十二点结论。$q=16,25$ 的自同构群用上表。$q=27$ 的整个自同构群阶为 $6\cdot9828$，不被五整除。$q=32$ 的单群阶 32736 也不被五整除，严格界内容不下真扩张。
- 其余单群为 $A_7,A_8,\operatorname{PSL}_3(3),\operatorname{PSU}_3(3),M_{11},\operatorname{PSL}_3(4),\operatorname{PSp}_4(3),\operatorname{Sz}(8)$。交错两种的自同构群分别嵌入 $S_7,S_8$；$M_{11}$ 没有外自同构，有忠实十一点作用。两个三阶域上的三维群的自同构群阶分别为 $2\cdot5616,2\cdot6048$，均没有因子五。$\operatorname{PSL}_3(4),\operatorname{PSp}_4(3)$ 的阶分别为 20160、25920，严格界内只能取单群本身，已由上表排除。$\operatorname{Sz}(8)$ 阶 29120，严格界内也只能取单群本身，其阶不被三整除。
- 若 $t>1$，仅 $A_5^2$ 与 $\operatorname{PSL}_2(7)^2$ 的阶在界内。第一种的整个自同构群嵌入 $S_{10}$；第二种的整个自同构群阶为 $2\cdot336^2$，不被五整除。

故 $|H/R(H)|\ge|Q|\ge40320$。此下界尚无达到的例子。Collins 的 Jordan 界在四维和五维均为 25920。有限线性像均有交换正规子群、指数至多 25920，故其模根基之阶与非循环像的下界矛盾。有限射影像取在特殊线性群中的整个逆像，对其用同一界，再将交换正规子群投影即可。没有把任意无限像纳入 Jordan 界。

资料可复核于 [小阶单群表](https://www.math.clemson.edu/~macaule/classes/f23_math8510/slides/math8510_slides_chapter06_h.pdf)、[GAP 小阶单群目录](https://docs.gap-system.org/doc/ref/chap39_mj.html)、[White 关于二阶群自同构的说明](https://www.math.kent.edu/~white/papers/sl2.pdf)、[ATLAS L₃(3)](https://brauer.maths.qmul.ac.uk/Atlas/lin/L33/)、[U₃(3)](https://brauer.maths.qmul.ac.uk/Atlas/clas/U33/)、[M₁₁](https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/M11/)、[Popov 定理 1](https://arxiv.org/abs/1307.5522)。
