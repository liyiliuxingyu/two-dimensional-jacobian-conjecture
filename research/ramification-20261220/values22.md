# 多叶同像时自身分离高度恰为二

## G394a　反演可直接穿过全部根

采用 G393，现设 $n>1$。取 $\xi=U^{-1/P}$，先选定首根 $\gamma^P=A_P$。用 (393b) 解
$$
        \rho=\xi H(z)D(\xi,z),\qquad D(0,z)=\gamma .
$$
事实上在 (393b) 中代入右端，乘以 $\xi^P$ 后得到
$$
           1=\sum_{j=1}^P \xi^{P-j}A_j(z)D^{-j}
                         +\xi^P U_0(\xi H(z)D,z).
$$
在 $\xi=0$ 关于 $D$ 的导数为 $-P/\gamma$。故解逐阶为 $z$ 的多项式，且在任一固定紧集上对充分小 $\xi$ 收敛。代入 $V$ 用其对应的 (393b)，得
$$
        V=\sum_{i\ge-Q} c_i(z)\xi^i,\qquad
        \left.\partial_z V\right|_\xi=
                         \frac RP\,\xi^{P+1}\partial_\xi\rho .
$$
导数式由 $dU\wedge dV=-R\,d\rho\wedge dz$ 得到，先在 $H\ne0$ 处计算，再由多项式性延拓。故 $i\le P$ 时 $c_i$ 为常数，且
$$
                I(z):=c_{P+1}(z),\qquad I'(z)=(R\gamma/P)H(z).
                                                               \tag{394}
$$
在 $a_\ell$ 处，$v=(z-a_\ell)/\rho$ 可消因子，$v|_{z=a_\ell}=1/(\xi H'(a_\ell)D(\xi,a_\ell))$。因此 $V(\xi,a_\ell)$ 恰给零线所支配的同一像 $\mathcal B$ 的一个完整高度。这里的 $V(\xi,z)$ 始终指反演代入后的表达，不能直接求原 Laurent 多项式在 $\rho=0$ 的值。

## G394b　首个不相同的临界值

令
$$
     \Theta(\xi)=V(\xi,a_1),\quad
     \nu=\gcd(P,\{i\le P:c_i\ne0\}),\quad
     \psi_*(\xi)=\sum_{i\le P} c_i\xi^i .
$$
各 $V(\xi,a_\ell)$ 都是 $\Theta(\zeta_\ell\xi)$，其中 $\zeta_\ell^P=1$，由共同截断还有 $\zeta_\ell^\nu=1$。因 $\deg I=n+1$，有 $n$ 个互异临界点，不可能全部临界值相同，否则同一纤维次数至少为 $2n>n+1$。故
$$
    \nu>1,\quad I(a_1)\ne0,\qquad
              I(a_\ell)=\zeta_\ell I(a_1) .
                                                               \tag{394a}
$$
在任何一个末级组内，$\nu$ 个共轭高度全部在 $\xi^{P+1}$ 处分开，因为 $\gcd(P+1,\nu)=1$。所以以 $U$ 为横坐标，
$$
       \boxed{\quad L_{\rm self}=P+1,\qquad
               h_{\rm self}=L_{\rm self}+1-P=2 .\quad}         \tag{394b}
$$
另一方向若有更接近的分歧像，G382 的 $h_B$ 还要重新取值。对单叶情况，临界值相异的证明失效，不能沿用 (394b)。

## G394c　两种重合数与极阶的整除

(394a) 还给 $\nu\mid K$，因为 $c_{-Q}\ne0$ 且 $(P,Q)$ 的最大公因数为 $K$。对 [G245b](../rulings-20261219/moving18.md) 的高截断重合数 $h$ 有
$$
                   \boxed{\quad h=n\nu,\qquad R\mid\nu .\quad} \tag{394c}
$$
确实 $pB=nP$，在 $\xi$ 中，严格高于 $U^{(1-pB)/(pB)}$ 的项正好是 $i\le P-1$ 的那些项。$i=P$ 不改变与 $P$ 的最大公因数。按 [G360b](../orbits-20261220/split21.md)，不同高截断共有 $pB/h$ 个。这里只有一条长边方向的像，所以又恰是 $P/\nu$ 个。这证明第一式。

若 $R>1$，令 $\epsilon^R=1$。同时替换 $(\rho,z)\mapsto(\epsilon\rho,\epsilon^{-1}z)$ 不改 $t,w$。$H(\epsilon^{-1}z)=H(z)$，且 $R\mid P$。故由反演解的唯一性，有 $V(\epsilon\xi,\epsilon^{-1}z)=V(\xi,z)$。比较常数项系数便有 $R\mid\nu$，而 $I(\epsilon^{-1}z)=\epsilon^{-1}I(z)$，特别 $I(0)=0$。$R=1$ 的整除自动成立。

以上还推出 $H^2\mid I^\nu-I(a_1)^\nu$。次数比较给出的 $\nu\ge2$ 已包含于 (394a)。若 $\nu=2$，则 $R$ 只能为一或二，$I$ 有两个非零相反的临界值。仅由这些多项式条件不能断定存在 Keller 映射。
