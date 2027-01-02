# 用排列重新计算三个归一化系数

## G5009a　按外部标号的排列数计算

令 $R=A^2+3V-S_*$。直接平方，$R$ 从三次开始而且
$$
 R=L-C-J(R)+Q(R),\quad
 L=\frac{2W}A,\quad C=\frac{U_4-9V^2}{2A^2},\quad
 J(P)=\frac{3VP}{A^2},\quad Q(P)=\frac{P^2}{2A^2}.
$$
对 $m$ 个外部标号，$A^{-h}$ 的对应系数是将它们按序排入 $h$ 个允许空的列表的方案数，等于 $(m+h-1)!/(h-1)!$。故在 $L,C$ 中每个三元集和四元集分别给
$$
             2\cdot6(n-3)!\,m_T,\qquad
                     (24/2)(n-3)!\,H_Q .
$$
两者的公因子恰是 $B_n$。

## G5009b　代入主项后的因子

$J(L)=6VW/A^3$。先指定二元集再指定三元集，因子为 $6\cdot2\cdot6(n-3)!/2!=3B_n$。$Q(L)=2W^2/A^4$。指定有序的两个三元集，因子为 $2\cdot6^2(n-3)!/3!=B_n$。相交的标号集一律给零。于是
$$
 \begin{aligned}
 [I] (C+\tfrac43J(L))/B_n
     &=\sum_{|Q|=4}H_Q+
          4\sum_{|T|=3}m_T\!\!\sum_{\substack{|J|=2\\J\cap T=\varnothing}}\!\!m_J,\\
 [I]Q(L)/B_n
     &=\sum_{|T|=3}m_T\!\!\sum_{\substack{|T'|=3\\T'\cap T=\varnothing}}\!\!m_{T'} .
 \end{aligned}
$$
只在标号数足够时用阶乘计算，标号不足的和为空。
