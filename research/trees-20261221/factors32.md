# 多条分量的逐点整除性

## G713a　所有非平凡因子按顺序出现

按 $a(i)$ 非降给分量编号，同一位置的次序任选。令
$$
                  D_j=\prod_{a(i)\le j}\beta_i,\quad D_0=1 .
$$
由 (711)、(712a)，
$$
             r_i=\frac{n_{a(i)}}{\beta_i}
                  \ge\frac{D_{a(i)}}{\beta_i}
                  \ge\prod_{i'<i}\beta_{i'} .
$$
乘以 $\beta_i-1$ 再相加，首尾必相同。因为 (712c) 和初等乘积展开给出
$$
        \sum_i(\beta_i-1)r_i=\prod_i\beta_i-1
                      =\sum_i(\beta_i-1)\prod_{i'<i}\beta_{i'} .
$$
所以每个 $\beta_i>1$ 的位置两步都必须取等。特别，同一位置不可能有两个 $\beta_i>1$，否则排在前者有严格式。因此
$$
 \begin{gathered}
      \beta_i>1\quad\Longrightarrow\quad
             r_i=D_{a(i)-1},\qquad n_{a(i)}=D_{a(i)},\\
      \beta_i=1\quad\Longrightarrow\quad r_i=n_{a(i)},\\
      n_jv_{j+1}-n_{j+1}v_j=D_j .
 \end{gathered}                                                \tag{713}
$$
末式由 G712b 的差分再加一次。这是从截面端开始的顺序，反向不一定成立。

## G713b　各位置的比值严格递增

由 (713)，
$$
           \frac{v_j}{n_j}=\left\lfloor\frac wh\right\rfloor
                      +\sum_{a<j}\frac{D_a}{n_a n_{a+1}},
      \qquad
           \frac{e_i}{R_i}=\frac{v_{a(i)}}{n_{a(i)}}
                                    +\frac1{m_i'n_{a(i)}} .   \tag{713a}
$$
第二式是 (711a)。故 $v_j\ge0$，且只有 $j=1,w<h$ 时为零。特别对于 (698) 的极轴行，若 $s>h$，则每条极轴满足
$$
             \lambda_i\ge \lfloor s/h\rfloor R_i .
$$
这给出与 (244b) 相容的逐点整数约束。单条极轴时可从 (711)–(713) 得 $r_i=1$ 或 $\beta_i=1$，再用 (702) 确定其截断数。
