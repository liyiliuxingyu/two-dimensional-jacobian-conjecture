# 核心覆盖与局部覆盖的关联图

## G2903a　核心覆盖

设 $I=\mathcal C\cup\{\infty\}$，置 $\alpha=\gcd(B,\{A_c:c\in\mathcal C\})$。由 G2894，核心 $x^{-1}(C)$ 的单值群由模 $pB$ 的各个平移 $-pA_c$ 生成。共有 $p\alpha$ 个部分，按模 $p\alpha$ 的相位标号。每部分有 $B/\alpha$ 张，在第 $i\in I$ 方向有 $\phi_i/\alpha$ 条边界。其亏格 $\gamma_{\rm core}$ 由
$$
            2\alpha\gamma_{\rm core}=2\alpha+B(n-1)-\sum_{i\in I}\phi_i     \tag{2903}
$$
给出。这里用各外围方向的外圈作核心边界，终式内圈没有计入。

## G2903b　每一类边都是一组同余

把各部分缩记为顶点，各公共边界圈记一条边。对每个 $i\in I$，有 $p\phi_i$ 条边，连向 $p\alpha$ 个核心顶点和 $p\beta_i$ 个外围顶点。由 $u$ 绕大圆的传递性，这三处都是各自的循环平移加一。可为每种边选择一个落在核心零顶点的起点，再以此确定该类外围顶点的起点。因此第 $k$ 条边连结
$$
                     k\bmod p\alpha,\quad k\bmod p\beta_i .
$$
同一对顶点间若有边，重数为 $\phi_i/\operatorname{lcm}(\alpha,\beta_i)$。沿该类边走出去再返回，核心顶点可改变量恰为 $p\beta_i$ 生成的子群。全部关联图的连通部分数为
$$
                    p\gcd(\alpha,\{\beta_i:i\in I\})=pD_0 .   \tag{2903a}
$$
末式由 $\beta_c$ 的定义、$B_c,A_c$ 的整除、$\beta_\infty$ 的定义和 G2886 直接得到。也可用此图独立检查分量数。
