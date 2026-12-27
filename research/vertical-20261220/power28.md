# 任意两个特殊分量的幂次行列式

## G569a　计算全部权

采用 G568 的 $C=1$，按 (568) 写
$$
        P(\eta)=\eta^{a-1}R_0(\eta^a),\qquad
               r=a-1+a\deg R_0 .
$$
缩放 $\xi,\eta$ 使 $c_0=1$，$P$ 首一。若原来的 $P$ 首系数为 $p_r$，只须求非零常数 $u,v$ 满足 $uv=c_0,\ u=p_r v^r$。同步缩放 $w,f,Q$。记
$$
  X_1=f\eta=wQ^2-b_0 Q-1,\qquad
           z=\eta^a=Q X_1^a,\qquad b_0=(-1)^{a-1}R_0(0) .
$$
故 $P(\eta)/f=Q X_1^{a-1}R_0(Q X_1^a)$。由
$$
           dw\wedge dQ=a f^a\,df\wedge d\eta,\qquad
              \omega\propto\xi^a\,d\xi\wedge d\eta
$$
及 $\xi=f-P(\eta)$，在缩放两个目标后必须有
$$
\begin{aligned}
    U&=wQ^2+2B(w)Q+F(w),\quad 2B(0)=-b_0,\\
    V&\in\mathbb C[w,Q],\qquad \deg_Q V=mr,\\
    J&:=\det\frac{\partial(U,V)}{\partial(w,Q)}
              =\big[ Q X_1^{a-1}R_0(Q X_1^a)-1\big]^a .
\end{aligned}                                                   \tag{569}
$$
与 G559 相同，$\deg B=d+1,\deg F=q$。$J$ 的最高 $Q$ 次为 $mr+1$，其系数为 $w^{ar}$，因为先在括号内取 $X_1$ 的 $r$ 次幂，再把整个括号取 $a$ 次幂。取权 $(1,d)$，由 (523a) 及二次系数的次数得到 $\rho(V)\le p$，而 $p= r(q a+d)$。由 $p-dmr=ar$，$I=[Q^{mr}]V$ 次数至多 $ar$。比较最高次得
$$
                   mr I-2w I'=w^{ar} .
$$
所以 $I=w^{ar}/r$，因 $mr-2ar=r$，而次数界内无齐次解。

## G569b　从高往低的一般递推

置 $L=Q+B/w,\ G=F-B^2/w$。将 $V,J$ 分别对 $L$ 展开为 $\sum v_i(w)L^i,\sum H_i(w)L^i$，越界项为零。此时 $(w,L)$ 的行列式仍为 $J$。比较各次项给
$$
         H_i=(i-1-2\theta)v_{i-1}+(i+1)G'v_{i+1},
                    \qquad 0\le i\le mr+1 .                   \tag{569a}
$$
在 Laurent 多项式环中，对奇数 $j$，$j-2\theta$ 可逐项求逆。由全部偶数 $i$ 从高到低决定奇下标的 $v_j$，最后要求 $G'v_1=H_0$。对偶数 $j$，右端 $H_{j+1}-(j+2)G'v_{j+2}$ 的 $w^{j/2}$ 项必须为零。核对应可加上的 $U$ 的幂，但只对满足所有方程的差解使用这一解释。这里先取必要条件，不省略任何共振条件来宣称解的存在。
