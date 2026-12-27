# 饱和情形的整数势函数

## G2153a　完全由两组整数给定的边值

仍固定取满的块。在 $K'$ 的树上定义
$$
 \begin{gathered}
  y_r=1\quad(r\in\mathcal A),\qquad
  y_r=-p_r\quad(r\notin\mathcal A),\\
  H(v)=k(v)^{\mathsf T}y,\qquad
                  \Phi(v)=N_0-k(v)^{\mathsf T}m .
 \end{gathered}                                                \tag{2153}
$$
$k(v)$ 用换底后的共同长度。则
$$
       \sum_r y_r=1,\qquad
       K'y=D_{K'}\mathbf1_{\mathcal A},\qquad
                    \Phi(r)=0\ \text{在每个叶}.              \tag{2153a}
$$
第一式由 G2152b。第二式由 G2148b 在每轨道只有一叶且 $\Omega=0$ 时乘 $g$，此时同高标记向量 $g z$ 就是指示向量，异高向量 $g b'$ 就是非取满末线上的 $p_r$。第三式由 G2151a。特别在取满叶 $H$ 等于自身深度，在其他叶为零。两函数在各内点满足 G2149a 的加权平均条件，故在非根内点 $H,\Phi$ 都严格正。

## G2153b　沿任意内部方向作一次测试

设 $v$ 是树上正整数深度 $d$ 的非叶点。取通过该点的共同截断，保留严格小于 $d$ 的项，再加 $\lambda Y^d$，$\lambda$ 为一般常数。以 $P_\lambda(Y)$ 表示这条截断。它与每个叶的差阶恰为 $k_r(v)$，均严格低于 $E_r$。由 G2145b，$U(Y,P_\lambda(Y))$ 在零处极阶为
$$
                    g\Phi(v)>0 .
$$
该截断在本块有 $\Phi(v)$ 个实际测试点。它们在 $S$ 走 $g$ 周时全轮换，因为 $U(Y,P_\lambda(Y))$ 在零点有单个极点，所有 $g\Phi(v)$ 个点按一次大圆全轮换。记任一点的高度为 $W_\lambda$。由 G2146 取满时的等式以及 $W_*$ 单值，
$$
              \boxed{\quad
             b_g(W_\lambda-W_*)=H(v)/\Phi(v) .\quad}          \tag{2153b}
$$
若深度为有理数，按 G2151b 加深换底，$H,\Phi$ 同乘相同倍数，因此此式仍适用。
