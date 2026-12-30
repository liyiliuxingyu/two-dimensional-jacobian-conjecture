# 用缩放后的方程控制全部高阶导数

## G4452a　任意次求导

由 $a_k$ 的比值，
$$
  (k+1)(C+k)a_{k+1}=(M-k)(u+\tau k)a_k
$$
在 $k=M$ 取 $a_{M+1}=0$。乘 $Z^k$ 求和给出
$$
 Z(1+\tau Z)F_u''+\big(C+(u+\tau(1-M))Z\big)F_u'-Mu F_u=0 .
$$
记 $L=Z(1+\tau Z)$，$B_j=C+j+(u+\tau(1-M+2j))Z$。再求 $j$ 次导数得到
$$
       L F_u^{(j+2)}+B_j F_u^{(j+1)}
                  -(M-j)(u+\tau j)F_u^{(j)}=0 .
$$
验证归纳时 $B_j+L'=B_{j+1}$，$B_j'-(M-j)(u+\tau j)=-(M-j-1)(u+\tau(j+1))$。

## G4452b　简单根与比值

$F_u$ 的根不在 $L=0$ 上，见 G4450。在其他点若同时有 $F_u=F_u'=0$，逐次代入上式将使所有导数都为零，矛盾。故 $F_u'(z)$ 在 $\mathcal R_{\mathbb Q}$ 中可逆。

置 $R_j=z^j F_u^{(j)}(z)/(z F_u'(z))$。则 $R_0=0,\ R_1=1$，并且
$$
 (1+\tau z)R_{j+2}=-B_j(z) R_{j+1}+(M-j)(u+\tau j) z R_j .
$$
全部系数在 $\mathcal R$，左侧乘数可逆，因此 $R_j\in\mathcal R$。结论对任意 $M$ 成立，没有假设 $M<\pi$ 或根的模素数约化简单。
