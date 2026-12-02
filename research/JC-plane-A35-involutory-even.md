# 对合经线商的偶子群在任意域上的二阶表示

令 $G$ 为复仿射平面去掉 $(s^6+s^2,s^9+3s^5/5)$ 的像之后的基本群。令 $O=G/\langle\!\langle x_1^2\rangle\!\rangle$。因为正经线互相共轭，每个正经线在 $O$ 中都是对合。原交换化是整数群，故经线的奇偶性给出 $O$ 的交换化 $C_2$。记 $N=\ker(O\to C_2)$。

**定理。** 对每个域 $k$，$N$ 到 $\operatorname{PGL}_2(k)$ 的每个同态都平凡。到 $\operatorname{GL}_2(k)$ 的同态也都平凡。

**应用。** 若 $G\to\operatorname{P\Gamma L}_2(q)$ 将一个正经线送到对合，则其像循环。事实上域自同构分量为循环群，由该经线的投影生成，故偶子群落入 $\operatorname{PGL}_2(q)$。同样的排除适用于具有指数二正规子群且该正规子群可嵌入任意多个二阶射影线性群之积的目标群，只要经线为对合。经线全落在该正规子群时亦可逐因子应用此前的 $G\to\operatorname{PGL}_2$ 定理。

## 归约到偶子群内的矩阵等式

沿用正经线 $a=x_1,b=x_2,c=x_4,d=x_5,e=x_6$，令 $u=cbc$，$v=dud$。在 $O$ 中逆经线等于正经线。已认证的关系给出
$$
(bu)^3=(du)^5=(bd)^2=(ac)^2=(av)^2=(ad)^3=(eb)^2=(ea)^2=1.
$$
其中 $c=bub$ 用到了 $bcb=cbc$。第 13、14 个缩短词在对合商中，用 $t=du$ 写成
$$
e t e v e t^{-1}=1,\qquad (e v e d)^2=1.
$$
特别地 $t^{-1}et=eve$，这个对合与 $d$ 交换，所以 $e$ 与 $tdt^{-1}$ 交换。两词的编号、符号及出处可用随附脚本对照原九条辫输入逐字验证。

三个对合 $b,u,d$ 给出满同态 $W(H_3)\to\langle b,u,d\rangle$。用经典事实 $W(H_3)=A_5\times\langle z_0\rangle$，其中 $A_5$ 是偶子群，$z_0$ 是中心反演，奇偶性为奇（在实三维反射表示中 $\det(-I)=-1$）。取 $z$ 为 $z_0$ 在 $O$ 中的像，则 $z^2=1$，$z$ 的奇偶性为奇且与 $b,u,d,c,v,t$ 全部交换。定义偶元素
$$
B=bz,\quad D=dz,\quad U=uz,\quad C=cz=BUB,\quad V=vz=DUD,\quad W=tDt^{-1},\quad Y=az,\quad E=ez .
$$
此处 $t=DU$。由 $zYz=Y^{-1}$、$zEz=E^{-1}$ 及前述关系，得到 $N$ 内的等式
$$
[Y,CV]=[E,BW]=1,\quad (YD)^3=(EY^{-1})^2=1,\quad t^{-1}Et=EVE. \tag{1}
$$
具体说，$[a,c]=[a,v]=1$ 给出 $(YC)^2=(YV)^2=1$，所以 $C,V$ 对 $Y$ 共轭均取逆。$[e,b]=[e,tdt^{-1}]=1$ 同样给出 $E$ 与 $BW$ 交换。其余各式直接由 $ad=YD$、$ea=EY^{-1}$ 和 $t^{-1}et=eve$ 得出。

任给 $\phi:N\to\operatorname{PGL}_2(k)$，可把域扩大到代数闭包。$B,D,U$ 生成的群是 $W(H_3)$ 偶因子 $A_5$ 的像，因此限制后的同态或平凡、或在该 $A_5$ 上忠实。若平凡，则 $\phi(B)=\phi(C)=1$。用 $O=N\rtimes\langle z\rangle$ 定义同态到 $\operatorname{PGL}_2(k)\wr C_2$，把 $g\in N$ 送到 $(\phi(g),\phi(zgz))$，$z$ 送到交换两个因子的对合。因 $z$ 与 $B,C$ 都交换，$b,c$ 在此同态下相等。此前由原关系第 13、7、8 条得出的相等归约说明全像循环，由一个对合生成。故 $N$ 的像平凡，特别地 $\phi$ 平凡。以下可假设 $A_5$ 忠实。于是 $B,D,U$ 是非平凡对合，$B,D$ 相异且交换，$BU,DU$ 分别有精确的阶三与五。这些阶也可从 $H_3$ 反射表示的两个平面夹角读出。

## 特征不为二

所有矩阵坐标均在代数闭包中。把 $B,D,U$ 提升为行列式一的迹零矩阵。迹零矩阵的双线性型为 $\langle M,N\rangle=-\operatorname{tr}(MN)/2$。以 $B,D,BD$ 为正交单位基，四元数乘法写为
$$
(r+K)(h+J)=rh-K\cdot J+rJ+hK+K\times J .
$$
这里 $B,D$ 反交换，因为两个相异交换的射影对合的迹零提升反交换。写 $B=(1,0,0),D=(0,1,0),U=(x,y,s)$。$BU$ 的三次方为射影单位而积非标量，其迹的平方等于行列式，给出 $4x^2=1$。选 $U$ 的符号令 $x=1/2$。同理由 Cayley–Hamilton 递推，$DU$ 五次方标量给出
$$
T=y^2,\qquad P(T)=16T^2-12T+1=0,\qquad s^2=3/4-T.
$$
这也覆盖特征三、五。由 $P(0)=P(3/4)=1$，$P(1/4)=P(1/2)=-1$ 得 $ys\ne0,T\ne1/4,1/2$。

用共轭对迹零向量的作用，可选
$$
C=(x,-y,-s),\quad V=(-x,y,-s),\quad W=2yV-D .
$$
末式用 $W=VDV^{-1}$。$CV$、$BW$ 均非标量，标量部分分别是 $2T-1/2$ 与 $2xy$，均非零。与这两者之一射影交换的提升必须线性交换（取迹消去标量倍数）。非标量二阶矩阵的矩阵中心化子由 $I$ 和它本身张成。$CV$ 的向量部分 $C\times V=2s(y,x,0)$，$BW$ 的向量部分 $B\times W=(0,2ys,2T-1)$。故 (1) 允许在射影缩放下写
$$
Y=r+K,\quad E=h+J,\quad K=(y,x,0),\quad J=(0,2ys,2T-1).
$$
$Y$ 若为标量则 $(YD)^3\ne1$；$E$ 若为标量则 (1) 末式迫使 $V$ 为标量。因此这两个缩放都合法。

因 $K$ 与 $D$ 不成比例，$YD$ 非标量。$(YD)^3$ 为标量给出
$$
\det(YD)=\operatorname{tr}(YD)^2=4x^2=1,\qquad r^2=3/4-T=s^2 .
$$
又因 $2T-1\ne0$，$K,J$ 不成比例，所以 $EY^{-1}$ 非标量。其平方为标量，故迹为零，给出 $hr=-J\cdot K=-ys$，于是 $h^2=T$ 且 $h\ne0$。

由 $J\cdot V=s$，$EVE$ 的标量部分为 $-2hs$。$t^{-1}Et$ 的标量部分是 $h$。比较 (1) 末式两边的迹，在线性矩阵中得到 $EVE=(-2s)t^{-1}Et$。再比较行列式得到 $\det E=4s^2$。因 $J\cdot J=1-T$，
$$
T=h^2=4s^2-(1-T)=2-3T .
$$
这迫使 $T=1/2$，与 $P(1/2)=-1$ 矛盾。

## 特征二

在代数闭包中每个射影矩阵有唯一行列式一的提升。记 $T_v=\left(\begin{smallmatrix}1&v\\0&1\end{smallmatrix}\right)$。相异交换的非平凡对合 $B,D$ 有共同的不动点，故可同时取 $B=T_1,D=T_\delta$。写 $U=\left(\begin{smallmatrix}u&j\\k&u\end{smallmatrix}\right)$。$BU$ 的阶三给出 $k=\operatorname{tr}(BU)=1$；用 $T_u$ 共轭把两个对角元化为零，行列式一即得 $U=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$。$DU$ 的阶五给出 $\delta=\operatorname{tr}(DU)$ 满足 $\delta^2+\delta+1=0$（取本原五次单位根 $\lambda$，$\delta=\lambda+\lambda^{-1}$）。

此处令 $K=CV,J=BW$。直接相乘得
$$
K=\begin{pmatrix}\delta&\delta\\\delta+1&0\end{pmatrix},
\qquad J=\begin{pmatrix}0&\delta+1\\\delta&\delta\end{pmatrix}.
$$
故 $\operatorname{tr}K=\operatorname{tr}J=\operatorname{tr}(JK^{-1})=\delta$，$\operatorname{tr}(KD)=\operatorname{tr}(JV)=\delta+1$。按 (1) 的中心化子条件，可写行列式一的提升 $Y=rI+kK$、$E=hI+jJ$。$(YD)^3=I$ 且 $YD\ne I$，因为若 $YD=I$ 则 $k(\delta+1)=\operatorname{tr}(YD)=0$，进而 $Y$ 为标量，与 $Y=D$ 矛盾。故 $1=\operatorname{tr}(YD)=k(\delta+1)$。同样 $j\ne0$，否则 $E=I$ 会迫使 $V=I$。用 $E^2=(\operatorname{tr}E)E+I$ 得
$$
\operatorname{tr}E=\operatorname{tr}(EVE)=\operatorname{tr}(VE^2)
=(\operatorname{tr}E)\operatorname{tr}(VE).
$$
因 $\operatorname{tr}E=j\delta\ne0$，得 $j(\delta+1)=1$，故 $j=k\ne0$。$(EY^{-1})^2=I$ 蕴含 $\operatorname{tr}(EY^{-1})=0$，展开得 $\delta(hk+jr+jk)=0$，所以 $h+r=k$。最后 $\det E=\det Y=1$ 与 $\det(hI+kJ)=h^2+hk\delta+k^2$ 给出
$$
0=(h+r)^2+\delta k(h+r)=k^2(1+\delta),
$$
与 $\delta^2+\delta+1=0$ 矛盾。

两种特征均排除了忠实的 $A_5$ 分支，射影结论得证。$N=O'$ 是 $G'$ 的像，而既有五交换关系推导给出 $G'$ 完美，故 $N$ 完美。任一二阶线性像若射影平凡则是标量群的子群，从而也平凡。

## 中心经线平方与四维正交表示

若某个 $G$ 的像 $H$ 中的正经线平方为中心元，则 $H'$ 是 $N$ 的商。事实上，把 $G$ 再模掉 $[x_1^2,g]$（遍历所有 $g$）的正规闭包得到 $T$。$T$ 的交换化仍为整数群，且 $T\to O$ 的核由中心元 $x_1^2$ 生成；该核在交换化下单射为 $2\mathbb Z$。所以 $T'\to O'=N$ 是同构。因此每个 $H'\to\operatorname{PGL}_2(k)$ 都平凡。

特别地，若 $H\le\operatorname{O}_4(\mathbb C)$ 且正经线平方在 $H$ 中居中，则 $H$ 循环，不要求像有限。理由是 $H'\le\operatorname{SO}_4(\mathbb C)$；后者到 $\operatorname{PGL}_2(\mathbb C)^2$ 的自然映射核为 $\{\pm I\}$。此映射可从左右乘法 $(A,B):X\mapsto AXB^{-1}$ 所给的 $\operatorname{SL}_2^2\to\operatorname{SO}(M_2,\det)$ 双覆盖看出。两个射影因子在 $H'$ 上均平凡，故完美群 $H'$ 的像落在中心并平凡。由于 $G$ 的交换化循环，得结论。

## 复核与边界

安装 SymPy 后运行 `python3 verify_A35_involutory_even.py` 可核对两条短词变换、奇特征无分母扩大后的向量恒等式以及特征二的矩阵。另传入含 `finite_a35/exact-3_5.json` 的旧证书工程根目录，可从原文件重取第 13、14 词。相关输入见 [Artin 障碍](JC-plane-A35-Artin-obstruction.md)、[任意域二阶表示](JC-plane-A35-PGL2.md) 及 [完美换位子群](JC-plane-A35-perfect-20261202.md)；$H_3$ 的结构参见 Humphreys, *Reflection Groups and Coxeter Groups*, §2，或 Wilson, *The Finite Simple Groups*, §2.8。

本结论处理 $N$ 的二阶表示，并未证明 $N$ 平凡。对合经线仍可能有更高维的单值像。一般 Keller 映射无需具备本曲线或对合经线；本文没有覆盖这些其余情形。
