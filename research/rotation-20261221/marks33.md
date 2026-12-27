# 同一组水平系数在不同分离面上的作用

## G777a　从首次分离开始

回到 G756 的水平展开，$B=B_t,\ N=qB,\ Y^N=U$。记
$$
          c_j=v_{j-N},\qquad
          \mathcal J=\{j>1:c_j\ne0\}.
$$
这是有限集，最大元素 $SB$。对 $\eta>0$ 取
$$
             H_\eta(Y)=\sum_{j\in\mathcal J,\ j>B\eta} c_jY^j.
$$
我们要对**每一个非终点**的 $(n,\ell,\eta,\rho,s,G)$ 证明
$$
 \begin{gathered}
    B\eta\in\mathcal J,\qquad
         B\mid j k_i\quad(j\in\mathcal J,\ j>B\eta),\\
   UV-H_\eta(Y)= f^s\big(-L(z)/(q\rho)+O(f^\epsilon)\big)
                           \quad\text{对某个 }Y\text{ 的选择}.
 \end{gathered}                                                \tag{777}
$$
$k_i$ 遍历 $G$ 的各根重数，$L$ 是 G773 的唯一解。各阶均按 $f$ 计，允许先统一开根。$Y$ 的选择可随图变化；$\mathcal J$ 与 $c_j$ 固定不变。

## G777b　首个等式以前的所有项

首次分离时 $B\eta=\ell$，G757 已给第一条。用 $X=f^{\rho/B}Y$，如 G756 先在固定 $X$ 下展开。对每个 $a<s$，令 $T_a=[f^a](UV)$。同 (757) 计算外积，但右侧该阶为零，所以
$$
              -q\rho\,\partial_X T_a-NaT_a/X=0 .
$$
若非零，则 $T_a$ 只能是 $X^j$ 的常数倍，其中 $j=-Ba/\rho>\ell$，系数恰为 $c_j$。故 $H_\eta$ 正好吸收所有较早项。$T_s=-L(z_0)/(q\rho)$。改回固定 $z$ 时，$X$ 的首项是满足 $X_0^N=P_0^*(z)$ 的开根。替换可在 $z=\infty$ 的 Laurent 环中进行，因为 $X$ 的最高次为一且首系数是单位，反解与代入互逆。减去 $H_\eta$ 后较早项已全部消失，故所求首项变成 $-L(z)/(q\rho)$。

每个 $T_a$ 属于 $\mathbb C(z_0)$，由 G756 的隐式反解。因此 $X^j\propto G(z_0)^{j/B}$ 是有理函数，各根处的阶是整数，得到第二条。这证明了初始情形。
