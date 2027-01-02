# 每部分实际临界值的个数

## G5504a　一条轴在一块内的轨道

在 G5497 中 $U=s$ 走大圆一周，$p\beta$ 个连通部分作全轮换，第 $i$ 条标记上的 $pL_i$ 个点也作全轮换。一个标记的像若取本原参数，则 $pd_i$ 个高度作全轮换。投到部件及投到高度都是与轮换相容的映射。

固定一个部分，用 $p\beta$ 圈延拓。对第 $i$ 条标记在这一部分的点，这是一个长度 $L_i/\beta$ 的轮换。相应的不同高度数和每高度的点数分别为
$$
                c_i=\frac{d_i}{\gcd(\beta,d_i)},\qquad
                m_i=\frac{f_i\gcd(\beta,d_i)}{\beta}.
$$
这也可从 [G474](../widths-20261220/cosets25.md) 的陪集公式直接读出。

## G5504b　一条真轴时的等价式

组内只有一条真轴时，部分恰有一个临界值等价于 $d_i\mid\beta$，无须判断组内其他普通标记的高度。若连普通标记也没有，则 $\beta=\gcd(L,f_i d_i)$，条件化为 $d_i\mid L$。于是 G5499 给出
$$
               d_i\mid L\quad\Longleftrightarrow\quad R_i=G_i .
$$
原层上 [G2294](../mixed-traces-20261227/oneaxis51.md) 另有更强的单轴等式 $R_i/G_i=d_i/\gcd(d_i,L)$。本卷论证仅重新推出取一情形，范围也包括 [G470](../widths-20261220/together25.md) 的循环商组。
