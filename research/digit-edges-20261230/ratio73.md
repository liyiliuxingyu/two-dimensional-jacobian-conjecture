# 参数平移写成导数的有限和

## G4451a　两列系数的比

记 $D=v-u\ne0$，并置
$$
    b_k=\prod_{i=0}^{k-1}\frac{v+\tau i}{u+\tau i},\qquad
    d_j=\prod_{i=0}^{j-1}(D-\tau i),\qquad
    N_{k,j}=\prod_{i=0}^{j-1}(u+\tau(k+i)).
$$
对向前差分 $\Delta b_k=b_{k+1}-b_k$，有
$$
                       \Delta^j b_k=b_k d_j/N_{k,j}.
$$
确实右边从 $k$ 到 $k+1$ 的变化，在统一到分母 $N_{k,j+1}$ 后多出因子 $(v+\tau k)-(u+\tau(k+j))=D-\tau j$。此处不除以 $d_j$，因而某一项为零也允许。

## G4451b　取回多项式

由平移算子为 $1+\Delta$ 及二项式展开，
$$
                 b_k=\sum_{j=0}^k\binom kj d_j/N_{0,j} .
$$
乘以 $a_k Z^k$，交换两个有限和，得
$$
        F_v(Z)=\sum_{j=0}^M\frac{d_j}{N_{0,j}}\,
                              \frac{Z^j F_u^{(j)}(Z)}{j!}.
$$
这是两个有理系数多项式的恒等式，对 $v$ 的余数没有限制。若 $D$ 可被 $\pi$ 整除，$d_j$ 至少有 $j$ 个素因子重数。还需要知道这些导数在根处相对于一次导数的大小。
