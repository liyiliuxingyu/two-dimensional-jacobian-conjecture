# 不同参数 a 的两束九次曲线不能同属一个 Keller 映射的非固有值集

2026-12-02。若复平面多项式映射 \(F=(P,Q)\) 的雅可比行列式是非零常数，记其非固有值集为 \(B_F\)。对 \(a,t\in\mathbb C^*\) 写
\[
 D_{a,t}=\{(L^3-aH^2)^3=tL^4H^2\}.
\]
若 \(a\ne c\)，则对所有 \(t,d\in\mathbb C^*\)，\(D_{a,t}\) 与 \(D_{c,d}\) 不可能同时包含在 \(B_F\) 中。几何次数任意，\(B_F\) 允许另有任意分量。这个结论是 Nguyen Van Chau 的已发表定理对这两束的直接推论。

## Keller 映射所有分量共享的无穷远数据

令 \(k=\gcd(\deg P,\deg Q)\)，写 \(\deg P=kr,\ \deg Q=ke\)。在源平面作一次可逆线性变换，使两个最高齐次部分都在新的纵轴方向非零。这总是可行，因为每个最高齐次部分在方向直线上都只有有限个零点。此变换保持非固有值集与 Keller 性。设变换后 \(P,Q\) 作为纵坐标多项式的首项系数分别为 \(A_0,B_0\ne0\)。

Chau 定理 1 给出，对 \(B_F\) 的**每个**不可约分量，都存在一个整数 \(m>0\) 和一个多项式参数化，其两个坐标分别以 \(A_0 z^{mr}\) 和 \(B_0 z^{me}\) 开头。\(m\) 可以因分量而异。由此，在每个分量的参数趋于无穷时，
\[
 \frac{\deg_z L}{\deg_z H}=\frac re,\qquad
 \frac{L^e}{H^r}\longrightarrow\frac{A_0^e}{B_0^r}.
\]
第二式直接用定理 1 的参数化相除，因而也确定了系数比的方向。允许定理中的参数化重复描点。对应的无穷远极限可在下文的有理逆参数中直接核对。注意，仅知各分量在普通射影闭包中有同一个无穷远点，推不出这个系数相等。

Nguyen Van Chau, “Note on the Jacobian condition and the non-proper value set”, *Annales Polonici Mathematici* **84** (2004), 203–210, Theorem 1, pp. 203–204. [DOI](https://doi.org/10.4064/ap84-3-2) · [原文](https://www.impan.pl/shop/en/publication/transaction/download/product/85283)

## 由参数式核验

选 \(\lambda^3=t\)。\(D_{a,t}\) 的多项式参数化为
\[
 L=a s^6+\lambda s^2,\qquad H=a s^9+\lambda s^5 .
\]
在 \(LH\ne0\) 上置 \(y=H/L,\ u=L^3/H^2\)，则 \(L=uy^2,\ H=uy^3\)。曲线方程变为 \(y^4(u-a)^3=t\)。参数式给出
\[
 y=s^3,\qquad u=a+\lambda/s^4,\qquad
 s=\frac{\lambda}{(u-a)y}.
\]
反过来，在该方程上由最后一个式子定义的 \(s\) 满足前两个式子。这证明参数化在此开集上有逆。坐标轴上曲线只有原点，由 \(s=0\) 取得。于是该参数式覆盖整条不可约曲线。在开环面上方程对 \(u\) 的偏导非零，隐式方程也约化。

若由 Chau 定理取同一曲线的任一多项式参数化，把有理逆式代入，得到一个非常数有理函数 \(s=s(z)\)。它在有限处不能有极点，否则 \(a s(z)^6+\lambda s(z)^2\) 有极点，与 \(L(z)\) 为多项式矛盾。故 \(s(z)\) 是非常数多项式。于是参数次数比为 \(6/9=2/3\)，而在 \(z=\infty\)，有
\[
 L^3/H^2=a+\lambda/s(z)^4\longrightarrow a.
\]
假如 \(D_{a,t}\subset B_F\)，它必是 \(B_F\) 的一个不可约分量。因此 \((r,e)=(2,3)\)，且 \(A_0^3/B_0^2=a\)。另一个分量 \(D_{c,d}\) 会迫使同一常数等于 \(c\)，得证。

也可独立从隐式方程读取该系数。给 \(L,H\) 赋权 \(2,3\)，最高权部分为 \((L^3-aH^2)^3\)，权为十八；余项 \(-tL^4H^2\) 权为十四。两条曲线方程乘积的最高权部分包含 \(L^3-aH^2\) 和 \(L^3-cH^2\) 两个不同的不可约因子。在普通射影平面的无穷远直线上，这一区别不可见。

## 对已有结论的影响

原有两束曲线的局部乘积证明对穿孔位置要求 \(t\ne d\) 和 \(a^3d\ne c^3t\)。上述论证覆盖等号情形，包括两式同时取等号的情形。例如令 \(c/a\) 为本原三次单位根并取 \(d=t\)，两处穿孔同时碰撞，两分量仍不能共存。另一方面，对于任意有限非空九次曲线族 \(D_{a_i,t_i}\)，若它们就是完整的非固有值集，参数 \(a_i\) 只能全部相同。若公共参数为 \(a\)，目标缩放 \(L=aL',\ H=aH'\) 将 \(D_{a,t}\) 化为 \(D_{1,t/a^3}\)，已有的单束经线论证遂排除它们。因此这个曲线族的任意有限非空并都不能充当完整非固有值集。

对首一参数式 \((s^6+s^2,s^9+As^5)\) 或主报告中的首一七参数族，首项比给出的极限均为一。它们如果是分量，便与任何 \(a\ne1\) 的 \(D_{a,t}\) 不相容。同为首一的不同分量及单条 \(A=3/5\) 曲线仍通过这项必要检验。

[已有单束结果](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/blob/11b6b98b322c2e12005eb19e0732b02b8ace34c3/research/JC-plane-A-one-exclusion-20261202.md) · [前篇两束结果](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/blob/11b6b98b322c2e12005eb19e0732b02b8ace34c3/research/JC-plane-two-pencils.md)

运行 `python3 verify_common_leading_coefficient.py`。程序用 SymPy 在有理函数域核对参数方程与双向参数恢复，并用多项式运算核对单分量及双分量的最高权部分。Keller 必要条件取自上述定理 1。
