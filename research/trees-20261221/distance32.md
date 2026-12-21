# 多条分量上的有理阶求和

## G703a　两张整数表

沿用 G698–701，不限制分量数。记
$$
  P_{ij}=\sum_{i(a)=i,\ i(b)=j,\ a\ne b}p_{ab},\qquad
  C_{ij}=\sum_{i(\alpha)=i,\ i(\beta)=j}c_{\alpha\beta}.
$$
$P$ 的同分量项含所有不同根的有序对。$C$ 则连同重复项、对角项全部保留。$R,k,e$ 分别记 $R_i,k_i,e_i$ 组成的列向量。由 (699a)、(701b)，
$$
 \begin{aligned}
      C k &= wR,\qquad R^{\mathsf T}k=h,\\
 P_{ii}+\sum_{j\ne i}(e_i R_j/R_i-\lambda_j)P_{ij}
               &= h/m_i'-k_i .                               \tag{703}
 \end{aligned}
$$
$C$ 为整数矩阵。两个不同分量的不同截断各形成一个旋转轨道，因而它们的相互根差总阶是结式的整数阶，另乘各自的重复数。对同一分量，剔除相同截断后为判别式的整数阶乘重复数平方，相同截断合计 $m_i'e_i$。

## G703b　根差的同余式

$P$ 也是整数矩阵，且
$$
             P_{ij}\equiv I k_i(k_j-\mathbf1_{i=j})
                                          \pmod h .           \tag{703a}
$$
为证，置 $F_i(x,z)=\prod_{i(a)=i}(z-z_a(x))$。根集在绕 $x=0$ 时不变，这是在 $C_i$ 上反解 $U$，绕足够多圈后同一个 $\phi$ 和符号已经恢复，所以 $F_i$ 全纯。更准确地，若 $\epsilon^h=1$，则
$$
                   F_i(\epsilon x,\epsilon^I z)
                                =\epsilon^{I k_i}F_i(x,z).
                                                               \tag{703b}
$$
因为它保持 $U,H$ 及 $Z$ 的图，且不改变实际曲线的点。若 $h=1$ 曾平移中心，式子仍成立。取两个 $F$ 的结式或同一个 $F$ 的判别式，相比参数旋转，根差之积只改变相应单位根次幂。比较 $x$ 首幂便得所述同余。

在 (698) 的两行，均有 $Iw\equiv1\bmod h$，用 (694)、(697b)。因此 $wP_{ij}-k_i(k_j-\mathbf1_{i=j})$ 为 $h$ 的倍数。
