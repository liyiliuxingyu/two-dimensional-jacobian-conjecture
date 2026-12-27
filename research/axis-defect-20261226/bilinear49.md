# 用三个有限交数写成双线性式

## G2059a　全体伴随分量间的公式

对两条不同分量 $C,C'$，记 $c(C,C')$ 为两者共有的远支标号数。若来自同一条像，则恒为零。定义对称双线性式
$$
   \mathcal Q(C,C')=
      \frac{(Nr+1)P_C P_{C'}-Nr A_C A_{C'}-h V_C V_{C'}}{r}.
$$
这里 $P_C$ 是到底直纹面基线的次数，$A_C,V_C$ 为 (2054) 的有限交数。则
$$
       \boxed{\quad I_{\rm fin}(C,C')=
                    \mathcal Q(C,C')-\beta\, c(C,C').\quad}   \tag{2059}
$$
左侧只计 $\mathcal S$ 上相交处的曲面交数，尚未把像曲线正规化。确实由 (2055) 扣除 $N u_C u_{C'}+\sigma\sigma' rh v_Cv_{C'}$，再由 (2058) 扣掉 $\beta$ 乘共有标号数。用
$$
         u_C=P_C-A_C,\quad \sigma r v_C=P_C-V_C,\quad
         B_C=N(P_C-A_C)+(h/r)(P_C-V_C)
$$
化简即得。不需两条分量亏格为零。$\mathcal Q$ 的值为整数，因为 $V_C\equiv P_C\bmod r$。

## G2059b　与临界线的复核

$\mathcal D$ 的闭包是一条截面，只有 $\rho=1$ 的近支，$P_{\mathcal D}=V_{\mathcal D}=1,\ A_{\mathcal D}=0$。其近支和其他近支的交数仍为 $N$。故同一推导给
$$
      I_{\rm fin}(C,\mathcal D)
       =\frac{(Nr+1)P_C-h V_C}r
       =d V_C+\sigma(Nr+1)v_C=D_C .
$$
这是对 G326 的独立复核。$\mathcal A$ 自身是纤维，沿它 $L$ 恒零，不直接套用 (2054)，与它相交应使用 $A_C$。
