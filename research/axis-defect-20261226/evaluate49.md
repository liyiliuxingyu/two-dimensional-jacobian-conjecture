# 分母处的二次多项式

## G2106a　逐项计算剩下的整数

因 $vP\equiv-1\bmod K_r$，有 $K_r\mid \Lambda v^2 Z_r(-1/v)$。这里只对次数至多二的多项式用同余，已用 $v^2$ 清分母。直接代入，
$$
 v^2 U_{ru}(-1/v)=
            2ab+(v-\delta h)(v-(1+\delta)h)=:N_{ru}.
$$
每个 $|N_{ru}|\le4h^2$。固定 $\beta^y$ 的层时，$D_u,B_b,H_K$ 至多分别含 $p,h,p$ 个 $\alpha$ 单项，系数绝对值至多一。消去最后一个 $\beta$ 次幂至多多一倍。$\Phi_h$ 将每个 $\alpha$ 单项化入整数幂基时，每个坐标绝对值仍至多一。故 $\Lambda v^2 Z_r(-1/v)$ 在乘积基的每个坐标绝对值至多
$$
                  8p^5 h^2\Lambda^3 <P<K_r .
$$
由 G2105b 的整除，所有坐标在特征零都为零。约去 $H_K\Lambda^3\ne0$，每个 $r$ 得
$$
                 \sum_u D_u B_b\,\frac{N_{ru}}{ab}=0 .         \tag{2106}
$$

## G2106b　把同一低位的列合并

取正组中关于高位 $i$ 非常数的一个层 $x$，它存在是因为 $p\nmid m$。对该层 $d_x=0$。将 $B_b$ 按 G2102a 展开，因 $Pb=Pt-Ppu+\delta Ph$，有
$$
      B_b=\sum_{x'=0}^{p-1}\alpha^{Pt x'}\zeta^{-Pu x'}
                                 \sum_i a^+_{x'i}\zeta^i .
$$
$Pt$ 与 $p$ 互素，外面的 $p$ 个 $\alpha^{Pt x'}$ 在 $\mathbb Q(\zeta)$ 上线性独立。选定的层上内和非零。由 (2106) 得到
$$
       \sum_{u=1}^{p-1}\frac{N_{ru}}{ab} z_u=0,\qquad
              z_u=D_u\zeta^{-Pu x}\ne0,\qquad
                   \sum_u z_u=p d_x=0 .
$$
最后一步由有限傅里叶反演，用到了 $\sum_x d_x=0$。
