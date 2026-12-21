# 非零一次项会引起什么

## G845a　两个低次余量

暂设 $a\ne0$。定义
$$
             E=B_T-(D/a)A_T,\qquad N=B_f-(D/a)A_f .
$$
(844a) 给 $\deg_T E\le0,\ \deg_T N\le1-r$，因为 $A_T,A_f$ 次数分别至多 $q-1,q-r$。故 $E,N\in\mathbb C[f]$，且 $r>1$ 时 $N=0$。由 (844a) 还得 $C$ 的次数恰为 $r$，首系数为 $ap/q$。交换两个偏导给
$$
                     C'A_f-bA_T=a E' .                       \tag{845}
$$
这里 $C'$ 是关于 $T$ 的导数，$E'$ 是关于 $f$ 的导数。

## G845b　再按奇偶分开

有
$$
          dV-(D/a)dU=N\,df+E\,dT+v\,dD .
$$
与 $dU$ 取外积，使用 $2v\,dv=dM$，与 (843a) 比较。约去 $2v$ 的分母后，在基 $1,v$ 下分别得到
$$
 \begin{aligned}
    2aME'+a(E M_f-N M_T)&=c(3H M+H^3),\\
    2(E A_f-N A_T)+a(C'M_f-bM_T)&=c(M+3H^2).
 \end{aligned}                                               \tag{845a}
$$
比较合法，因为 $M$ 是关于 $T$ 的非恒定一次多项式，不是 $\mathbb C(f,T)$ 中的平方。保留 $N$ 是必要的，$r=1$ 时仅凭 (844a) 不能令它为零。
