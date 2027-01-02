# 总自交与正规覆盖

## G5949a　总自交恰等于有限余长的两倍

记光滑射影目标为 $X_0$，新曲线闭包为 $A$。其正规化是射影直线，在无穷端光滑。由 G5948
$$
       x=z^{-n},\qquad y=H(z)+z^{n-1}v,\qquad
       dx\wedge dy=-n z^{-2}\,dz\wedge dv .
$$
故 $K_{X_0}A=-2$。算术亏格为 $\widehat\delta$，由伴随有
$$
                       A^2=2\widehat\delta>0 .
$$
正性只用到 G5942b。有限处的 $\widehat\delta$ 等于同一个点上不同光滑分析支的无序交数和，包括所有相切的实际交数。可用两局部方程之积的支环嵌入两支环的直和，余商为两方程的交环，逐支归纳。

## G5949b　从拓扑表示得到代数曲面

对 G5946 的满像 $\widetilde G$ 取正则作用，得到光滑仿射补空间的连通有限正规覆盖。用复数上的 [Riemann 存在定理，见 Milne 定理 3.4](https://www.jmilne.org/math/CourseNotes/LEC.pdf#page=28)，得到相应有限 étale 覆盖，甲板变换也代数化。取其函数域在 $X_0$ 上的有限正规化
$$
                  \pi:Z_0\longrightarrow X_0,\qquad
                  g=\deg\pi=|\widetilde G|.
$$
于是 $(\pi^*A)^2=2g\widehat\delta$。以下都按 [G383](../ramification-20261220/cycles22.md) 在同一射影解消上作数值拉回。
