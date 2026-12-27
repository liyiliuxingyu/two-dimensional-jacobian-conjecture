# 看见被第一次约化消去的项

## G769a　适用范围和第二个尺度

仍用 G765 的特征零记号。以下只取
$$
          |C|<1,\qquad |\alpha|<1,\qquad H=L(R).
$$
此时 $|\alpha| R<1$。事实上 $R\le1$ 时已知。当 $R>1$ 且 $R>R_*$ 时由 (768) 及正次项的增长有 $H>\sqrt2 R$，其余情形 $H>|c|\ge\sqrt2 R$。因而
$$
        |\lambda|<1,\quad|\mu|<|\alpha|,\qquad
      M=\max(1/2,|\alpha|,|\lambda|,|C|^2)<1 .
$$
依然把 $A=E+O$ 分解成完整偶次及奇次部分，**现在在特征零中**置
$$
       I=Z-A O-C A-\alpha z,\qquad P=E^2-O^2,\qquad
       W_0=E\theta E-O\theta O .
$$
$z^2\mid I$，且 $I$ 约化为零，因为 (766) 此时变成 $\bar I^2=\bar A^2\bar I_o$，而 G766b 已给 $\bar I_o=0$。设
$$
      E_*=\theta E/2,\quad O_*=(\theta O-O)/2 ,
$$
均整。代入 (765a)，记
$$
 \begin{aligned}
       \mathcal R&=3A^2 O^2-P W_0\\
          &=2\{2E^2O^2+3E O^3+O^4-P(E E_*-O O_*)\}.
 \end{aligned}                                                  \tag{769}
$$
因此 $\|\mathcal R\|\le1/2$。这一步若在特征二中直接把 $P$ 换成 $A^2$，会漏掉 $E O^3$ 等项。

## G769b　余项的严格估计

完整方程可写成
$$
 \begin{aligned}
 0={}&3I^2+P\theta I+3CAI+\mathcal R
            +3\alpha z AO+3\lambda z^2 A+\mathcal H,\\
 \mathcal H={}&6AO I+3\alpha z I-3\mu z^3
         +C(3A^2 O+P\theta A)\\
       &\quad+2(I+CA+\alpha z)(W_0-\theta I-C\theta A).
 \end{aligned}                                                 \tag{769a}
$$
这里 $\|\mathcal H\|<M$。含 $C$ 的括号 $3A^2 O+P\theta A$ 每一项系数都被二整除，因为 $\theta A-O$ 和 $P-A^2$ 各被二整除。其余按 $\|I\|<1$ 等条件逐项估计即可。
