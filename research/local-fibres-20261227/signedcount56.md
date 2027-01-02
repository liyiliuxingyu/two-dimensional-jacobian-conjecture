# 高重根处的带符号计数

## G2909a　逐个目标点

取 $A_c>B$。固定一个 $S$，在它所属的粗盘中任取细中心 $D$，不要求它已经出现在 $S$ 的外圈上。给定任意常数 $C_1>0$，先取底盘的半径 $r$ 充分小，再令 $|Y|$ 充分大。若
$$
                          |\omega-D|\le C_1 |Y|,
$$
则 $\Omega-\omega$ 在所有边界上无零。每条内圈的绕数为它对粗盘的次数。外圈若不属于 $D$，由细中心分离，绕数为零。若属于 $D$，因 $1-A_c/B<0$，可使 $|\Omega-D|>2C_1|Y|$，故绕数为 $-\Delta_c^+/\phi_c$。由辐角原理，包括标记轴点并按局部重数计，
$$
 \boxed{\quad
 \deg_S(\omega)=\frac{K_c}{\beta_c}
       -\mathbf 1_{\{D\text{ 出现在 }S\}}
                  \frac{\Delta_c^+}{\operatorname{lcm}(b,\beta_c)} .
          \quad}                                                \tag{2909}
$$
这对每一标定的细中心都成立。局部部分及外圈标号在半径的缩小过程中由 (2894) 的环带作相同延拓。

## G2909b　比粗盘计数更强的界

取确实出现在 $S$ 的 $D$。由非负性及 G2901，
$$
  \boxed{\qquad
       \frac{\Delta_c^+}{a}\le K_c<\Delta_c^+,\qquad
          a=\frac b{\gcd(b,\beta_c)}\ge2 .
               \qquad}                                        \tag{2909a}
$$
因此 $b\nmid\beta_c$。又 $d\mid\beta_c$，故 $d<b$。若左侧取等号，则对每个相应的 $S,D$，$O(|Y|)$ 尺度的整块邻域在 $S$ 上没有原像。若 $D$ 没有出现在 $S$ 的外圈上，仍有 $K_c/\beta_c$ 个，不能忽略。

把同一个 $D$ 所在粗盘内本处的全部 $S$ 加起来，得到 $K_c/d-\Delta_c^+/b$。单独使用此总和只给 $K_c\ge d\Delta_c^+/b$。
