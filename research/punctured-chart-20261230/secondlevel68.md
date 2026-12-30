# 第二层把一次式限制在一个二次方程上

## G4087a　消去常数 c

设 $h\equiv2\bmod3$。以 $A,B$ 为 G4084、G4085 的两个级数，置
$$
         Y=(\alpha-1)A/F,\qquad Z=\beta B/F,\qquad
                         D=G^2Y/2+G Z .
$$
直接按 $z$ 展开 G4082，$Z_2/(c_0\alpha l)=c A+D$，这里用了 $c_2=0$。由 G4083，$c=-D_{n-2}$，还要同时有
$$
                  D_{n-1}+2bD_{n-2}=0,\qquad
                         D_n-bD_{n-2}=0 .
$$

## G4087b　两个残差有同一因子

令 $\Delta=bd^2-4bde+e^2$。用 G4086 分别从 $A_n=b,A_{n-1}=-2b$ 和 $B_n=-bd+2be,B_{n-1}=2bd-e$ 递推。逐项代入
$$
  D_j=(d^2Y_j+2deY_{j-1}+e^2Y_{j-2})/2+d Z_j+e Z_{j-1}
$$
得到
$$
      D_{n-1}+2bD_{n-2}=-\frac n2\Delta,\qquad
            D_n-bD_{n-2}=\frac{5h+2}{6}\Delta .
$$
有理函数恒等式见 [quadratic68.py](quadratic68.py) 和[输出](quadratic.log)。因此 $\Delta=0$。两个残差不是两个独立的限制，直接对它们取结果式会得到恒零。
