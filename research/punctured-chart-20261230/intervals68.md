# 零点截出的两个区间

## G4122a　使左右系数相同

取任一 $x$ 满足 $x^2=(1-z)^{-1}$。令 $\mu_j=(C)_j/j!>0$，定义
$$
           v_j=\sqrt{\mu_j}\,x^j P_j(z),\qquad
           l_j=\sqrt{(j+C)(j+1)},\qquad l_{-1}=0 .
$$
G4121 递推乘 $x^{j+1}\sqrt{\mu_j}$，用 $\mu_{j+1}/\mu_j=(j+C)/(j+1)$，得到
$$
      l_j v_{j+1}+l_{j-1}v_{j-1}
                 =\left((j+C-d)x+\frac{j+d}{x}\right)v_j .
$$
这里 $v_{-1}=0$。没有预设 $x$ 为实数。

## G4122b　两次都有非零向量

令 $L=M-r+1$，有 $M-r\ge1$。取两个整数区间
$$
          I_0=[0,M-r-1],\qquad I_1=[L,M-1] .
$$
每段两侧紧邻的值都是零。第一段含 $v_0=1$，第二段含非零的 $v_L$，否则 $v_{M-r},v_L$ 相邻同时为零。

将递推乘 $\overline{v_j}$，逐段相加。左侧是段内相邻乘积实部的带权和，故为实数。于是每段都给
$$
      \operatorname{Im}\left((m_I+C-d)x+(m_I+d)/x\right)=0,\qquad
                 m_I=\frac{\sum_{j\in I}j|v_j|^2}
                               {\sum_{j\in I}|v_j|^2} .
$$
两个平均值严格有序。
