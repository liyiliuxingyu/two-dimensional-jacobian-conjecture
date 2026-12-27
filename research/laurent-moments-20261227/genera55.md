# 亏格的两次复算与置换验证

## G2779a　原一般纤维的亏格

置 $h_\infty=\gcd(a,qr-1),\ h_\alpha=\gcd(a,l_\alpha)$。由 (2758a)，在 $0,\infty$ 以及各个 $S-t^q=\alpha$ 的点，右端的阶分别为 $-1,1-qr,l_\alpha$。取 $a$ 次根时，一处阶为 $j$ 的位置上有 $\gcd(a,j)$ 个点，余下单位在小盘可开根。故原纤维的光滑射影完备化亏格 $g$ 满足
$$
              2g-2=-1-h_\infty+\sum_\alpha q(a-h_\alpha).
$$
另一方面按 G2761，全部有限值给出的分歧量为
$$
          \sum_\alpha q h_\alpha
                    \left(\frac a{h_\alpha}(1+p l_\alpha)-1\right).
$$
两个无穷方向合计 $an-1-h_\infty$，再减 $2an$ 得同一结果。[cylinder55.py](cylinder55.py) 在 $154$ 个有理系数例子中重算以上两式、(2744) 外积及 (2758) 的 Taylor 系数等式，逐条检验轴像互异。最大亏格为 $24$，见 [cylinder.log](cylinder.log)。

## G2779b　有限群闭包

[monodromy55.py](monodromy55.py) 对 $a=1,\ldots,12$ 逐向量核对 (2778)。对六片射影例外，在 $a=1,\ldots,4$ 生成全部提升，最大群阶 $245760$。此时按 G2777 的同一生成树取法，只须把两个圈和改为三，二号位移仍为一。另枚举三至六片的两个不同非恒等生成元，在严格界下直接求闭包，在等号且均非换位时枚举所有可能分块。结果见 [monodromy.log](monodromy.log)。
