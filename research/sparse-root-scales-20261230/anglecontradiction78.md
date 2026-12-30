# 共轭两根不可能同时相消

## G4912a　辐角的上界不随整数步长放大

由 G4906，$\delta_2=(a\delta_1+c\delta_3)/b$，其中 $a,c>0,\ b=a+c$。令
$$
              \Delta=a\phi(\delta_1)+c\phi(\delta_3)-b\phi(\delta_2).
$$
严格凸性给 $\Delta>0$。在 $\delta_2$ 处作一阶 Taylor 展开，两个一次项相消，因 $\phi''<1$，
$$
 \begin{aligned}
      \Delta
       &<\tfrac12\big(a(\delta_1-\delta_2)^2+c(\delta_3-\delta_2)^2\big)\\
       &=\tfrac12\big(a\delta_1^2+c\delta_3^2-b\delta_2^2\big)\\
       &\le\tfrac12(a\delta_1+c\delta_3)=b\delta_2/2\le1 .
 \end{aligned}
$$
最后一步用总平移量至多二。改变连续辐角的初始值不改变 $\Delta$。

## G4912b　无需假设原系数实

$Q_i(u)=k_i C(\delta_i,u)$，其中 $k_i$ 是非零复常数。在 G4907b 中分别取 $\xi,\bar\xi$，再将两个自变量相除。共同的 $t$ 以及各个 $k_i$ 全消去。由于 $C(d,u)$ 对实 $d$ 是 $u$ 的实系数多项式，所得比恰为
$$
                         \exp(2i\Delta).
$$
由 G4909 该比必须是正实数，且模为一，故等于一。但 $0<\Delta<1<\pi$，矛盾。这排除了 G4904b 的最后情形。
