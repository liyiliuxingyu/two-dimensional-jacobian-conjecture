# 两个三次因子的乘积

## G830a　必要条件

由 $dw\wedge dX=-dW\wedge dQ$，G815 给
$$
 \begin{gathered}
       U=WQ^2+2B(W)Q+F(W),\qquad
       V=W^2Q^5+\sum_{j=0}^4 v_j(W)Q^j,\\
       U_WV_Q-U_QV_W=P_1P_2,\qquad
       P_i=WQ^3-Q^2+c_i Q+1,\quad c_1c_2=1 .
 \end{gathered}                                               \tag{830}
$$
因为 $Q^2D(w)=P_1P_2$。本节以后 $B$ 表多项式。由 (829)，当 $X=0$ 时 $W=X+O(X^2)$。$U$ 在 $w,X$ 图正则，故
$$
                              B(0)=-1/2 .                    \tag{830a}
$$
在 $W,Q$ 上赋权 $(1,m)$，则 $w$ 的权至多 $q$，故由 (815) 仍有权界 $q,p$。比较 $Q=0$ 的普通线，特别有
$$
       \deg F=q,\quad \deg B\le m+1,\quad
                  \deg v_0=p,\quad \deg v_j\le p-mj .
$$

## G830b　只要求一个条件就能消去负幂

反过来，取任何满足 (830)、(830a) 的多项式，不另加次数上界。在 $w,X$ 上代入 (829)，(830a) 给 $U$ 正则，$U|_{X=0}=w+\text{常数}$。$V$ 至多有 $X$ 的负幂。由于
$$
                      U_wV_X-U_XV_w=-D(w)/X^2 ,
$$
若 $X^j$ 是 $V$ 的最低项且 $j<0$，则左端最低项恰为 $j[X^j]V$ 乘 $X^{j-1}$，因为 $U_w|_{X=0}=1$。若 $V$ 正则则不能有极点。因此 $j=-1$ 且 $[X^{-1}]V=D(w)$。这独立给出 (814b)，无需另作五个系数的消元。
