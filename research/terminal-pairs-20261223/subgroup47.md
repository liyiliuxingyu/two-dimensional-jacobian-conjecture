# 在素数方向取两个切片之差

## G1869a　交换多个陪集的一阶变化

对 $z\in Z=Z_+\cup Z_-$ 记 $\epsilon_z$ 为相应的正负号，令
$$
              D_u=\sum_{z\in Z}\epsilon_z z^{Pu},
         \qquad c_{x,y}=\mathbf1_{C_0}(xy)
                  \quad(x\in\mu_P,\ y\in\mu_h).
$$
$D_0=0$。因为 $1\le n\le 2h<P$，在 (1813) 中 $j,n-j$ 不能同时被 $P$ 整除。将 (1815) 的单一陪集差换为 $D_u$，准确得到
$$
 \sum_{x\in\mu_P}x^n\sum_{y\in\mu_h}c_{x,y} y^n
       \sum_{u=1}^{h-1}D_u y^{-Pu}
                \left(\frac1{Pu}+\frac1{Ph+n-Pu}\right)=0 .    \tag{1869}
$$
共同部分的两个因子同时出现的项相减为零。

## G1869b　不能假定存在空切片

固定 $n$ 后，内侧对 $y,u$ 的和属于 $\mathbb Q(\mu_h)$。因 $x^n$ 遍历全部 $P$ 次根，本原 $P$ 次根在该域上次数为 $P-1$，故这些和对每个 $x$ 相同。与单陪集的论证不同，这里不假定和为零。

因 $|C_0|=m-rP$ 不被 $P$ 整除，存在 $x,x'$ 使 $c_y=c_{x,y}-c_{x',y}$ 不全为零。记
$$
              Y=\{y:c_y\ne0\},\qquad a=|Y|\le h-2r .
$$
固定这一对 $x,x'$。由 (1869) 的结论，将其中内侧和按 $x,x'$ 相减并乘 $P$，就得同时适用于全部 $1\le n\le2h$ 的一组方程，未知切片不随 $n$ 改变。
