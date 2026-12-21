# 齐次因子的重数公式

## G525a　从参数曲线齐次化

把 G519 的各极组按曲线像分类，记不同曲线的不可约方程为 $J_i(X,Y)$。同一个类中 $\delta,m$ 暂时允许不同。$X,Y$ 不同时为零。确实在 $W=0$ 的根处二者都有极点，因为 $q,p>1$ 且 $\Phi,\Psi$ 根单纯。其余有限点由两终式互素给出，无穷处二者取非零值。在 $\mathbb P^1\times\mathbb P^1$ 中参数像是闭的，故没有遗漏仿射原点的可能。可取 $J_i(0,0)=1$。

写 $a_i=\deg_Y J_i,\ b_i=\deg_X J_i$。定义
$$
 \begin{aligned}
          N_i&=\max\{qj+pk:[X^jY^k]J_i\ne0\},\\
          P_i(u,v,w)&=w^{N_i}J_i(u/w^q,v/w^p).
 \end{aligned}                                                  \tag{525}
$$
$P_i$ 关于 $w$ 首一且不被 $w$ 整除。倒置 $w$ 后它是不可约元的单位倍，所以在原多项式环也不可约。

取 G524 的一般 $u,v$。$P_i(u,v,w)$ 的根与曲线上 $Y^q/X^p=v^q/u^p$ 的一般点一一对应。由 $X,Y$ 可唯一恢复 $w$，理由仍是 $p,q$ 互素。这里避开曲线奇点、无穷点及参数映射的分歧值，这些有限集落在一般比值以外。$P_i$ 作为 $w$ 的多项式一般无重根。每个点在本组恰有 $\delta_\alpha$ 个 $z$ 原像，故
$$
                 N_i=pqm_\alpha/\delta_\alpha
                                \qquad(\alpha\text{ 属于 }i).  \tag{525a}
$$
又由 $\gcd(m_\alpha,\delta_\alpha)=1$，同一类的 $m,\delta$ 实际上都相同。$s_\Phi,s_\Psi$ 由 (519a) 也随之确定。

## G525b　先数提升，再除共同重数

不同 $P_i$ 一般没有共同的 $w$ 根。按 (524a)，每一个 $P_i$ 的一般根接收该类每一组的 $\delta_\alpha R\lambda_\alpha$ 个提升。在原关系上每个伸缩后的 $H$ 值重复 $Rh$ 次。比较趋于同一根的小圆盘内的根数，并用 (524b)，得到
$$
 \boxed{\quad
       \mathcal P_*=\prod_i P_i^{c_i},\qquad
       c_i=\frac1h\sum_{\alpha\text{ 属于 }i}
                             \delta_\alpha\lambda_\alpha
                      \in\mathbb Z_{>0} .\quad}                \tag{525b}
$$
这是一般 $u,v$ 上首一多项式的等式，故为多项式恒等式。特别有
$$
 \begin{aligned}
        n&=\sum_i c_iN_i,\\
        a_*=\deg_v\mathcal P_*&=\sum_i c_i a_i\le a_0,\qquad
        b_*=\deg_u\mathcal P_*=\sum_i c_i b_i\le b_0 .
 \end{aligned}                                                  \tag{525c}
$$
同一类即使由许多组构成，也只按 (525b) 贡献重数。若只知道各自的局部曲线而不知道有界性，不能照搬这个公式。
