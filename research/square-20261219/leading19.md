# 两组平方行列式在权次数上的首项

## G264a　两张图和两行参数

本卷从 [G261](../rulings-20261219/square18.md) 继续，所有关于平方系统的推论先作为纯代数命题研究。只在宣称涉及短边指数五的全部候选时，才需前卷其余归约。变量取 $L,w$，$a+b=11$，
$$
 \begin{array}{c|cccc}
     &a&b&r&\epsilon=a-2b\\ \hline
     {\rm I}&7&4&\ge1&-1\\
     {\rm II}&8&3&\ge2\text{ 偶数}&2
 \end{array}
$$
令 $p=ar+2,q=br+1,\ S=p+q=11r+3$。多项式
$$
        X=\sum_{i=0}^a L^i X_i(w),\qquad
        Y=\sum_{j=0}^b L^j Y_j(w)
$$
有 $X_a=w^2,Y_b=w$。在 $\operatorname{wt}(L,w)=(r,1)$ 下次数为 $p,q$，且 $\deg X_0=p,\deg Y_0=q$。取
$$
 \begin{gathered}
 R(L)=\alpha+\beta L+\gamma L^2+\delta L^3+\eta L^4,\qquad
 \alpha\ne0,\qquad
 \gamma(\beta^2+\alpha\gamma)+2\alpha\beta\delta+\alpha^2\eta=0,\\
          X_LY_w-X_wY_L=\epsilon(R(L)+L^5w)^2 .              \tag{264}
 \end{gathered}
$$
另须 $T=1/L,\ w=T^4z-T^5 R(1/T)$ 后 $X,Y$ 为 $T,z$ 多项式，即前卷的三项负幂检查。在该图中
$$
                    X_TY_z-X_zY_T=-\epsilon z^2 .
$$

## G264b　首项多项式

在 $k=L/w^r$ 处以 $w$ 的降次写
$$
     X=\sum_{j\ge0} w^{p-j} A_j(k),\qquad
     Y=\sum_{j\ge0} w^{q-j} B_j(k).
$$
记 $A=A_0,\ B=B_0$。二者分别为首一的 $a,b$ 次多项式，常数项均非零。改变微分变量，外积中 $r k$ 的交叉项抵消，得
$$
                    q A' B-p A B'=\epsilon k^{10}.          \tag{264a}
$$
首项系数因 $qa-pb=\epsilon$ 自动相同。由此 $A,B$ 均无重根，也没有公共根。$A^q/B^p$ 在 $k=0$ 处的局部次数为十一。有限非零根处的局部次数分别为 $q,p$，无穷的局部次数为 $|\epsilon|$。这些断言只需要 (264a)，还没有构造低次项。

每层 $j\ge1$ 的支持范围为
$$
       \deg A_j\le\min(a-1,\lfloor(p-j)/r\rfloor),\quad
       \deg B_j\le\min(b-1,\lfloor(q-j)/r\rfloor).
$$
负数上界表示零多项式。先仅用 $a-1,b-1$ 两个较松的上界，设未知项为 $C,D$。要解的线性算子为
$$
    \mathcal L_j(C,D)= q B C'-(p-j)B'C
                         +(q-j)A'D-p A D'.                  \tag{264b}
$$
其值次数至多九。右方由 (264) 和已经求得的低编号项确定，不能把未知项之间的乘积再次列入同层。

## G264c　固定首项后恰有一维齐次自由度

对于 $1\le j<S$，算子 (264b) 在上述较松范围内满射，核恰为一维。置 $d=S-j>0$。为避免把待定形式根当作全局多项式，设
$$
                 H=[(A/A(0))^{d/p}]_{\le10,k=0}.
$$
则核由
$$
          C=(p A H'-d A'H)/k^{10},\qquad
          D=(q B H'-d B'H)/k^{10}                            \tag{264c}
$$
张成。首项关系 (264a) 保证两分子都在零点至少十阶消失。

**证明。** 对任意核向量，在 $\mathbb C(k)$ 解出
$$
       C=A' P+p A Q,\qquad D=B'P+q B Q .
$$
行列式为 $\epsilon k^{10}$，所以 $k^{10}P,k^{10}Q$ 是次数至多十、九的多项式。代回 (264b) 并用 (264a) 的导数，得
$$
                  (k^{10}P)'+d k^{10} Q=0 .
$$
这里 $d>0$，令 $H=-k^{10}P/d$ 即得 (264c)。要 $C$ 正则，需 $H'-(d/p)(A'/A)H$ 为十阶以上，于是模 $k^{11}$ 的全部系数仅由 $H(0)$ 决定，恰为所列截断的倍数。它也使 $D$ 正则，因为 $A,B$ 在零皆为单位，且 $qA'/A-pB'/B$ 的阶为十。反之，所列 $H$ 给出合法的 $(C,D)$，次数界由分子最高次减十得到。此向量非零，否则行列式非零会给 $P=Q=0$，与 $H(0)=1$ 矛盾。域和陪域维数分别为十一和十，所以满射。
