# 从终式方向反推第一边上界

## G2929a　单个非零轨道

先对 G251 的任一条边取非零根轨道。记其斜率和边参数为 $K,R,W,j=R-K$，公共底在该根的重数为 $\mu$。置 $J'=j\mu-W$。只有 $J'>0$ 时可能有外端。终式图 $t$ 若以这一轨道为首项，则 $b_t/A'_t=R/K$。用
$$
             a_t=\frac{A'_t}{K g_t},\qquad
             \theta_t=\frac{K L_t}{A'_t}.
$$
这里 $a_t$ 为正整数，因 $g_t$ 同时整除 $A'_t,b_t$。在 $X=x-c=w^{-K}$ 的一条确定首根上，$U$ 固定一般时，此图贡献 $p a_t m_t$ 个 $y$ 根，$V$ 对 $w$ 的极阶为 $q\theta_t$。这是将 G2875b 的 $p(A'_t/g_t)m_t$ 个根按 $K$ 个首根均分，旋转对它们传递。首根总重数 $p\mu$，故 $\sum_t a_t m_t\le\mu$。

由 G251d 的端点不等式，按 $w$ 的权归一，
$$
           W\le\theta_t+\mu(j-(p+q)\theta_t),\qquad
                  \theta_t\le J'/((p+q)\mu-1).
$$

## G2929b　轨道内总和

由于各 $m_t\le\mu$，
$$
 \begin{aligned}
   \sum_t\ell_t
   &=\sum_t a_t m_t\left(p+q-\frac1{m_t}\right)\theta_t\\
   &\le \sum_t a_t m_t\left(p+q-\frac1\mu\right)
                         \frac{J'}{(p+q)\mu-1}
     \le J'.
 \end{aligned}                                                  \tag{2929}
$$
取等必须有且只有一张终式图，$a_t=1,\ m_t=\mu$，并且 $\theta_t$ 取到上界。反之这些条件足够。若有非零份额分配给有限轴，或在该轨道内还有真正降重，则必为严格不等式。
