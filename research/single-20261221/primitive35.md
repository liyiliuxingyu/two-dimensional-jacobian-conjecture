# 留数是公共原函数的唯一障碍

## G872a　两张图上的一形式

称一形式公共，是指在两套坐标中系数均为多项式。对任意 $H\in\mathcal R$，有等价式
$$
            \Lambda(H)=0
          \quad\Longleftrightarrow\quad
              H\Omega=d\alpha\ \text{且 }\alpha\text{ 公共} . \tag{872}
$$
必要的留数条件已在 G871 中证明，那里只需 $\alpha$ 公共。反向在两图先分别取
$$
  \alpha_1=-I_H\,dX,\qquad
  \alpha_2=\left(\int_0^T H(t,f)(t f^{k+1}+D(f))^{k-2}\,dt\right)df .
$$
此处 $H(t,f)$ 使用第二图的多项式表示。两式的外微分都是 $H\Omega$。在重合处 $\alpha_2-\alpha_1$ 只有 $df$ 项。它是闭形式，所以该项系数与 $T$ 无关，属于 $\mathbb C[f,f^{-1}]$。在 $T=0$ 读取，其唯一可能妨碍 Laurent 原函数存在的 $f^{-1}$ 系数就是 $-\Lambda(H)$。

## G872b　拼合

当 $\Lambda(H)=0$，把原函数的非负次与负次分开，得到
$$
        \alpha_2-\alpha_1=d(P(f)+Q(X)),\qquad
                  P\in\mathbb C[f],\quad Q\in\mathbb C[X].
$$
于是 $\alpha=\alpha_2-dP(f)=\alpha_1+dQ(X)$ 同时满足两边的要求。这证明 (872)。

特别 (868a) 就是 $H=1$。即使 (871a) 对某个二元子代数成立，也只对每个元素分别给出原函数。它本身未给出满足 (866a) 的两个生成元。下两章说明这个留数在整个交环上绝不恒零。
