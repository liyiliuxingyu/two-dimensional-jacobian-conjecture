# 末顶点在原直线之外时的一张图

## G1514a　十一与八

考虑 G1513a 的唯一十四次候选，以下排除只用这里的矩形、边和终点数据。唯一根移到零，取
$$
     X=1/Z,\qquad Y=\kappa Z^2+Z^3t,\qquad
                         [P,Q]_{t,Z}=\lambda_0 Z .
$$
由 G1371，$P,Q$ 在图中是多项式。按 $(-1,4)$ 权取到的公共底为 $XY^3(X^4Y-\gamma)^8$，其中 $\gamma\ne0$。终点 $N=4,\ s_*=3,\ v_*=1$ 的终指数为 $1-5/12=7/12$。在 $r=Y^{-1/4}$ 下，故可代
$$
      X=a_1r+a_2r^2+\xi r^{7/3},\qquad a_1^4=\gamma .
$$
于是 $t=Z(X^4Y)-\kappa/Z=\gamma Z+b+Z^{-1/3}u+\cdots$，其中 $u$ 是 $\xi$ 的非退化一次式。确实 $X^4Y$ 在 $r^{4/3}$ 项首次移动，更低的非恒次项至多 $r$ 一项。

写 $T=t-\gamma Z-b$，对 $P,Q$ 分别取 $n=3,2$。由首面和整个终点上的极阶 $n/3$，有
$$
           Z^jT^i:\qquad i+j\le11n,\qquad 3j-i\le n .
$$
最高总次式为常数乘 $(T+\gamma Z)^{3n}T^{8n}$，特别 $Z^{3n}T^{8n}$ 项不为零。联立得 $j\le3n$，等号只在此项。

## G1514b　移动到原直线

令
$$
   \begin{gathered}
     T=1/s,\qquad Z=a/s+c+d s+e s^2+w s^3,\\
     a=-1/\gamma,\quad c=-b/\gamma,\quad
     d=-\kappa/(\gamma a),\quad e=\kappa c/(\gamma a^2).
   \end{gathered}
$$
由 $Y=Z^3(1/s+\gamma Z+b+\kappa/Z)$，括号内负一次至二次的项全消去。故在 $s=0$ 有 $X=0$，$Y$ 趋于 $a^3\gamma w+$ 常数，斜率非零。代回后的 Laurent 多项式正则。又最高 $s$ 次数为 $n$，故
$$
  P=D(w)s^3+d_2(w)s^2+d_1(w)s+d_0(w),\qquad
                 Q=H(w)s^2+F(w)s+E(w).
$$
其中 $D,H$ 的次数是九、六，且 $D(0)=H(0)=0$。事实上达到 $s^n$ 的项必须 $3j-i=n$，且 $Z$ 的每个因子均用 $ws^3$，所以 $j\ge1$。因 $B_0=1$ 还有 $\deg E=2$。
