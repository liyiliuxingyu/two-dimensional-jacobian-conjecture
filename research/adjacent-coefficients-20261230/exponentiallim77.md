# 复数等比列的非零极限

## G4842a　平移一个格点

记 $Y_k=q^2[\widetilde F]_k/w_k$。因 $D=o(q)$，在 $I$ 及相邻格点上最终都有 $2D<k<N$，故 G4833 给出 $Y_{k+1}=\lambda_q Y_k$，$\lambda_q\ne0$ 为复数。对 G4841 所用的固定测试函数，
$$
  q(\lambda_q-1)\sum_k Y_k\psi(k/q)
       =\sum_k Y_k q\big(\psi((k-1)/q)-\psi(k/q)\big).
$$
右边的测试函数连同前两阶导数一致趋于 $-\psi'$。记 $U_*=P_*/W$，取一个使 $\int U_*\psi\ne0$ 的测试函数，可知 $q(\lambda_q-1)$ 收敛到某有限复数 $\lambda$。

## G4842b　与凸性的矛盾

对任意测试函数过极限得
$$
                     \lambda\int_I U_*\psi=-\int_I U_*\psi' .
$$
所以 $U_*'=\lambda U_*$，从而 $\log|U_*|$ 在 $I$ 内部为仿射函数。于是 $\log|P_*|=\log W+\log|U_*|$ 为凸函数，违反 G4840。

故不存在 $D=o(q),\ mD\to0$ 的相邻三项无界次数序列。结合 G4827、G4838 可知所有相邻三项解的 $D$ 有统一上界。否则可选 $D\to\infty$，相应 $q\to\infty$，依次使用上述三个结论即矛盾。该上界尚未有效化。
