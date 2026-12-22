# 与首系数的循环覆盖比较亏格

## G722a　两条完备曲线

仍不假设二次投影。设 $Y_U$ 是一般 $U$ 在 $F$ 上的完备光滑纤维，亏格为 $g_U$。该一般纤维几何整。确实在原仿射平面若 $U$ 有非平凡代数复合，则由相对代数闭包给出的中间曲线被一般直线有理支配，故为有理曲线。写 $U=R(L)$，$L$ 为原平面的有理函数，$\deg R>1$。取 $R$ 的一个极点换到无穷，则 $L$ 无有限极因子，因而为多项式。它满射，故 $R$ 也必为多项式，而 $R'$ 的根给出 $U$ 的临界点，矛盾。于是 $\mathbb C(U)$ 已在原函数域中相对代数闭，在 $F$ 中亦然。这里使用特征零的一般纤维判据。

置
$$
  G_0=\gcd(B_t,\{a_b:P(b)=0\}),\quad h_\lambda=B_t/G_0,\quad
               \lambda^{B_t}=P(t)
$$
并令 $g_\lambda$ 为 $\mathbb C(t,\lambda)$ 对应的光滑完备曲线的亏格。留出常数缩放，$\lambda^{h_\lambda}$ 的各零阶为 $a_b/G_0$，它们与 $h_\lambda$ 没有公共因子。因此这是次数 $h_\lambda$ 的循环覆盖。具体地，扩张是 Galois 的，自同构乘单位根。若次数更小，更低次幂已在底域中，与各零阶的公分母矛盾。

取有限集合 $\mathcal B$ 包含无穷、$P$ 的所有根和所有真轴的底值。记 $m=|\mathcal B|$。由 Riemann–Hurwitz，
$$
 \begin{aligned}
    2g_\lambda-2
       &=h_\lambda(m-2)-\sum_{b\in\mathcal B} g_b/G_0,\\
    2g_U-2
       &=q\sum_{b\in\mathcal B} S_b-n-\sum_{b\in\mathcal B} l_b .
 \end{aligned}                                                \tag{722}
$$
第一式中每点上有 $g_b/G_0$ 个不同原像，可在去掉单位后直接开根。第二式对 $Y_U\to\mathbb P^1_V$ 使用，次数是 $n=[F:\mathbb C(U,V)]$。一般切片避开有限奇点和切点，有限分歧阶来自 $\omega$ 的真轴，合计 $q\sum S_b$。其余分歧在 $V$ 极点，合计 $n-\sum l_b$。这些极点均在 G716 中已经补进。

## G722b　非负整数的精确求和

置 $M=|\Gamma|\ge1$，$\Gamma$ 为 G663b 的高重根集合。按 (721) 定义
$$
  E_b^U=\begin{cases}
     (2-qg_b-T_b)/2,& b\in\Gamma,\\
     (qg_b-T_b)/2,& b\notin\Gamma .
  \end{cases}
$$
皆为非负整数。则
$$
 \boxed{\displaystyle
   g_U=(M-1)(qG_0-1)+qG_0
             \left(g_\lambda+\sum_{b\in\Gamma}(g_b/G_0-1)\right)
                        +\sum_{b\in\mathcal B}E_b^U .
      }                                                       \tag{722a}
$$
确实 $\sum_{b\in\mathcal B}D_b=m-2$，$\sum n_b=n$。由 (722) 第二式，
$$
            2g_U-2=(m-2)N-\sum_b T_b .
$$
代入 $T_b$ 再用第一式整理即得。多列一个一般底值不会增加右边。
