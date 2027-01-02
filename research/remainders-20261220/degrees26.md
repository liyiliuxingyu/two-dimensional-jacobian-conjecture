# 同时限制两族一般纤维上的极点

## G511a　在另一分量的根上也可以使用同一张图

假定 (510) 成立，或至少它左边的各多项式系数有界。在 $y=\infty$，每张终式图也能数 $V=v$ 的一般根。有限组用 $\Psi_\alpha-v$ 的 $pm_\alpha$ 个单根，极组用 $\Psi_\alpha$ 的 $pm_\alpha$ 个单根。后者单纯且与 $\Phi_\alpha$ 无公共根，由 (492) 得出。隐式提升给 $\sum pm_\alpha=p A$ 条，故没有遗漏。两方向交换时同理。

所以沿 $U=s$ 的 $V$ 有限端，$L$ 有限。沿 $V=v$ 的 $U$ 有限端，$L$ 也有限。$x=\infty$ 处都由 G504c、G507b 直接得出。若在 $U=s$ 的某端 $y$ 的极阶为 $n_i$，$V$ 有极点，则
$$
   \operatorname{pole}_i V=p n_i\lambda_\alpha,\qquad
                 \operatorname{pole}_i L\le n_i\lambda_\alpha .
$$
若在 $V=v$ 上交换坐标，则第一式的 $p$ 换成 $q$。此处局部坐标 $z$ 在上述有限开根后保持有界，故不要求 $Q_\alpha$ 在相应根处非零。

## G511b　两个有理函数的次数

记 $m_F=[\mathbb C(x,y):\mathbb C(U,V)]$。在两条一般纤维的光滑完备化上，分别有
$$
   \boxed{\qquad
       \deg(L|_{U=s})\le\lfloor m_F/p\rfloor ,\qquad
       \deg(L|_{V=v})\le\lfloor m_F/q\rfloor .\qquad}           \tag{511}
$$
这是沿各端求和，因为 $V|_{U=s},U|_{V=v}$ 的总极阶都为 $m_F$。逐端先向下取整还可更强。一般纤维不可约可由 G484b 的核结论和一般纤维几何整得到，也可直接按各连通分支相加理解上述上界。

在 (510) 严格成立时有一个下界。在每个极组，$Q_\alpha$ 次数为 $m_\alpha$，故至多在 $m_\alpha$ 个 $\Phi_\alpha$ 根上为零，至少 $(q-1)m_\alpha$ 个根给确切的 $L$ 极阶。固定 $y$ 的所有 Puiseux 根已经把每个端的 $n_i$ 个共轭分别计入，各根按 $1/y$ 计的极阶之和即为曲线上的总极阶。故
$$
 \frac{q-1}{q}\frac{m_F}{p}\le\deg(L|_{U=s}),\qquad
 \frac{p-1}{p}\frac{m_F}{q}\le\deg(L|_{V=v}).
$$
此外两组根互不相交，两个方向合计至多丢掉 $m_\alpha$ 个首值，得到
$$
        \deg(L|_{U=s})+\deg(L|_{V=v})
                         \ge \frac{p+q-1}{pq}\,m_F .           \tag{511a}
$$
这里 $\sum_{\text{极组}}pq m_\alpha\lambda_\alpha=m_F$，分别对两条一般纤维计数可作交叉检查。若只保留有界性，G505 的非常数部分仍保证极组首多项式的次数为 $m_\alpha$，即使常数项不同，同一组的两族根也在同一多项式上取值。因此这些下界也保持。

这给出寻找反例时的额外必要数据。单凭两个函数的低次数，不能断言它们生成曲线函数域。
