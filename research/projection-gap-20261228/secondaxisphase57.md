# 再下一项排除隐蔽的二重参数

## G3142a　只在六次轴上另取一项

本节取 $K=1,\Delta=W=6$。由 $3\mid B$ 和 $m$ 为奇数，此时 $z_4$ 必为奇数，至少为一。设 $E_1=[H^{Wp-1}]F$，则
$$
              E_1=\mathcal N^{p-1} E_*,\qquad
                E_*\ne0,\quad\deg E_*<\deg\mathcal N .       \tag{3142}
$$
证明时在 $g$ 中分解 $U-u_*$，其中 $u_*$ 一般。对负标记组，其 $p\lambda_i$ 个根均有 $g=\delta_i+c_i x+O(x^2)$。故在 $s^{Wp-1}$ 的系数中至少保留 $p\lambda_i-1$ 重。正中心的组按系数域共轭保持整体，不会在普通中心处引入分母。原线组的 $c_i=-\beta\ne0$，在该根恰为 $pL-1$ 重，因为其余组的首项在那里非零。换成 $\rho=1/g$ 给出整除和非零。

在正中心，G3050 的终式给逐项界。若 $s^{Wp-1}g^i$ 出现，则
$$
          p(Wp-1)-ri\le p,\quad
                       i\ge pm-\lfloor p/r\rfloor ,
$$
由 $rm=Wp-1$。于是
$$
    \deg E_*\le B-m-R+\lfloor p/r\rfloor < B-m .
$$
最后严格不等式用 $p/r=(m+1/r)/W$ 和 $B=m+2n+z_4>m+1$。

## G3142b　仍有一个非零系数

G3141a 给 $b=-E_* /(Wp c_U\mathcal N)$。将 $G$ 的 $z^{1-Wp}$ 项写为 $aY_1$，则
$$
           Y_1'-\frac1W\frac{\mathcal N'}{\mathcal N}Y_1
                       = c\rho^{e-1} b .                    \tag{3142a}
$$
这里要注意右边在重根的极点。由 $p\lambda_i-1$ 的下界，$E_*$ 在每个根至少有 $\lambda_i-1$ 阶零，所以 $b$ 至多有单极。与 G3141b 相同的极点比较得 $Y_1$ 是多项式。若 $Y_1(0)=0$，因 $b$ 在零正则且不恒零，$Y_1$ 至少有 $e$ 阶零。此时在无穷左边次数至少 $e-1$，因为 $\deg\mathcal N/W<e$。右边次数至多 $e-2$，矛盾。因此第二个系数在轴上也非零。
