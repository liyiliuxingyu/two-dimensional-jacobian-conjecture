# 两个投影的次数与有限余长

## G2491a　统一记号

记 $G_C(t,w)$ 为 G2490 中所选并的平面方程，取关于 $w$ 首一。因 $w$ 在仿射图上正则且整于 $\mathbb C[t]$，该方程的系数是多项式。其 $w$ 次数为 $\ell$，$t$ 次数为 $\sigma\ell$，后一式由 $w$ 在各片上与 $t^\sigma$ 同阶得到。给 $t,w$ 权一、$\sigma$，则
$$
                 \deg_{\rm wt}G_C=\sigma\ell .
$$
事实上各片的 $w$ 在无穷的增长阶至多 $\sigma$，取初等对称函数即得各项的界。

在曲面、图、平面三处的有限正规化余长分别记为 $\delta_s,\delta_g,\delta_p$，置
$$
                   \rho=\delta_s-\delta_g,\qquad
                   s=\delta_p-\delta_g .
$$
图在两边的投影都有限且一般可逆。故 $\rho,s\ge0$，并有 $2(\rho-s)=2\delta_s-2\delta_p$。对 $\mathcal B$ 不预设参数像浸入，所以 $\rho$ 还可能来自相同参数的非浸入。

## G2491b　平面导数作为行列式

在每个普通支上对 $G_C$ 用 G2033a 的极式，得到
$$
      W_p:=\mathcal R+2\delta_p
            =\deg_t\operatorname{disc}_w G_C .
$$
$\mathcal R$ 为正规化上到 $t$ 的有限分歧总阶。也可把右边看成各片根差的乘积对无穷的增长阶，遍历所有有序异片对。判别式为非零多项式，由 G2490b 知道这里确无恒等的根差。
