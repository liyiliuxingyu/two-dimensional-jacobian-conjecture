# 单项式首式和每个终式的系数向量

## G3087a　旋转给出的单项式

取 $b=3,\ r>W$，记全部终式的集合为 $I$，每个高重根的每条正轨道给一张图。固定 G3050 的参数，沿 $i$ 写首式
$$
   Z=s\,\gamma_i w^m+\cdots,\quad
   V=s^q K_i(w)+\cdots,\quad U=s^p H_i(w)+\cdots .
$$
第一式由 G3070 和旋转。具体地，换 $s\mapsto\xi s,\ w\mapsto\xi^{-q}w$，$\xi^p=1$，使 $x,y$ 不变。于是任何 $s^j w^a$ 满足 $a\equiv mj\bmod p$，因 $mq=pd+1$。对 $Z$ 用 $m<p$ 及准确次数 $m$，故 $\gamma_i\ne0$，且没有低于 $m$ 的同阶项。

记 $\Gamma_e\subset\mathbb C^I$ 为 $\mathcal R_{k_e}$ 全体元素在第 $i$ 个终式的 $s^{k_e}w^{a_e}$ 系数，逐个除以 $\gamma_i^{k_e}$ 后得到的向量空间。由 G3084，$1\le e\le m$ 时有
$$
       \Gamma_e\simeq\mathcal R_{k_e}/\mathcal R_{k_e-1}.
$$
另取 $\Gamma_0$ 为常数向量的空间，$k_0=a_0=0$。

## G3087b　读取任意首项

若 $F\in\mathcal F_j,\ 0\le j\le p$，其在所有终式的 $s^j$ 系数各自除以 $\gamma_i^j$ 后，是一个向量多项式
$$
             \sum_{0\le e\le\lfloor mj/p\rfloor} v_e w^{mj-pe},
                  \qquad v_e\in\Gamma_e .
$$
反之可以任意选择各 $v_e$。确实，G3082b 中只有 $F_{j-k_e}$ 在其权达到 $k_e$ 时对这一项有贡献。反向取任意代表乘 $Z^{j-k_e}$ 后求和即可。各张图上用同一组代表，所取得的不是逐图独立选择的系数。
