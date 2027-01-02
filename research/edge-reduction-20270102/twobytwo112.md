# 六阶必要条件化为二阶行列式

## G7618a　两次不带除法的组合

对任意四列数 $V=(V_2,V_3,V_4,V_5)$ 定义
$$
        J=3y-x^2,\qquad
        \mathcal C(V)=2w_4(3V_3-x V_2)+J V_5 .
$$
按 [G7617](fourbyfour112.md)，用三倍第二行减去 $x$ 倍第一行，消去 $b^2$，得到
$$
                  3 E_3-x E_2+2\kappa J b=0 .
$$
再由 $E_5-4\kappa w_4 b=0$ 消去 $b$，必有 $\mathcal C(E)=0$。连同 $E_4=0$，这是对 $(1,\rho)$ 的两个线性条件。

## G7618b　精确的行列式因子

直接按 [G7617](fourbyfour112.md) 的第三列展开，余下小行列式化简为
$$
        \det W=-2\kappa\big(A_4\mathcal C(B)-B_4\mathcal C(A)\big).
$$
故有恒等式
$$
      \det M_6=6\kappa e_0
        \det\begin{pmatrix} A_4&B_4\\
                       \mathcal C(A)&\mathcal C(B)\end{pmatrix}.
$$
它不要求 $w_4$ 或 $J$ 非零。若它为零，仍要保证有首坐标一的核向量，且取回平方关系。不能仅以二阶矩阵奇异代替原方程组的可解性。
