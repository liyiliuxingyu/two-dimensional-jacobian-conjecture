# 分离根组给出的整列负次系数

## G1533a　逐个主部

沿用 [G276](../square-20261219/discs19.md) 的记号。以 $\lambda$ 表示 $z\to\infty$ 时的有符号极阶，根变量另记作 $T$。设
$$
 V=c\prod_i\prod_{a=1}^{qm_i}(T-b_i-\beta_{ia}),\quad
 \lambda(c)=qC,\quad\lambda(\beta_{ia})\le\rho_i,\quad
 d_{ij}=\lambda(b_i-b_j)>\max(\rho_i,\rho_j).
$$
令 $E_i=C+m_i\rho_i+\sum_{j\ne i}m_jd_{ij}$。对整数 $l,k\ge1$，在 $T=\infty$ 开根。存在与 $k$ 无关的 $A_{ir}$ 使
$$
 \begin{split}
 [T^{-k}]V^{l/q}
   &=\sum_i\sum_{r=1}^k\binom{k-1}{r-1} b_i^{k-r} A_{ir},\\
 \lambda(A_{ir})&\le lE_i+r\rho_i .
 \end{split}                                                  \tag{1533}
$$
特别当 $\eta_i\ge\max(\lambda(b_i),\rho_i)$ 时，第 $i$ 组对这一系数的贡献至多有极阶 $lE_i+\rho_i+(k-1)\eta_i$。这允许 $\eta_i$ 为负。中心可在同一个圆盘中移动。

按 G276b 把各首一组在 $T-b_i$ 处开根，记第 $i$ 组降次为 $h_i$。固定各 $h_i$ 后的乘积为有理函数。它在 $b_i$ 处的 $(T-b_i)^{-r}$ 系数来自
$$
        h_i=lm_i+r+\sum_{j\ne i}n_j,\qquad n_j\ge0 ,
$$
其中 $n_j$ 表示其他组的 Taylor 次数。故这个系数的极阶至多为
$$
 lE_i+r\rho_i-\sum_{j\ne i}
            \big(h_j(d_{ij}-\rho_j)+n_j(d_{ij}-\rho_i)\big).
$$
在统一分母的级数域中对所有这些项求和收敛，定义其和为 $A_{ir}$。只有一组时只有一项。对有限截断先作部分分式分解，在无穷展开主部后即有 (1533)。总降次超过 $l\sum m_i+k$ 时，整个乘积对左边贡献为零，而右边各主部之和也为零。取极限证明所需恒等式。此段说明为何不能给每个主部各自强加总降次截断。

## G1533b　等号项的识别

令 $H_i(\xi)$ 为第 $i$ 组各 $\beta_{ia}/z^{\rho_i}$ 的剩余值所成的首一多项式。则 $A_{ir}$ 在极阶 $lE_i+r\rho_i$ 处的系数为
$$
              c_i[\xi^{-r}]H_i(\xi)^{l/q},\qquad c_i\ne0 .
$$
其中 $c_i$ 是首系数和所有外组中心差的相应首项之积，根按同一选择。理由是上面的严格分离迫使每个外组都取 $h_j=n_j=0$，内组只取 $h_i=lm_i+r$。这一说明既可用来证明严格性，也可检查不同共轭组间的抵消。一般不声称 (1533) 的最大值必定取到。
