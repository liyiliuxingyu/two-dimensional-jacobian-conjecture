# 高重底值上两坐标的首次分离相同

## G739a　用最高次项比较极阶

在 G737b 取同一平移及 $W=f^\sigma z$，有
$$
    U\sim f^{-A}P(z),\qquad V\sim f^{-C}Q(z),\qquad
    A=N(D_b-\sigma)>0,\quad \deg P=N=qB_t .
$$
因 $V$ 的 $W^{pB_t}$ 系数阶为 $-pB_tD_b$，故 $C\ge p A/q$，且 $\deg Q\le p B_t$。外积比较给出
$$
    A+C\ge-\sigma,\qquad
        C P'Q-A P Q'=\begin{cases}
                  0,&A+C>-\sigma,\\
                  1,&A+C=-\sigma .
                      \end{cases}                            \tag{739}
$$
最高次 $N+\deg Q-1>0$ 的系数必须消去。因此 $NC=A\deg Q$，从而
$$
               C=p A/q,\qquad\deg Q=p B_t .
$$

## G739b　普通分量排除直接终止

(739) 右端不可能为一。因为 G737b 的普通图在该位置贡献重复根。具体地，固定其一个开根截断，该分量与 $U=u$ 的 $qK_i$ 个一般点在相应开根图中都在 $1/R_i$ 阶以前重合，见 (700) 及 G701b 的根计数。这里 $qK_i\ge2$，且 $1/R_i>\sigma$，所以 $P$ 有重根。代入重根即与右端为一矛盾。

于是存在 $B_t$ 次多项式 $G$ 及非零常数使
$$
          P\propto G^q,\qquad Q\propto G^p .
$$
二者同一中心和阶给出的根簇完全对应。对任意一般常数 $v$，$V-v$ 在该中心缩放后次数已满 $p B_t$，极限根有至少两个不同值，所以首次分离阶同为 $\sigma$。

## G739c　整数与根重数

由 G735–736，记 $\ell_*=-\sigma/(D_b-\sigma)$。则
$$
 \begin{gathered}
    2\le\ell_*<(p+q)B_t,\qquad
                \ell_*\,\operatorname{ord}_zG\ne B_t
                          \quad(G(z)=0),\\
      L'-\frac{\ell_*}{B_t}\frac{G'}G L=1,\qquad
       L\in\mathbb C[z],\quad \deg L=\ell_* .                 \tag{739a}
 \end{gathered}
$$
这里的 $L$ 是新得到的多项式，和 G245 的底多项式 $R$ 满足同形方程，但未知量与重数不同。首轮未终止，进一步分离时必须重新计算 $A$，不能把它一直取成 $N(D_b-\sigma)$。
