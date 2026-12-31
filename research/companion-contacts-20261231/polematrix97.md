# 极小解消上的极阶方程

## G6389a　交矩阵

令 $M_{ij}=-E_i\cdot E_j$。$M$ 正定，非对角元非正。负定性用例外曲线的指标定理，可在每个奇点的仿射邻域应用 [Kollár 曲面奇点讲义定理 95](https://web.math.princeton.edu/~kollar/book/chap2.pdf#page=49)。写
$$
                K_Y=\operatorname{div}(dU\wedge dV)
                         =-2D-\sum_i m_i E_i .
$$
暂不假设 $m_i$ 非负。G6387 给每个 $E_i$ 光滑有理，由伴随公式
$$
           M m=(b_i-2)_i+2\epsilon,\qquad
                  b_i=-E_i^2\ge2 .
$$
其中 $\epsilon_i=D\cdot E_i$ 如 G6388。每一连通块右端非负且非零。

## G6389b　符号是严格的

若 $M u=v\ge0$，把 $u$ 分解为不交的正负部分 $u^+-u^-$。若负部不为零，则
$$
        (u^-)^t v=(u^-)^t M u^+-(u^-)^t M u^-<0 ,
$$
矛盾。所以 $u\ge0$。若某个 $u_i=0$，第 $i$ 行的非负性又迫使所有邻点的值均为零。因此在右端非零的连通块中解的所有项均正。对整阶数 $m_i$ 得 $m_i\ge1$。

另记 $d=M^{-1}\epsilon,\ \gamma=M^{-1}(b_i-2)_i$。有
$$
               d_i>0,\quad \gamma_i\ge0,\qquad m_i=2d_i+\gamma_i .
$$
例外集空时，相关向量和求和均按空集解释。
