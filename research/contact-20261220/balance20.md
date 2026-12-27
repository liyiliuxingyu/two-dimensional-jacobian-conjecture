# 每个伴随分量都必须碰到临界直线

## G326a　逐分量的三个有限交数

仍在开根前工作。记 $\mathcal V=\{T=0\}\subset\mathcal S$。在 $\mathcal S$ 上有有理函数除子恒等式
$$
               (L)=\mathcal A-\mathcal V,\qquad
               (H)=\mathcal D-d\mathcal V.                    \tag{326}
$$
取 [G325](ends20.md) 中任一不可约分量 $C$。把仿射参数线上与 $\mathcal A,\mathcal V,\mathcal D$ 的交数分别记作 $A_C,V_C,D_C$，均在该分量的正规化上按局部方程的消失阶求和。这些交数有限。$\mathcal D$ 和 $\mathcal A$ 的已知解均已去除，$\mathcal B\ne\mathcal E$。$\mathcal V$ 的两个像坐标关于 $Z$ 的次数至多 $i,j$，因 G317b 中的展开，而两条像曲线的正规化次数分别为 $Np,Nq$ 与 $p,q$。故 $\mathcal V$ 不支配它们中的任一条。

令 $u_C,v_C$ 分别为该分量的近、远无穷点个数，$l_C$ 为它到参数线的次数。取 $\sigma=N$ 表示 $\mathcal B$，取 $\sigma=1$ 表示 $\mathcal E$。在完备曲线上对 (326) 求次数，由 G325a 得
$$
 \begin{aligned}
        l_C&=(N/\sigma)u_C+v_C,\\
        V_C&=A_C+u_C-\sigma r v_C,\\
        D_C&=d V_C+\sigma(Nr+1)v_C .                           \tag{326a}
 \end{aligned}
$$
特别
$$
             A_C\ge\sigma r v_C-u_C,\qquad
             D_C\ge \sigma(Nr+1)v_C,\qquad D_C>0.
$$
最后一条的原因是若 $v_C=0$，则 $u_C>0$，于是 $V_C=A_C+u_C>0$。故每个伴随分量在有限参数处都必须碰到临界线。这不要求它的次数小，也不要求所有伴随分量彼此连通。

## G326b　总和的独立核对

为简明交换两目标使 $mi=a$，故 $M=aq$。逐列对全部分量相加，有
$$
 \begin{array}{c|ccc}
      & \sum A_C & \sum V_C & \sum D_C\\ \hline
 C_{\mathcal B} & S_{\mathcal B,\mathcal E}
                       & Niq-e & S_{\mathcal B}\\
 C_{\mathcal E} & (p-1)(q-1)
                       & iq & S_{\mathcal B,\mathcal E}
 \end{array}                                                   \tag{326b}
$$
实际只需算第一列。因 $F$ 在 $\mathcal A$ 上局部可逆，和 $\mathcal A$ 的交长正好是相应两参数的局部分支交长。在 $C_{\mathcal B}$ 中都来自两像曲线的重合。在 $C_{\mathcal E}$ 中只计不同参数，已知解与其他解在 $\mathcal A$ 的同一参数处不会相交，仍由局部可逆性保证。故用 G319c 即得该列。其余列在 (326a) 中代入 G325 的两组无穷点总数化简。若 $mj=b$，则表中 $iq$ 改为 $jp$。

这里 $C_{\mathcal B}$ 对 $\mathcal D$ 的交数还可直接由差商复核。取 $\mathcal B$ 的既约方程 $b(X,Y)$。沿第二张图有 $b(F)=Z^e c(T,Z)$，$c$ 给剩余除子。由本原参数化，$b$ 可取为关于 $U$ 的结式
$$
           \operatorname{Res}_U(\bar X(U)-X,\bar Y(U)-Y)
$$
的非零常数倍。它没有额外幂次，因为 $\bar X$ 首系数为常数，一般像点恰有一个单根对应。比较 $dX\wedge d(b(F))$ 的 $Z^{e-1}$ 项，
$$
             e\bar X'(T)c(T,0)=-\epsilon b_Y(\bar X(T),\bar Y(T)).
$$
在 $\bar X(U)=\bar X(T)$ 的根中分出 $U=T$，对结式求 $Y$ 导数，得到
$$
     \frac{b_Y(\bar X(T),\bar Y(T))}{\bar X'(T)}
                    =\text{非零常数}\cdot\operatorname{Res}_U(L_X,L_Y).
$$
因为分母恰是其余根的 $T-U$ 之积乘首系数。此式先在一般 $T$ 成立，再按有理函数恒等延拓。故 $c(T,0)$ 的次数确为 $S_{\mathcal B}$，并逐点给出含对角贡献的交长。剩余除子一般约化，一般点由 $\mathcal B$ 的参数唯一确定，故与剩余参数曲线正规化上的计数相同。
